import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('order_catalogue', Path(__file__).with_name('order-catalogue.py'))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class CatalogueChronologyTest(unittest.TestCase):
    def test_updates_move_first_without_changing_first_publication(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def git(*args, date=None):
                env = {**os.environ, 'GIT_AUTHOR_NAME': 'Test', 'GIT_COMMITTER_NAME': 'Test',
                       'GIT_AUTHOR_EMAIL': 'test@example.invalid', 'GIT_COMMITTER_EMAIL': 'test@example.invalid'}
                if date:
                    env.update(GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
                return subprocess.check_output(['git', *args], cwd=root, env=env, text=True)
            git('init', '-q')
            for name, date in [('alpha', '2026-01-01T00:00:00Z'), ('zulu', '2026-02-01T00:00:00Z')]:
                folder = root / 'src' / name
                folder.mkdir(parents=True)
                (folder / 'theme.json').write_text('{}')
                git('add', '.')
                git('commit', '-qm', name, date=date)
            catalogue = {'themes': [{'id': 'alpha', 'version': '1.0.0', 'sha256': 'a'}, {'id': 'zulu', 'version': '1.0.0', 'sha256': 'z'}]}
            first = module.order_catalogue(root, catalogue, {})
            self.assertEqual([row['id'] for row in first['themes']], ['zulu', 'alpha'])
            (root / 'src/alpha/theme.json').write_text('{"version": "2.0.0"}')
            git('add', '.')
            git('commit', '-qm', 'rebuild old theme', date='2026-03-01T00:00:00Z')
            self.assertEqual(module.order_catalogue(root, catalogue, first), first)
            updated_catalogue = {'themes': [{'id': 'alpha', 'version': '2.0.0', 'sha256': 'b'}, catalogue['themes'][1]]}
            updated = module.order_catalogue(root, updated_catalogue, first)
            self.assertEqual([row['id'] for row in updated['themes']], ['alpha', 'zulu'])
            self.assertEqual(updated['themes'][0]['publishedAt'], first['themes'][1]['publishedAt'])
            self.assertEqual(module.order_catalogue(root, updated_catalogue, updated), updated)
            # Missing/invalid legacy dates are recovered from source history.
            recovered = module.order_catalogue(root, catalogue, {'themes': [{'id': 'alpha', 'publishedAt': 'invalid'}]})
            self.assertEqual(recovered['themes'][0]['id'], 'alpha')
            self.assertEqual(recovered['themes'][0]['publishedAt'], first['themes'][1]['publishedAt'])
            with self.assertRaises(ValueError):
                module.order_catalogue(root, {'themes': [{'id': 'missing'}]}, {})


if __name__ == '__main__':
    unittest.main()
