"""Small-window photometric costs for calibrated stereo candidate ranking."""
from __future__ import annotations
import numpy as np

def _gray(rgb: np.ndarray) -> np.ndarray:
    x = np.asarray(rgb, dtype=np.float32)
    return 0.299*x[...,0] + 0.587*x[...,1] + 0.114*x[...,2]

def _bilinear_gray(image: np.ndarray, xy: np.ndarray):
    gray=_gray(image); h,w=gray.shape
    x,y=xy[:,0],xy[:,1]
    valid=np.isfinite(x)&np.isfinite(y)&(x>=0)&(y>=0)&(x<=w-1)&(y<=h-1)
    sx=np.clip(np.where(np.isfinite(x),x,0),0,w-1)
    sy=np.clip(np.where(np.isfinite(y),y,0),0,h-1)
    x0,y0=np.floor(sx).astype(int),np.floor(sy).astype(int)
    x1,y1=np.minimum(x0+1,w-1),np.minimum(y0+1,h-1)
    wx,wy=sx-x0,sy-y0
    v=((1-wx)*(1-wy)*gray[y0,x0]+wx*(1-wy)*gray[y0,x1]
       +(1-wx)*wy*gray[y1,x0]+wx*wy*gray[y1,x1])
    return v,valid

def patch_match_features(left: np.ndarray, right: np.ndarray,
                         left_xy: np.ndarray, right_xy: np.ndarray,
                         *, radius: int=2):
    """Return normalized grayscale patch SAD, grayscale ZNCC and census Hamming per pair."""
    left=np.asarray(left); right=np.asarray(right)
    lxy=np.asarray(left_xy,dtype=float); rxy=np.asarray(right_xy,dtype=float)
    if left.ndim!=3 or right.ndim!=3 or left.shape[2]!=3 or right.shape[2]!=3:
        raise ValueError("left and right must be HxWx3 RGB images")
    if lxy.ndim!=2 or rxy.shape!=lxy.shape or lxy.shape[1]!=2:
        raise ValueError("coordinate arrays must both have shape (N,2)")
    n=len(lxy); h0,w0=left.shape[:2]; h1,w1=right.shape[:2]
    lx,ly=lxy[:,0],lxy[:,1]; rx,ry=rxy[:,0],rxy[:,1]
    safe_lx=np.clip(np.nan_to_num(lx,nan=0.0),0,w0-1).astype(int)
    safe_ly=np.clip(np.nan_to_num(ly,nan=0.0),0,h0-1).astype(int)
    valid=(np.isfinite(lxy).all(axis=1)&np.isfinite(rxy).all(axis=1)
      &(lx>=radius)&(lx<=w0-1-radius)&(ly>=radius)&(ly<=h0-1-radius)
      &(rx>=radius)&(rx<=w1-1-radius)&(ry>=radius)&(ry<=h1-1-radius))
    if n==0: return np.empty((0,3),dtype=np.float32),valid
    lg=_gray(left); li_center=lg[safe_ly,safe_lx]
    ri_center,ok=_bilinear_gray(right,rxy); valid &= ok
    sad=np.zeros(n); sl=np.zeros(n); sr=np.zeros(n); sl2=np.zeros(n); sr2=np.zeros(n); slr=np.zeros(n)
    census=np.zeros(n); census_count=0; count=float((2*radius+1)**2)
    for oy in range(-radius,radius+1):
      for ox in range(-radius,radius+1):
        lv=lg[np.clip(safe_ly+oy,0,h0-1),np.clip(safe_lx+ox,0,w0-1)]
        rv,ok=_bilinear_gray(right,rxy+np.array([ox,oy],dtype=float)); valid &= ok
        sad += np.abs(lv-rv); sl += lv; sr += rv; sl2 += lv*lv; sr2 += rv*rv; slr += lv*rv
        if ox or oy:
          census += ((lv>=li_center)!=(rv>=ri_center)); census_count += 1
    cov=slr-sl*sr/count
    denom=np.sqrt(np.maximum(sl2-sl*sl/count,0)*np.maximum(sr2-sr*sr/count,0))
    zncc=np.divide(cov,denom,out=np.zeros_like(cov),where=denom>1e-8)
    out=np.column_stack((sad/(count*255.0),np.clip(zncc,-1,1),census/max(census_count,1))).astype(np.float32)
    out[~valid]=0
    return out,valid
