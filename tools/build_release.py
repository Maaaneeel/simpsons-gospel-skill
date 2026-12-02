"""Build the portable skill ZIP and single-file GPT knowledge manual."""
import hashlib
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'simpsons-gospel'
DIST = ROOT / 'dist'


def main():
    DIST.mkdir(exist_ok=True)
    files = sorted(p for p in SKILL.rglob('*') if p.is_file()
                   and '__pycache__' not in p.parts and p.suffix in {'.md', '.py', '.json', '.yaml', '.png'})
    with zipfile.ZipFile(DIST / 'simpsons-gospel.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            if path.is_symlink():
                raise ValueError('Symlink not allowed in release')
            archive.write(path, 'simpsons-gospel/' + path.relative_to(SKILL).as_posix())
        archive.write(ROOT / 'LICENSE', 'simpsons-gospel/LICENSE')
    order = [SKILL / 'SKILL.md'] + sorted((SKILL / 'references').glob('*.md')) + sorted((SKILL / 'examples').glob('*.md')) + sorted((SKILL / 'templates').glob('*.md'))
    sections = ['# Simpsons Gospel — manual de conhecimento\n\nPara GPTs e ambientes sem instalação nativa. Configure também as instruções do adaptador. Os scripts citados estão no repositório; não são executados pelo simples upload deste manual.\n']
    for path in order:
        text = path.read_text()
        if path.name == 'SKILL.md':
            text = text.split('---', 2)[2].lstrip()
        sections.append('\n---\n\nFonte no pacote: `' + path.relative_to(SKILL).as_posix() + '`\n\n' + text)
    sections.append('\n---\n\n## Modelo de estado de episódio\n\n```json\n' + (SKILL / 'templates/episodio.json').read_text() + '\n```\n')
    (DIST / 'simpsons-gospel-gpt-knowledge.md').write_text('\n'.join(sections))
    (DIST / 'gpt-instructions.md').write_text((ROOT / 'adapters/gpt-instructions.md').read_text())
    artifacts = [DIST / n for n in ('simpsons-gospel.zip', 'simpsons-gospel-gpt-knowledge.md', 'gpt-instructions.md')]
    (DIST / 'SHA256SUMS.txt').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest() + '  ' + p.name + '\n' for p in artifacts))
    print('\n'.join(str(p) for p in artifacts))


if __name__ == '__main__':
    main()
