"""Download release packages, verify SHA-256, safely extract. Python stdlib only."""
from pathlib import Path
import argparse,hashlib,json,urllib.request,zipfile,stat,time
BASE='https://github.com/123love2003/Annular600/releases/download/v1.0.0/'
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(4*1024*1024),b''):h.update(block)
    return h.hexdigest()
def download(name,dest):
    request=urllib.request.Request(BASE+name,headers={'User-Agent':'Annular600-downloader/1.0'})
    with urllib.request.urlopen(request,timeout=120) as response,dest.open('wb') as f:
        total=int(response.headers.get('Content-Length',0));n=0;last=0
        for chunk in iter(lambda:response.read(4*1024*1024),b''):
            f.write(chunk);n+=len(chunk)
            if time.monotonic()-last>10:print(f'{name}: {n/1e6:.1f} / {total/1e6:.1f} MB',flush=True);last=time.monotonic()
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path('Annular600_data'));a=p.parse_args();root=a.output.resolve();root.mkdir(parents=True,exist_ok=True);cache=root/'downloads';cache.mkdir(exist_ok=True);download('SHA256SUMS.txt',cache/'SHA256SUMS.txt')
    for row in (cache/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        digest,name=row.split('  ',1)
        if Path(name).name!=name or not name.endswith('.zip'):raise ValueError('Invalid archive filename')
        dest=cache/name
        if not dest.exists() or sha(dest)!=digest:
            part=cache/(name+'.part');download(name,part)
            if sha(part)!=digest:raise RuntimeError('Checksum mismatch: '+name)
            part.replace(dest)
        with zipfile.ZipFile(dest) as z:
            for info in z.infolist():
                target=(root/info.filename).resolve();mode=info.external_attr>>16
                if not target.is_relative_to(root) or stat.S_ISLNK(mode):raise ValueError('Unsafe archive entry')
            z.extractall(root)
        print('Verified and extracted:',name,flush=True)
    print('Open:',root/'demo/index.html')
if __name__=='__main__':main()
