"""Download the Annular6000 public release. Only Python 3.9+ standard library is used."""
import argparse,concurrent.futures as cf,hashlib,os,shutil,time,urllib.request,zipfile,sys,json
from pathlib import Path,PurePosixPath
BASE='https://github.com/123love2003/Annular600/releases/download/v3.0.0/'
PARTS=json.loads(r'''[{"name":"annular6000-core.zip","size":7231426,"sha256":"df08d4ba4b2d94882b626257b7ce67ba279465e0283244ea95412f19613af83a","files":33,"kind":"core"},{"name":"annular6000-images-0001-0600.zip","size":821758093,"sha256":"22fb278d015670a6d55c3ff72ea1117ba0aeb9e8f08b37b6b21031e40f41d228","files":1200,"kind":"images","start":1,"end":600},{"name":"annular6000-images-0601-1200.zip","size":941471294,"sha256":"a931cfcb0b8938b93fdf1e96319941d71f8444a6ec903e46b9965f563fdbe9d3","files":1200,"kind":"images","start":601,"end":1200},{"name":"annular6000-images-1201-1800.zip","size":820725953,"sha256":"e39959986029d3a9d83710f2c170230ce7cdd8c16e1f28138b8be9f7543f5db9","files":1200,"kind":"images","start":1201,"end":1800},{"name":"annular6000-images-1801-2400.zip","size":690651982,"sha256":"6c93d5d8cca887045fd480ecd01657c4a972879a00218820f05298486cec8353","files":1200,"kind":"images","start":1801,"end":2400},{"name":"annular6000-images-2401-3000.zip","size":695612133,"sha256":"9bba4958a4b8ea4f67eeb1bd6b9f02fe87da43a7447407ecf689de2f0f9de5a8","files":1200,"kind":"images","start":2401,"end":3000},{"name":"annular6000-images-3001-3600.zip","size":881470342,"sha256":"b3c65011b8782b57f1f88ecbdd1eb5c69736b33e8b8440c354279972e3b09d7d","files":1200,"kind":"images","start":3001,"end":3600},{"name":"annular6000-images-3601-4200.zip","size":883771321,"sha256":"b5c3c9945bc1b7c3c7b05a7f146446ee1c519c0b8373e18077a16fe39bd3cfc2","files":1200,"kind":"images","start":3601,"end":4200},{"name":"annular6000-images-4201-4800.zip","size":887698902,"sha256":"a44c38990db5e7142395634eaa1a63dc34dbfe7268c8e2b2f2527cba67e0d69f","files":1200,"kind":"images","start":4201,"end":4800},{"name":"annular6000-images-4801-5400.zip","size":886921187,"sha256":"9b71b960c6669bd81fb3543e4706a98575cb5ebe74cf06f50d65b85008760853","files":1200,"kind":"images","start":4801,"end":5400},{"name":"annular6000-images-5401-6000.zip","size":877825496,"sha256":"98a0adac291ab1bfad9478b128d469e972ec59aa7dc5b5ed04feed45862e2c56","files":1200,"kind":"images","start":5401,"end":6000},{"name":"annular6000-annotations-0001-0150.zip","size":161854915,"sha256":"9e9f19919c289f74fb52bd88ed90c05724574ee6c967f7d6ed1e4ff33c593c02","files":51840,"kind":"annotations","start":1,"end":150},{"name":"annular6000-annotations-0151-0300.zip","size":166533368,"sha256":"8337868b138b41b33bea2770d44b00dec1a0c0d823f378553e1a03b08d05c93b","files":51840,"kind":"annotations","start":151,"end":300},{"name":"annular6000-annotations-0301-0450.zip","size":154650209,"sha256":"34b57f39289e6ddf7815e503a88fd859acb6c8335ab38d088aa787b563413e8b","files":51840,"kind":"annotations","start":301,"end":450},{"name":"annular6000-annotations-0451-0600.zip","size":160895906,"sha256":"9af39f2c65b6b66da879affd3e400faba0ad1b31c466c608ed501cfdc0e53ad7","files":51840,"kind":"annotations","start":451,"end":600},{"name":"annular6000-annotations-0601-0750.zip","size":304501342,"sha256":"22a12ca9aca375e742505610db9c60ec1c91e178abbfd79af658cdfe7e7e059c","files":52120,"kind":"annotations","start":601,"end":750},{"name":"annular6000-annotations-0751-0900.zip","size":556523494,"sha256":"942a96de8d6ff5c32136b4508373a40d782416022f24518a710f357b0c9ff13f","files":56008,"kind":"annotations","start":751,"end":900},{"name":"annular6000-annotations-0901-1050.zip","size":554465505,"sha256":"5e59faca30a106c31cd026fbd7e0b4bc8c8d64ca470da2a95628220a5095497e","files":55701,"kind":"annotations","start":901,"end":1050},{"name":"annular6000-annotations-1051-1200.zip","size":568960961,"sha256":"d8f517530aff09333914b85b244ced6877a218caf92c2cff0854b03b8ed6e93f","files":58703,"kind":"annotations","start":1051,"end":1200},{"name":"annular6000-annotations-1201-1350.zip","size":553272346,"sha256":"f11cb125b0a872fa86b1b66719001da7725e8a551f8b878a94954d8e8fc39cb7","files":52096,"kind":"annotations","start":1201,"end":1350},{"name":"annular6000-annotations-1351-1500.zip","size":585561067,"sha256":"b13231468333553d937f874132db11349e22de8f5a82812aaa79c6021e3c3cb1","files":67129,"kind":"annotations","start":1351,"end":1500},{"name":"annular6000-annotations-1501-1650.zip","size":243446972,"sha256":"2aa00d31504c33c2897b6ab80888cb5917e1694e308b53fe0089ecc9d95a912c","files":63370,"kind":"annotations","start":1501,"end":1650},{"name":"annular6000-annotations-1651-1800.zip","size":247505600,"sha256":"4d8b1f56cf0599235e01e19863631d580581fc275efa1274161eb116330c3f8e","files":65860,"kind":"annotations","start":1651,"end":1800},{"name":"annular6000-annotations-1801-1950.zip","size":243775908,"sha256":"d6e77d0bf6fc12f597ce946fa781a7b6ac22076a8d353c4d0cd03a41bc163b62","files":62028,"kind":"annotations","start":1801,"end":1950},{"name":"annular6000-annotations-1951-2100.zip","size":247650594,"sha256":"99fa33f86a9116a75d16093736f908285bcdc47fee0033c9e9109c66d92604e2","files":64054,"kind":"annotations","start":1951,"end":2100},{"name":"annular6000-annotations-2101-2250.zip","size":244994279,"sha256":"af61505ab865b92428a9c43648f354c07dd3ec403e6aff7b57e1b898b913455f","files":63020,"kind":"annotations","start":2101,"end":2250},{"name":"annular6000-annotations-2251-2400.zip","size":243409314,"sha256":"c59266b9ac5019a1bb837dc2640b9b09361b94ece924e465c876e0f894a5b603","files":63774,"kind":"annotations","start":2251,"end":2400},{"name":"annular6000-annotations-2401-2550.zip","size":249855105,"sha256":"d72b103854e1b8837e543be5c5dc455d6cec8b8c9868c29fc4f66a16ab48e8de","files":65470,"kind":"annotations","start":2401,"end":2550},{"name":"annular6000-annotations-2551-2700.zip","size":243414705,"sha256":"4d08dd3720c22d0a446309701246274db1794078dddeed4f5e60b40940c3a15c","files":62806,"kind":"annotations","start":2551,"end":2700},{"name":"annular6000-annotations-2701-2850.zip","size":245471236,"sha256":"fc841a490e94a0b21b12dcd78b0965d6ab1fcd9b228a33c7bb44478413a9ac9a","files":64020,"kind":"annotations","start":2701,"end":2850},{"name":"annular6000-annotations-2851-3000.zip","size":247921079,"sha256":"1b3ceafc7933451134aea6a8d0e3fc13b72d481b959e2a219663fac7dbb0d2d9","files":64316,"kind":"annotations","start":2851,"end":3000},{"name":"annular6000-annotations-3001-3150.zip","size":188733795,"sha256":"4eb61f86abd034f3d6ecc013ebe6ab3ef341fff3343759cca1971afe867fc31c","files":63684,"kind":"annotations","start":3001,"end":3150},{"name":"annular6000-annotations-3151-3300.zip","size":191074255,"sha256":"b915f370731522c6bb64774162773497ad1027515c718ce195d107db97d00e5c","files":63519,"kind":"annotations","start":3151,"end":3300},{"name":"annular6000-annotations-3301-3450.zip","size":189025145,"sha256":"95a365dff026659542eb6afb109e723dfcffce75cd8ee06b38f046c0a0abfcb7","files":63210,"kind":"annotations","start":3301,"end":3450},{"name":"annular6000-annotations-3451-3600.zip","size":188266542,"sha256":"4dadc28f1ad8cb8fa7575cd8ba2afb83d9f088e05078c7d33d9a029b087f3e65","files":63637,"kind":"annotations","start":3451,"end":3600},{"name":"annular6000-annotations-3601-3750.zip","size":191621324,"sha256":"27b0e17d51203ec5b6c5411980daa641e227961c930938121577250b2533812a","files":65388,"kind":"annotations","start":3601,"end":3750},{"name":"annular6000-annotations-3751-3900.zip","size":186428972,"sha256":"6a1378d698bf727a5f269fa4b848c1e16d271898524df844116f722d3401cf9a","files":62959,"kind":"annotations","start":3751,"end":3900},{"name":"annular6000-annotations-3901-4050.zip","size":187434251,"sha256":"30b32bba2e14ea377d4bcdb844672bd9e2592d630d9a6659dd94b53b3868998c","files":63432,"kind":"annotations","start":3901,"end":4050},{"name":"annular6000-annotations-4051-4200.zip","size":189090371,"sha256":"18f6982e4dd69f1fc6af2ce37b4970c7db67cb636cbec5a00800e27271ff9c6c","files":61285,"kind":"annotations","start":4051,"end":4200},{"name":"annular6000-annotations-4201-4350.zip","size":193391635,"sha256":"d9fdefca1cb9b1d7bd35d64af0f721b8a749da83fb0852d691f1b54602e3fb35","files":65251,"kind":"annotations","start":4201,"end":4350},{"name":"annular6000-annotations-4351-4500.zip","size":190250715,"sha256":"3697c51c1844e4a45412024bea150070fbfd2fbf1edb3c202b2f41cb3f027e93","files":62100,"kind":"annotations","start":4351,"end":4500},{"name":"annular6000-annotations-4501-4650.zip","size":183077755,"sha256":"bb0d078398f8c09efa495deefeacaa09219f0319aebe0be7faf304a240d0202d","files":61380,"kind":"annotations","start":4501,"end":4650},{"name":"annular6000-annotations-4651-4800.zip","size":185757777,"sha256":"9e497508a9da02ed9042ec98e7dda7ce0285ff336a60b34ec26d4123df24683b","files":61853,"kind":"annotations","start":4651,"end":4800},{"name":"annular6000-annotations-4801-4950.zip","size":192599592,"sha256":"77449879d88acfaf8d974dea8b727499847494805d56344260e8ff00a776d5bb","files":65557,"kind":"annotations","start":4801,"end":4950},{"name":"annular6000-annotations-4951-5100.zip","size":185193651,"sha256":"058db1bc73ca77cbad6883f4c43c7230448b34990df65fb07e06d6e152ff6a1f","files":60748,"kind":"annotations","start":4951,"end":5100},{"name":"annular6000-annotations-5101-5250.zip","size":188472368,"sha256":"438699e094e08adb3277284e86db82be15e653a991908941f813a739ca57603c","files":59987,"kind":"annotations","start":5101,"end":5250},{"name":"annular6000-annotations-5251-5400.zip","size":186166897,"sha256":"4a166b9eed5b6e0500f88c4f3a1197d80d303b13251c8656c7f5fa8fa8c80e73","files":62139,"kind":"annotations","start":5251,"end":5400},{"name":"annular6000-annotations-5401-5550.zip","size":182442069,"sha256":"4d845fec771a934bedfff505038a045561486bafcfdd727129a9ff6a2412de07","files":59739,"kind":"annotations","start":5401,"end":5550},{"name":"annular6000-annotations-5551-5700.zip","size":184528460,"sha256":"bfb6dc5ad07be185aebc5706bd4a6f1432eb6afa27741816fca4587f1804ccd5","files":61216,"kind":"annotations","start":5551,"end":5700},{"name":"annular6000-annotations-5701-5850.zip","size":188899975,"sha256":"7a1d61f91d7bcc80f3c82672eb2630b92171f0fd30395cc4ebf5283c53378139","files":60856,"kind":"annotations","start":5701,"end":5850},{"name":"annular6000-annotations-5851-6000.zip","size":185711899,"sha256":"787da56c86d313df0e70f0b04a08336c72c1766bab7b866ddec496adf9a915b5","files":59642,"kind":"annotations","start":5851,"end":6000},{"name":"annular6000-assets.zip","size":479449468,"sha256":"753ec559966cedc7a13a0cf39e5b00e26407cc434d862c4cb4094d05088bfe01","files":49320,"kind":"assets"},{"name":"annular6000-highlights.zip","size":180706044,"sha256":"05d68fe2e904ffa5601f601ed09d687abc4304366d4875523401fbd16eb50e66","files":12000,"kind":"browser"},{"name":"annular6000-web.zip","size":383756490,"sha256":"8d0b71af333297e2b397166d7fdae465d1efb341ab636e0d2f7c66ef29dcda68","files":928,"kind":"browser"},{"name":"annular6000-mini.zip","size":21029320,"sha256":"2ed886b7bb738690e6fb8c93291acbc27bc60a6c33bf4fdd65b9490b3bee8802","files":2675,"kind":"demo"}]''')
def digest(path):
 h=hashlib.sha256()
 with path.open('rb')as f:
  for x in iter(lambda:f.read(4<<20),b''):h.update(x)
 return h.hexdigest()
def fetch(a,folder):
 name=a['name'];size=a['size'];p=folder/name;tmp=folder/(name+'.part')
 if p.is_file():
  if p.stat().st_size==size and digest(p)==a['sha256']:print('verified',name,flush=True);return p
  raise RuntimeError('Existing file has a different hash, choose another --out: '+str(p))
 for n in range(8):
  try:
   off=tmp.stat().st_size if tmp.is_file()else 0
   if off>size:off=0
   if off!=size:
    req=urllib.request.Request(BASE+name,headers={'Range':'bytes=%d-'%off,'User-Agent':'Annular6000/3','Accept-Encoding':'identity'})
    with urllib.request.urlopen(req,timeout=120)as r:
     if r.status==200:off=0
     elif r.status!=206 or not r.headers.get('Content-Range','').startswith('bytes %d-'%off):raise ValueError('Invalid HTTP range')
     with tmp.open('ab'if off else'wb')as fp:
      t=time.monotonic()
      while True:
       buf=r.read(1<<20)
       if not buf:break
       fp.write(buf)
       if time.monotonic()-t>12:print(name,'%.1f%%'%(100*fp.tell()/size),flush=True);t=time.monotonic()
   if tmp.stat().st_size!=size:raise IOError('Incomplete transfer')
   if digest(tmp)!=a['sha256']:
    tmp.rename(tmp.with_name(tmp.name+'.corrupt.'+str(time.time_ns())))
    raise ValueError('Checksum mismatch')
   tmp.replace(p);print('complete',name,flush=True);return p
  except (OSError,ValueError) as err:
   if n==7:raise
   print(name,'retry',n+1,type(err).__name__,flush=True);time.sleep(min(2**n,30))
def extract(p,root):
 root.mkdir(exist_ok=True,parents=True);root=root.resolve()
 with zipfile.ZipFile(p)as z:
  for e in z.infolist():
   k=PurePosixPath(e.filename)
   if k.is_absolute() or '..'in k.parts or '\\'in e.filename or ':'in e.filename or (e.external_attr>>16)&0o170000==0o120000:raise ValueError('Unexpected member')
   target=root.joinpath(*k.parts)
   if root not in target.resolve().parents or target.is_symlink():raise ValueError('Invalid path')
   if e.is_dir():continue
   if target.exists():
    with z.open(e)as f:
     if target.is_file() and target.stat().st_size==e.file_size and hashlib.sha256(f.read()).hexdigest()==digest(target):continue
    raise FileExistsError('Refusing to overwrite '+str(target))
   target.parent.mkdir(exist_ok=True,parents=True)
   tmp=target.with_name('.'+target.name+'.'+str(time.time_ns())+'.part')
   with tmp.open('xb')as fp,z.open(e)as f:shutil.copyfileobj(f,fp,1<<20)
   tmp.rename(target)
 print('extracted',p.name,flush=True)
def main():
 ap=argparse.ArgumentParser(description='Annular6000 v3.0.0 | resumable parallel downloads with SHA-256')
 ap.add_argument('--out',type=Path,default=Path('Annular6000-v3'))
 ap.add_argument('--jobs',type=int,default=4,choices=range(1,9))
 ap.add_argument('--mode',choices=['all','images','training','browse','core','mini'],default='all')
 ap.add_argument('--span',default='1:6000',help='inclusive ordinal in review.csv, e.g. 3001:3600')
 ap.add_argument('--list',action='store_true');ap.add_argument('--extract',action='store_true',help='extract into <out>/unpacked')
 args=ap.parse_args()
 lo,hi=map(int,args.span.split(':'))
 if lo<1 or hi>6000 or lo>hi:ap.error('span must be a range within 1:6000')
 kinds={'all':{'images','annotations','assets','browser','core'},'training':{'images','annotations','assets','core'},'images':{'images','core'},'browse':{'browser','core'},'core':{'core'},'mini':{'demo'}}[args.mode]
 chosen=[a for a in PARTS if a['kind']in kinds and a.get('start',1)<=hi and a.get('end',6000)>=lo]
 print(len(chosen),'volumes, %.2f GB'%(sum(x['size']for x in chosen)/1e9),flush=True)
 if args.list:
  for a in chosen:print(a['sha256'],a['name'],a['size'])
  return
 folder=args.out/'archives';folder.mkdir(exist_ok=True,parents=True)
 with cf.ThreadPoolExecutor(args.jobs)as pool:
  tasks=[pool.submit(fetch,a,folder)for a in chosen]
  for t in cf.as_completed(tasks):
   p=t.result()
   if args.extract:extract(p,args.out/'unpacked')
 print('all selected files verified')
if __name__=='__main__':main()

