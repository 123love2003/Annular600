from pathlib import Path
import json,math,argparse
import numpy as np,cv2
from PIL import Image
ASSET_CACHE={}
def dump(p,d):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2))
def save(p,a):
 p.parent.mkdir(parents=True,exist_ok=True);(Image.fromarray(a) if isinstance(a,np.ndarray) else a).save(p)
def asset(path):
 key=str(path)
 if key not in ASSET_CACHE:ASSET_CACHE[key]=np.array(Image.open(path).convert('RGBA'))
 return ASSET_CACHE[key]

def stamp_local(asset,M,n):
 h,w=asset.shape[:2];corners=np.array([[0,0,1],[w,0,1],[w,h,1],[0,h,1]])@M.T;lo=np.maximum(0,np.floor(corners.min(0)-3)).astype(int);hi=np.minimum(n,np.ceil(corners.max(0)+3)).astype(int)
 mat=M.copy();mat[:,2]-=lo;p=asset.astype(np.float32)/255;p[:,:,:3]*=p[:,:,3:4];p=cv2.warpAffine(p,mat,tuple(hi-lo),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
 return lo,hi,p

def render_program(path,export=False):
 path=Path(path);s=json.loads(path.read_text());root=path.parent;n=s['canvas_size'][0]
 yy,xx=np.indices((n,n),dtype=np.float32);rr=np.hypot(xx-s['center'][0],yy-s['center'][1]);canvas=np.full((n,n,3),255.,np.float32)
 for layer in s['background']['disks']:
  a=np.clip(layer['radius']+.5-rr,0,1)[:,:,None];canvas[:]=canvas*(1-a)+np.array(layer['color'],np.float32)*a
 ids=np.zeros((n,n),np.uint16);seen=np.zeros((n,n),np.uint8);clearance=np.zeros((n,n),np.uint8);entries=[];bounds={};cover={};collision=0;near=0;edges=0
 for inst in s['instances']:
  a=asset(root/inst['asset']);M=np.array(inst['affine'],np.float64);lo,hi,p=stamp_local(a,M,n);v=canvas[lo[1]:hi[1],lo[0]:hi[0]];v[:]=p[:,:,:3]*255+v*(1-p[:,:,3:4]);mask=p[:,:,3]>.5;roi=seen[lo[1]:hi[1],lo[0]:hi[0]];collision+=int(((roi>0)&mask).sum());roi[mask]+=1;idroi=ids[lo[1]:hi[1],lo[0]:hi[0]];idroi[mask]=inst['numeric_id']
  expanded=cv2.dilate(mask.astype(np.uint8),np.ones((3,3),np.uint8));safe=clearance[lo[1]:hi[1],lo[0]:hi[0]];near+=int(((safe>0)&(expanded>0)).sum());safe[expanded>0]=1
  entry=dict(**inst,bbox=[*lo.tolist(),*hi.tolist()],amodal_area=int(mask.sum()));ring=inst.get('ring_id');edges+=int(np.any(mask[0]) and lo[1]==0)+int(np.any(mask[-1]) and hi[1]==n)
  if ring:
   cover.setdefault(ring,np.zeros((n,n),bool));cover[ring][lo[1]:hi[1],lo[0]:hi[0]]|=p[:,:,3]>0
   r=rr[lo[1]:hi[1],lo[0]:hi[0]][mask];bounds.setdefault(ring,[]);bounds[ring].extend([float(r.min()),float(r.max())])
  if export:
   entry['alpha']=f'instances/{inst["id"]}.png';save(root/entry['alpha'],np.rint(p[:,:,3]*255).astype(np.uint8))
  entries.append(entry)
 result=np.clip(np.rint(canvas),0,255).astype(np.uint8)
 if export:
  transmittance=np.ones((n,n),np.float32)
  for e in reversed(entries):
   x0,y0,x1,y1=e['bbox'];alpha=np.array(Image.open(root/e['alpha'])).astype(np.float32)/255;front=transmittance[y0:y1,x0:x1];e['visible_alpha']=f'instances_visible/{e["id"]}.png';save(root/e['visible_alpha'],np.rint(alpha*front*255).astype(np.uint8));front*=1-alpha
  for e in entries:
   x0,y0,x1,y1=e['bbox'];a=np.array(Image.open(root/e['alpha']));owner=ids[y0:y1,x0:x1];mask=a>127;e['visible_fraction']=float((owner==e['numeric_id']).sum()/max(1,e['amodal_area']));e['occluder_numeric_ids']=[int(v) for v in np.unique(owner[mask]) if v not in [0,e['numeric_id']]];e['mask_scope']='complete transformed primitive before occlusion';e['visible_alpha_definition']='amodal alpha multiplied by transmittance of all later instances'
  dump(root/'instances.json',entries);save(root/'instance_ids.png',Image.fromarray(ids));ringdata=[]
  for ring in s['rings']:
   key=ring['id'];inner=min(bounds[key]);outer=max(bounds[key]);save(root/f'rings/{key}_annulus.png',((rr>=inner)&(rr<=outer)).astype(np.uint8)*255);save(root/f'rings/{key}_foreground.png',cover[key].astype(np.uint8)*255)
   ringdata.append(dict(**ring,measured_inner_radius=inner,measured_outer_radius=outer,annulus_mask=f'rings/{key}_annulus.png',foreground_mask=f'rings/{key}_foreground.png',background_pixels_inside_annulus_are_not_instances=True))
  dump(root/'rings.json',ringdata)
 visibility={e['id']:float((ids==e['numeric_id']).sum()/max(1,e['amodal_area'])) for e in entries}
 return result,dict(overlapping_instance_pixels=collision,clearance_violation_pixels=near,bounds=bounds,edge_contacts=edges,min_visible_fraction=min(visibility.values()) if visibility else 1.,visible_fractions=visibility),cover,ids

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('program');p.add_argument('--output',default='replayed.png');a=p.parse_args();Image.fromarray(render_program(a.program)[0]).save(a.output)
