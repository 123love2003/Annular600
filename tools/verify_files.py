"""Verify each published file without optional packages."""
from pathlib import Path
import argparse,hashlib
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(4*1024*1024),b''):h.update(block)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('.'));a=p.parse_args();root=a.root.resolve();bad=[];count=0
    for row in (root/'files.sha256').read_text(encoding='utf-8').splitlines():
        digest,name=row.split('  ',1);target=(root/name).resolve()
        if not target.is_relative_to(root) or not target.is_file() or sha(target)!=digest:bad.append(name)
        count+=1
        if count%5000==0:print(f'Checked {count} files',flush=True)
    print(f'Files checked: {count}; missing or mismatched: {len(bad)}');print('\n'.join(bad[:30]));raise SystemExit(bool(bad))
if __name__=='__main__':main()
