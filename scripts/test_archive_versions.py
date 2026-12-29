import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('archive_versions', Path(__file__).with_name('archive-versions.py'))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class ThemeArchiveTest(unittest.TestCase):
    def test_versions_keep_exact_bytes_and_refuse_republishing_changed_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'dist/previews').mkdir(parents=True)
            def release(version, data):
                (root / 'dist/alpha.muqun-theme').write_bytes(data)
                (root / 'dist/previews/alpha.png').write_bytes(b'preview-' + data)
                return {'format': 'muqun-themes-index', 'themes': [{
                    'id': 'alpha', 'name': 'Alpha', 'version': version,
                    'package': 'dist/alpha.muqun-theme', 'preview': 'dist/previews/alpha.png',
                    'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
                }]}
            first = release('1.0.0', b'first')
            module.archive(root, first)
            latest = module.archive(root, release('1.1.0', b'second'), True)
            self.assertEqual((root / 'dist/versions/alpha/1.0.0/theme.muqun-theme').read_bytes(), b'first')
            self.assertEqual((root / 'dist/versions/alpha/1.0.0/preview.png').read_bytes(), b'preview-first')
            history = json.loads((root / latest['themes'][0]['history']).read_text())
            self.assertEqual([row['version'] for row in history['themes']], ['1.1.0', '1.0.0'])
            self.assertEqual(module.archive(root, latest, True), latest)
            with self.assertRaisesRegex(ValueError, 'cannot be overwritten'):
                module.archive(root, release('1.1.0', b'changed'), True)
            self.assertEqual((root / 'dist/versions/alpha/1.1.0/theme.muqun-theme').read_bytes(), b'second')

    def test_untrusted_identity_paths_and_digest_are_refused(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'dist').mkdir()
            (root / 'dist/alpha.muqun-theme').write_bytes(b'package')
            valid = {'id': 'alpha', 'version': '1.0.0', 'package': 'dist/alpha.muqun-theme',
                     'sha256': hashlib.sha256(b'package').hexdigest(), 'bytes': 7}
            for change in ({'id': '../outside'}, {'version': '../1.0.0'}, {'package': 'dist/../secret'}, {'sha256': '0' * 64}):
                with self.subTest(change=change), self.assertRaises(ValueError):
                    module.archive(root, {'format': 'muqun-themes-index', 'themes': [{**valid, **change}]}, True)

    def test_symlinks_in_source_destination_and_history_are_rejected(self):
        for placement in ('dist', 'source-parent', 'version-parent', 'metadata', 'history'):
            with self.subTest(placement=placement), tempfile.TemporaryDirectory() as directory:
                root = Path(directory) / 'repo'
                outside = Path(directory) / 'outside'
                root.mkdir()
                outside.mkdir()
                (root / 'dist').mkdir()
                entry = {'id': 'alpha', 'version': '1.0.0', 'package': 'dist/alpha.muqun-theme',
                         'sha256': hashlib.sha256(b'package').hexdigest(), 'bytes': 7}
                (root / 'dist/alpha.muqun-theme').write_bytes(b'package')
                if placement == 'dist':
                    (root / 'dist/alpha.muqun-theme').unlink()
                    (root / 'dist').rmdir()
                    (root / 'dist').symlink_to(outside, target_is_directory=True)
                elif placement == 'source-parent':
                    (outside / 'alpha.png').write_bytes(b'image')
                    (root / 'dist/previews').symlink_to(outside, target_is_directory=True)
                    entry['preview'] = 'dist/previews/alpha.png'
                else:
                    (root / 'dist/versions').mkdir()
                    if placement == 'version-parent':
                        (root / 'dist/versions/alpha').symlink_to(outside, target_is_directory=True)
                    else:
                        folder = root / 'dist/versions/alpha/1.0.0'
                        folder.mkdir(parents=True)
                        target = folder / 'entry.json' if placement == 'metadata' else folder.parent / 'index.json'
                        target.symlink_to(outside / 'untouched.json')
                before = sorted(str(path.relative_to(outside)) for path in outside.rglob('*'))
                with self.assertRaisesRegex(ValueError, 'Symlink'):
                    module.archive(root, {'format': 'muqun-themes-index', 'themes': [entry]}, True)
                self.assertEqual(sorted(str(path.relative_to(outside)) for path in outside.rglob('*')), before)
                self.assertFalse((outside / 'untouched.json').exists())

    def test_saved_metadata_identity_and_preview_changes_cannot_rebind_a_release(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'dist/previews').mkdir(parents=True)
            (root / 'dist/alpha.muqun-theme').write_bytes(b'package')
            (root / 'dist/previews/alpha.png').write_bytes(b'image')
            entry = {'id': 'alpha', 'version': '1.0.0', 'package': 'dist/alpha.muqun-theme',
                     'preview': 'dist/previews/alpha.png', 'sha256': hashlib.sha256(b'package').hexdigest(), 'bytes': 7}
            index = {'format': 'muqun-themes-index', 'themes': [entry]}
            latest = module.archive(root, index, True)
            self.assertEqual(latest['themes'][0]['package'], entry['package'])
            self.assertEqual(latest['themes'][0]['preview'], entry['preview'])
            old_history = (root / latest['themes'][0]['history']).read_bytes()
            (root / 'dist/previews/alpha.webp').write_bytes(b'image')
            with self.assertRaisesRegex(ValueError, 'cannot be overwritten'):
                module.archive(root, {'format': 'muqun-themes-index', 'themes': [{**entry, 'preview': 'dist/previews/alpha.webp'}]}, True)
            self.assertEqual((root / latest['themes'][0]['history']).read_bytes(), old_history)
            metadata = root / 'dist/versions/alpha/1.0.0/entry.json'
            poisoned = json.loads(metadata.read_text())
            poisoned['id'] = 'another'
            metadata.write_text(json.dumps(poisoned))
            with self.assertRaisesRegex(ValueError, 'does not match its directory'):
                module.archive(root, index, True)

    def test_duplicate_latest_identity_fails_instead_of_publishing_ambiguous_history(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'dist').mkdir()
            (root / 'dist/alpha.muqun-theme').write_bytes(b'package')
            entry = {'id': 'alpha', 'version': '1.0.0', 'package': 'dist/alpha.muqun-theme',
                     'sha256': hashlib.sha256(b'package').hexdigest(), 'bytes': 7}
            with self.assertRaisesRegex(ValueError, 'Duplicate theme'):
                module.archive(root, {'format': 'muqun-themes-index', 'themes': [entry, entry]}, True)


if __name__ == '__main__':
    unittest.main()
