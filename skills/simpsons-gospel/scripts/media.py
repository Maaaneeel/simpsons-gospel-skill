#!/usr/bin/env python3
"""Local media export helpers. No network, credentials or paid generations."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
import zipfile


def probe(path):
    result = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(path)],
        capture_output=True, text=True, check=True,
    )
    return json.loads(result.stdout)


def target(path):
    path = Path(path).expanduser().absolute()
    if path.exists() or path.is_symlink():
        raise ValueError(f'Destino já existe: {path}')
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


def publish(temp, output):
    # Exclusive publication: an existing output is never overwritten, even in a race.
    os.link(temp, output)


def silent(source, output):
    source = Path(source).expanduser().resolve(strict=True)
    output = target(output)
    if output.suffix.lower() not in {'.mp4', '.mov', '.mkv', '.webm'}:
        raise ValueError('Use um contêiner de vídeo: mp4, mov, mkv ou webm.')
    before = probe(source)
    videos = [s for s in before['streams'] if s['codec_type'] == 'video']
    if not videos:
        raise ValueError('Entrada não contém vídeo.')
    with tempfile.TemporaryDirectory(prefix='.silent-', dir=output.parent) as tmp:
        candidate = Path(tmp) / output.name
        command = ['ffmpeg', '-v', 'error', '-nostdin', '-i', str(source),
                   '-map', '0:v:0', '-c:v', 'copy', '-an', '-map_metadata', '-1']
        if output.suffix.lower() in {'.mp4', '.mov'}:
            command += ['-movflags', '+faststart']
        subprocess.run(command + [str(candidate)], check=True)
        after = probe(candidate)
        if len(after['streams']) != 1 or after['streams'][0]['codec_type'] != 'video':
            raise ValueError('Exportação inválida: deve conter somente um stream de vídeo.')
        a, b = videos[0], after['streams'][0]
        if (a.get('width'), a.get('height')) != (b.get('width'), b.get('height')):
            raise ValueError('Dimensões alteradas inesperadamente.')
        if a.get('duration') and b.get('duration') and abs(float(a['duration']) - float(b['duration'])) > 0.05:
            raise ValueError('Duração do vídeo alterada inesperadamente.')
        publish(candidate, output)
    return {'file': str(output), 'audio_streams': 0, 'video_reencoded': False}


def pack(files, output):
    allowed = {'.mp4', '.mov', '.mkv', '.webm', '.mp3', '.wav', '.m4a', '.ogg', '.flac', '.srt', '.vtt', '.txt'}
    sources = [Path(f).expanduser().resolve(strict=True) for f in files]
    if not sources or any(not p.is_file() or p.suffix.lower() not in allowed for p in sources):
        raise ValueError('Escolha arquivos de mídia, legendas ou TXT explícitos; pastas não são aceitas.')
    names = [p.name.casefold() for p in sources]
    if len(names) != len(set(names)):
        raise ValueError('Nomes repetidos no ZIP; renomeie os arquivos primeiro.')
    output = target(output)
    if output.suffix.lower() != '.zip':
        raise ValueError('O pacote deve ter extensão .zip.')
    with tempfile.TemporaryDirectory(prefix='.pack-', dir=output.parent) as tmp:
        candidate = Path(tmp) / output.name
        with zipfile.ZipFile(candidate, 'w', zipfile.ZIP_STORED) as archive:
            for source in sources:
                archive.write(source, source.name)
        with zipfile.ZipFile(candidate) as archive:
            if archive.testzip() is not None:
                raise ValueError('Falha de integridade no ZIP.')
        publish(candidate, output)
    return {'file': str(output), 'entries': [p.name for p in sources]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    inspect = commands.add_parser('probe'); inspect.add_argument('input')
    mute = commands.add_parser('silent')
    mute.add_argument('--input', required=True); mute.add_argument('--output', required=True)
    bundle = commands.add_parser('pack')
    bundle.add_argument('--output', required=True); bundle.add_argument('files', nargs='+')
    args = parser.parse_args()
    try:
        if args.command == 'probe':
            result = probe(args.input)
        elif args.command == 'silent':
            result = silent(args.input, args.output)
        else:
            result = pack(args.files, args.output)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'Erro: {error}\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
