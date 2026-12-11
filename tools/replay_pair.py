"""Replay saved before/after construction and compare decoded pixels."""
from pathlib import Path
import argparse, importlib.util, json
import numpy as np
from PIL import Image

def main():
    p=argparse.ArgumentParser();p.add_argument('--dataset',type=Path,default=Path('dataset'));p.add_argument('--pair',default='N203_V1_C07');p.add_argument('--output',type=Path,default=Path('replay_output'));a=p.parse_args()
    spec=importlib.util.spec_from_file_location('annular_renderer',a.dataset/'render.py');renderer=importlib.util.module_from_spec(spec);spec.loader.exec_module(renderer)
    pairs=json.loads((a.dataset/'pairs.json').read_text(encoding='utf-8'));pair=next((v for v in pairs if v['id']==a.pair),None)
    if pair is None:raise SystemExit('Unknown pair ID: '+a.pair)
    a.output.mkdir(parents=True,exist_ok=True);report={'pair':a.pair,'sides':{}}
    for side in ['before','after']:
        folder=a.dataset/pair[side];rgb=renderer.render_program(folder/'program.json')[0];expected=np.asarray(Image.open(folder/'image.png').convert('RGB'));changed=int(np.any(rgb!=expected,axis=2).sum());Image.fromarray(rgb).save(a.output/(side+'.png'));report['sides'][side]={'pixel_exact':changed==0,'changed_pixels':changed,'max_channel_error':int(np.abs(rgb.astype(np.int16)-expected.astype(np.int16)).max())}
    report['passed']=all(v['pixel_exact'] for v in report['sides'].values());(a.output/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2));raise SystemExit(0 if report['passed'] else 1)
if __name__=='__main__':main()
