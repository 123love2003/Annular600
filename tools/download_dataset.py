"""Download Annular700 v2.0.0, SHA-256 verify, and safely extract. Python stdlib only."""
from pathlib import Path
import argparse,hashlib,urllib.request,zipfile,stat,time
BASE='https://github.com/123love2003/Annular600/releases/download/v2.0.0/'
def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(4*1024*1024),b''):h.update(block)
 return h.hexdigest()
def fetch(name,dest):
 with urllib.request.urlopen(urllib.request.Request(BASE+name,headers={'User-Agent':'Annular700-downloader/2.0'}),timeout=120) as r,dest.open('wb') as f:
  total=int(r.headers.get('Content-Length',0));size=0;last=time.monotonic()
  for block in iter(lambda:r.read(4*1024*1024),b''):
   f.write(block);size+=len(block)
   if time.monotonic()-last>10:print(f'{name}: {size/1e6:.1f}/{total/1e6:.1f} MB',flush=True);last=time.monotonic()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=Path('Annular700_data'));a=ap.parse_args();root=a.output.resolve();root.mkdir(parents=True,exist_ok=True);cache=root/'downloads';cache.mkdir(exist_ok=True)
 if (root/'delivery.json').exists():
  import json
  old=json.loads((root/'delivery.json').read_text(encoding='utf-8'))
  if old.get('version')!='v2.0.0':raise SystemExit('Use a NEW output folder for v2.0.0; do not merge with Annular600 v1.')
 fetch('SHA256SUMS.txt',cache/'SHA256SUMS.txt')
 rows=(cache/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
 for line in rows:
  digest,name=line.split('  ',1)
  if Path(name).name!=name or not name.endswith('.zip'):raise ValueError('Invalid archive name')
  zpath=cache/name
  if not zpath.exists() or sha(zpath)!=digest:
   partial=cache/(name+'.part');fetch(name,partial)
   if sha(partial)!=digest:raise RuntimeError('SHA-256 mismatch: '+name)
   partial.replace(zpath)
  with zipfile.ZipFile(zpath) as z:
   for i in z.infolist():
    target=(root/i.filename).resolve()
    if not target.is_relative_to(root) or stat.S_ISLNK(i.external_attr>>16):raise ValueError('Unsafe ZIP entry')
   z.extractall(root)
  print('Verified and extracted:',name,flush=True)
 print('700-pair offline demo:',root/'demo/index.html')
 print('Verify files: python',root/'tools/verify_files.py','--root',root)
if __name__=='__main__':main()
