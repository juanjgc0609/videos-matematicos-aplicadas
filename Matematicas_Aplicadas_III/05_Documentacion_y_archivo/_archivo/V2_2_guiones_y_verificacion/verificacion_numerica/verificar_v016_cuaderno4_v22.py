import numpy as np, json
from pathlib import Path
A=np.array([[1.,1.],[1.,0.],[1.,-1.]])
b=np.array([2.,-1.,2.])
x=np.linalg.lstsq(A,b,rcond=None)[0]
p=A@x; r=b-p
normal=np.cross(A[:,0],A[:,1])
checks={
 "A_shape":list(A.shape),"rank":int(np.linalg.matrix_rank(A)),"x_hat":x.tolist(),
 "projection_p":p.tolist(),"residual_b_minus_p":r.tolist(),
 "A_transpose_r":(A.T@r).tolist(),"normal":normal.tolist(),
 "residual_norm":float(np.linalg.norm(r)),"RSS":float(r@r),
 "normal_eq_left":(A.T@A@x).tolist(),"normal_eq_right":(A.T@b).tolist()
}
assert np.allclose(x,[1,0])
assert np.allclose(p,[1,1,1])
assert np.allclose(r,[1,-2,1])
assert np.allclose(A.T@r,[0,0])
assert np.allclose(A.T@A,np.diag([3,2])) and np.allclose(A.T@b,[3,0])
assert abs(r@r-6)<1e-12
for delta in [np.array([.1,0]),np.array([0,.1]),np.array([-.2,.15])]:
    assert np.linalg.norm(b-A@(x+delta))**2 > r@r
out=Path(__file__).with_name('RESULTADOS_CUADERNO4_V016_V22.json')
out.write_text(json.dumps(checks,indent=2),encoding='utf-8')
print('PASS: Cuaderno 4/V016 canonical projection; all checks passed')
print(json.dumps(checks,indent=2))
