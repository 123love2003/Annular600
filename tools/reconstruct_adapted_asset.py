"""Recreate a published angularly adapted RGBA from its original single primitive."""
from pathlib import Path
import argparse,json,hashlib
import numpy as np,cv2
from PIL import Image
def wrap(a):return (a+np.pi)%(2*np.pi)-np.pi
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--dataset',type=Path,default=Path('dataset'));ap.add_argument('--asset',required=True);ap.add_argument('--output',type=Path,default=Path('adapted_asset.png'));a=ap.parse_args()
 d=a.dataset/'assets'/a.asset;p=json.loads((d/'provenance.json').read_text());source=a.dataset/p['source_asset'];rgba=np.array(Image.open(source).convert('RGBA'));v=p['deformation'];C=np.array(v['center']);M=np.array(v['source_reference_affine']);anchor=v['anchor_radians'];factor=v['angular_scale']
 lo=np.array(p['origin']);w,h=p['size'];yy,xx=np.indices((h,w),dtype=np.float32);vx=xx+lo[0]-C[0];vy=yy+lo[1]-C[1];rr=np.hypot(vx,vy);angle=anchor+wrap(np.arctan2(vy,vx)-anchor)/factor
 coords=np.stack([C[0]+rr*np.cos(angle),C[1]+rr*np.sin(angle)],axis=-1);inv=np.linalg.inv(np.vstack([M,[0,0,1]]));uv=coords@inv[:2,:2].T+inv[:2,2]
 alpha=rgba[:,:,3:4]/255.;pm=np.concatenate([rgba[:,:,:3]*alpha,alpha],axis=2).astype(np.float32);val=cv2.remap(pm,uv[:,:,0].astype(np.float32),uv[:,:,1].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
 out=np.zeros(val.shape,np.uint8);out[:,:,3]=np.rint(np.clip(val[:,:,3],0,1)*255).astype(np.uint8);out[:,:,:3]=np.rint(np.clip(val[:,:,:3]/np.maximum(val[:,:,3:4],1e-8),0,255)).astype(np.uint8)
 expected=np.array(Image.open(d/'rgba.png').convert('RGBA'));diff=int(np.any(expected!=out,axis=2).sum());a.output.parent.mkdir(parents=True,exist_ok=True);Image.fromarray(out).save(a.output);print(json.dumps({'asset':a.asset,'changed_pixels':diff,'pixel_exact':diff==0}));raise SystemExit(bool(diff))
if __name__=='__main__':main()
