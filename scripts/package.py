from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
root = Path(__file__).resolve().parents[1]
out = root/'dist'
out.mkdir(exist_ok=True)
for folder in sorted((root/'skills').glob('ava-*')):
    with ZipFile(out/(folder.name+'.zip'), 'w', ZIP_DEFLATED) as archive:
        for file in sorted(folder.rglob('*')):
            if file.is_file() and file.suffix in {'.md','.yaml','.svg','.py','.sh'}:
                archive.write(file,file.relative_to(folder.parent))
