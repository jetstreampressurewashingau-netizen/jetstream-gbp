import torch, sys, numpy as np, time
from PIL import Image
from spandrel import ModelLoader
torch.set_num_threads(2)
m = ModelLoader().load_from_file('/tmp/w.pth').eval()
def up4(im, tile=128, pad=12):
    a = np.array(im.convert('RGB'))
    H,W,_ = a.shape
    out = np.zeros((H*4,W*4,3),np.uint8)
    for y in range(0,H,tile):
        for x in range(0,W,tile):
            y0,x0=max(0,y-pad),max(0,x-pad); y1,x1=min(H,y+tile+pad),min(W,x+tile+pad)
            t=torch.from_numpy(a[y0:y1,x0:x1].copy()).float().div(255).permute(2,0,1)[None]
            with torch.no_grad(): r=m(t)[0].permute(1,2,0).clamp(0,1).numpy()
            r=(r*255).astype('uint8')
            ys,xs=(y-y0)*4,(x-x0)*4
            h=min(tile,H-y)*4; w=min(tile,W-x)*4
            out[y*4:y*4+h,x*4:x*4+w]=r[ys:ys+h,xs:xs+w]
    return Image.fromarray(out)
if __name__=='__main__':
    im=Image.open('repo/posts/corinda-tile-roof-sbs.jpg').convert('RGB'); w,h=im.size
    half=im.crop((0,0,w//2,h)); print(half.size,flush=True)
    t=time.time(); o=up4(half); print(o.size,time.time()-t,flush=True)
    o.save('/tmp/up_test.png')
