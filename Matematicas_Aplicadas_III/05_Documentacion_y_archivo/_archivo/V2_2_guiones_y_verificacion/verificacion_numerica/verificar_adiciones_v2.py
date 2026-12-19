#!/usr/bin/env python3
"""Verifica las adiciones matemáticas editoriales de la versión V2."""
from pathlib import Path
import csv, numpy as np
BASE=Path(__file__).resolve().parent
# V016: canonical Cuaderno 4 projection of b onto the 2D column-space plane in R^3
A=np.array([[1.,1.],[1.,0.],[1.,-1.]])
b=np.array([2.,-1.,2.])
theta=np.linalg.lstsq(A,b,rcond=None)[0]
p=A@theta
r=b-p
n=np.cross(A[:,0],A[:,1])
assert np.allclose(theta,[1.,0.],atol=1e-12)
assert np.allclose(p,[1.,1.,1.],atol=1e-12)
assert np.allclose(r,[1.,-2.,1.],atol=1e-12)
assert np.allclose(A.T@r,[0.,0.],atol=1e-12)
assert np.allclose(A.T@A,np.diag([3.,2.]),atol=1e-12)
assert np.allclose(A.T@b,[3.,0.],atol=1e-12)
assert abs(np.linalg.norm(r)-np.sqrt(6))<1e-12
assert abs(np.dot(r,r)-6)<1e-12  # RSS equals squared projection distance
assert np.allclose(r,n,atol=1e-12) or np.allclose(r,-n,atol=1e-12)
for delta in (np.array([0.1,0.0]), np.array([0.0,0.1]), np.array([-0.2,0.15])):
    p_alt=A@(theta+delta)
    assert np.linalg.norm(b-p_alt)**2 > np.linalg.norm(r)**2
# Data-plane view of the same example: x=(1,0,-1), y=(2,-1,2), fitted line y=1.
x_data=A[:,1]; y_data=b; yhat=theta[0]+theta[1]*x_data
assert np.allclose(x_data,[1.,0.,-1.]) and np.allclose(y_data,[2.,-1.,2.])
assert np.allclose(yhat,[1.,1.,1.])
# V018: regenerate curve L and compare with distributed CSV
L=np.eye(2); As=np.diag([1.,.01]); xtrue=np.array([1.,1.]); eta=np.array([0.,.005]); bs=As@xtrue+eta
lams=np.logspace(-4,0,9); calc=[]
for lam in lams:
    x=np.linalg.solve(As.T@As+lam**2*(L.T@L),As.T@bs)
    calc.append([lam,np.linalg.norm(As@x-bs),np.linalg.norm(L@x),*x])
with (BASE/'curva_l.csv').open(encoding='utf-8') as f:
    data=list(csv.DictReader(f))
assert len(data)==9
for row,vals in zip(data,calc):
    for key,val in zip(['lambda','norma_residuo_2','norma_solucion_2','x1_lambda','x2_lambda'],vals):
        assert abs(float(row[key])-val)<1e-9
assert calc[0][1] < calc[-1][1] and calc[0][2] > calc[-1][2]
print('PASS V016 projection geometry: theta, p, r, perpendicularity, normal, RSS=distance² and nearest-point checks')
print('PASS V018 L-curve: 9 lambda values; residual and solution norms reproduced from script')
