"""Download the linked source ZIPs and extract the text files; Python 3."""
from pathlib import Path
from urllib.request import Request, urlopen
from zipfile import ZipFile, ZIP_DEFLATED
from io import BytesIO
import json

root = Path(__file__).resolve().parent
entries = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
data = root / 'data'
data.mkdir(exist_ok=True)
failed = []
for e in entries:
    path = data / e['filename']
    if path.is_file() and path.stat().st_size:
        print('Already exists:', path.name)
        continue
    try:
        request = Request(e['url'], headers={'User-Agent': 'Mozilla/5.0'})
        with urlopen(request, timeout=60) as response:
            raw = response.read(100_000_001)
        if len(raw) > 100_000_000:
            raise ValueError('Archive exceeds limit')
        with ZipFile(BytesIO(raw)) as z:
            names = [x for x in z.infolist() if not x.is_dir() and x.filename.lower().endswith('.txt') and not x.filename.startswith('__MACOSX/')]
            if len(names) != 1:
                raise ValueError('Expected one TXT; found ' + str([x.filename for x in names]))
            if names[0].file_size > 100_000_000:
                raise ValueError('TXT exceeds limit')
            content = z.read(names[0])
        if not content.strip():
            raise ValueError('Empty TXT')
        path.write_bytes(content)
        print('OK:', path.name, len(content), 'bytes')
    except Exception as exc:
        failed.append(e['code'])
        print('FAILED:', e['code'], exc, '\n ', e['url'])
print(f'Available: {len(entries)-len(failed)}/{len(entries)}')
if failed:
    print('Missing:', ', '.join(failed))
else:
    out = root / 'FIPI24_complete.zip'
    with ZipFile(out, 'w', ZIP_DEFLATED) as z:
        for name in ('README.txt', 'tasks.html', 'tasks.md', 'answers.csv', 'manifest.json', 'download_files.py'):
            z.write(root / name, name)
        for e in entries:
            p = data / e['filename']
            z.write(p, 'data/' + p.name)
    print('Archive created:', out)
