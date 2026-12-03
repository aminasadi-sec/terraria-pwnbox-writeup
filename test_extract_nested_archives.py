import io
import stat
import tempfile
import unittest
import zipfile
from pathlib import Path

from extract_nested_archives import extract_chain


def archive(entries):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, 'w') as z:
        for name, data in entries:
            z.writestr(name, data)
    return buffer.getvalue()


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / 'input.zip'
        self.out = self.root / 'out'

    def write(self, data):
        self.source.write_bytes(data)
        return data

    def test_nested_exact_limit(self):
        data = self.write(archive([('next.zip', archive([('flag.txt', b'ok')]))]))
        result = extract_chain(self.source, self.out, max_layers=2)
        self.assertEqual(result.read_bytes(), b'ok')
        self.assertEqual(self.source.read_bytes(), data)
        self.assertEqual(list(self.out.iterdir()), [result])

    def test_existing_output_not_overwritten(self):
        self.write(archive([('flag.txt', b'new')]))
        self.out.mkdir()
        existing = self.out / 'flag.txt'
        existing.write_bytes(b'old')
        with self.assertRaises(FileExistsError):
            extract_chain(self.source, self.out)
        self.assertEqual(existing.read_bytes(), b'old')

    def test_traversal_rejected(self):
        self.write(archive([('../escape.txt', b'bad')]))
        with self.assertRaises(ValueError):
            extract_chain(self.source, self.out)
        self.assertFalse((self.root / 'escape.txt').exists())

    def test_multiple_members_rejected(self):
        self.write(archive([('a', b'a'), ('b', b'b')]))
        with self.assertRaises(ValueError):
            extract_chain(self.source, self.out)

    def test_size_limit(self):
        self.write(archive([('flag.txt', b'long')]))
        with self.assertRaises(ValueError):
            extract_chain(self.source, self.out, max_member_bytes=2)

    def test_layer_limit(self):
        self.write(archive([('next.zip', archive([('flag.txt', b'ok')]))]))
        with self.assertRaises(RuntimeError):
            extract_chain(self.source, self.out, max_layers=1)

    def test_symlink_member_rejected(self):
        member = zipfile.ZipInfo('link')
        member.create_system = 3
        member.external_attr = (stat.S_IFLNK | 0o777) << 16
        self.write(archive([(member, b'target')]))
        with self.assertRaises(ValueError):
            extract_chain(self.source, self.out)

    def test_same_directory_preserves_input(self):
        data = self.write(archive([('input.zip', b'new')]))
        with self.assertRaises(FileExistsError):
            extract_chain(self.source, self.root)
        self.assertEqual(self.source.read_bytes(), data)


if __name__ == '__main__':
    unittest.main()
