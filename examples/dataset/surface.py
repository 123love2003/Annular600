import numpy as np, cv2, math
from PIL import Image,ImageDraw
def apply_surface(a,style,seed):
 if style=='flat':return a
 h,w=a.shape[:2];yy,xx=np.indices((h,w),dtype=np.float32);x=xx/max(1,w-1);y=yy/max(1,h-1)
 rgb=a[:,:,:3].astype(np.float32);weight=np.clip((rgb.max(2)-65)/90,0,1)
 highlight=.13*np.exp(-((x-.68)**2/.21+(y-.40)**2/.28));shade=.10*(1-x)**1.4
 painted=rgb*(1-shade[:,:,None]*weight[:,:,None])+(255-rgb)*highlight[:,:,None]*weight[:,:,None]
 if style=='fine_grain':painted+=np.random.default_rng(seed).normal(0,.8,(h,w,1))*weight[:,:,None]
 support=(a[:,:,3]>240).astype(np.uint8);edge=cv2.distanceTransform(support,cv2.DIST_L2,5)
 ink=(rgb.max(2)<100).astype(np.uint8);inkdist=cv2.distanceTransform(1-ink,cv2.DIST_L2,5)
 protected=np.clip((edge-3)/3,0,1)*np.clip((inkdist-2)/3,0,1)*weight
 line=np.zeros((h,w),np.float32)
 if style in ['soft_gradient','fine_grain']:
  mask=Image.new('L',(w*3,h*3));draw=ImageDraw.Draw(mask);thick=max(2,round(min(w,h)*.009*3))
  def curve(points):draw.line([(round(px*w*3),round(py*h*3)) for px,py in points],fill=255,width=thick,joint='curve')
  curve([(float(t),.5+.035*math.sin(t*math.pi)) for t in np.linspace(.17,.89,100)])
  for t in [.27,.42,.57,.72]:
   for sign in [-1,1]:curve([(t+.17*float(u),.5+sign*(.05*float(u)+.30*float(u)**.8)) for u in np.linspace(0,1,50)])
  line=np.array(mask.resize((w,h),Image.Resampling.LANCZOS)).astype(np.float32)/255
 elif style=='contour_glaze':
  spacing=max(9,min(w,h)*.11)
  for offset in [spacing,spacing*1.9]:line=np.maximum(line,np.clip(1-np.abs(edge-offset)/1.15,0,1))
 elif style=='fine_lines':
  mask=Image.new('L',(w*3,h*3));draw=ImageDraw.Draw(mask)
  for shift in [-.24,-.08,.08,.24]:
   pts=[(int(t*w*3),int((.5+shift+.09*math.sin(t*math.pi*1.5))*h*3)) for t in np.linspace(.12,.9,120)];draw.line(pts,fill=255,width=max(2,round(min(w,h)*.008*3)),joint='curve')
  line=np.array(mask.resize((w,h),Image.Resampling.LANCZOS)).astype(np.float32)/255
 opacity=(line*protected*.32)[:,:,None];linecolor=painted*.55+np.array([125,96,57],np.float32)*.18
 painted=painted*(1-opacity)+linecolor*opacity;b=a.copy();b[:,:,:3]=np.clip(np.rint(painted),0,255).astype(np.uint8);return b
