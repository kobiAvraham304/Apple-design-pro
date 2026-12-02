#!/usr/bin/env python3
"""Optional local RGB pixel comparison; no uploads and no quality score."""
import argparse,json,sys
from pathlib import Path
def compare(before,after,threshold=16,out=None):
    from PIL import Image,ImageChops
    if type(threshold) is not int or not 0<=threshold<=255: raise ValueError('Threshold 0–255 required')
    with Image.open(before) as a, Image.open(after) as b:
        if a.size!=b.size: raise ValueError('Image dimensions differ; comparable captures required')
        if a.width*a.height>20_000_000: raise ValueError('Image exceeds 20 megapixels')
        if a.mode!='RGB' or b.mode!='RGB': raise ValueError('Use opaque RGB screenshots; convert explicitly first')
        diff=ImageChops.difference(a,b);r,g,bl=diff.split();peak=ImageChops.lighter(ImageChops.lighter(r,g),bl);mask=peak.point(lambda v:255 if v>threshold else 0);changed=mask.histogram()[255];total=a.width*a.height
        if out:
            path=Path(out)
            if path.exists() or path.resolve() in (Path(before).resolve(),Path(after).resolve()): raise ValueError('Output must be a new file')
            with path.open('xb') as f: mask.save(f,format='PNG')
        return {'width':a.width,'height':a.height,'threshold':threshold,'changed_pixels':changed,'changed_fraction':changed/total,'limits':'Pixel change signal only; not a quality or regression verdict.'}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('before');p.add_argument('after');p.add_argument('--threshold',type=int,default=16);p.add_argument('--out');a=p.parse_args()
    try: print(json.dumps(compare(a.before,a.after,a.threshold,a.out),indent=2));return 0
    except (OSError,ValueError,ImportError) as e: print(str(e),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
