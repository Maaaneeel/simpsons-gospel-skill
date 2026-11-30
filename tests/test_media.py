import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('media', ROOT / 'skills/simpsons-gospel/scripts/media.py')
media = importlib.util.module_from_spec(spec)
spec.loader.exec_module(media)


class MediaTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg required')
    def test_silent_preserves_video_packets_and_removes_audio(self):
        source, output = self.root/'source.mp4', self.root/'silent.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=c=blue:s=64x64:r=24', '-f', 'lavfi', '-i', 'sine=frequency=440', '-t', '0.5', '-c:v', 'mpeg4', '-c:a', 'aac', str(source)], check=True)
        original_bytes = source.read_bytes()
        media.silent(source, output)
        streams = media.probe(output)['streams']
        self.assertEqual([s['codec_type'] for s in streams], ['video'])
        hashes = []
        for path in [source, output]:
            data = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_packets', '-show_data_hash', 'sha256', '-show_entries', 'packet=data_hash', '-of', 'json', str(path)]))
            hashes.append([p['data_hash'] for p in data['packets']])
        self.assertEqual(hashes[0], hashes[1])
        self.assertEqual(source.read_bytes(), original_bytes)
        with self.assertRaises(ValueError):
            media.silent(source, output)

    def test_pack_preserves_bytes_and_rejects_name_collision(self):
        first = self.root/'one.mp3'; first.write_bytes(b'audio-one')
        second = self.root/'two.wav'; second.write_bytes(b'audio-two')
        output = self.root/'bundle.zip'
        media.pack([first, second], output)
        with zipfile.ZipFile(output) as z:
            self.assertEqual(z.namelist(), ['one.mp3', 'two.wav'])
            self.assertEqual(z.read('one.mp3'), first.read_bytes())
        other = self.root/'other'; other.mkdir()
        duplicate = other/'one.mp3'; duplicate.write_bytes(b'different')
        with self.assertRaises(ValueError):
            media.pack([first, duplicate], self.root/'duplicate.zip')
        self.assertFalse((self.root/'duplicate.zip').exists())
        with self.assertRaises(ValueError):
            media.pack([first], output)

    def test_pack_rejects_directories_and_environment_files(self):
        secret = self.root/'.env'; secret.write_text('not-a-real-key')
        for path in [self.root, secret]:
            with self.assertRaises(ValueError):
                media.pack([path], self.root/'bad.zip')


if __name__ == '__main__':
    unittest.main()
