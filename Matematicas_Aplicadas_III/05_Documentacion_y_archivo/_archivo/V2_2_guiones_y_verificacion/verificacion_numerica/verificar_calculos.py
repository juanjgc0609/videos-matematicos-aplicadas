#!/usr/bin/env python3
"""Reproduce los ejemplos numéricos declarados en V014–V020.

Esto verifica consistencia de los modelos/datos fijados en los guiones.
No ejecuta íntegramente los notebooks ni valida datasets externos.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scipy.linalg import lu
from scipy.optimize import least_squares
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.decomposition import PCA

OUT = Path(__file__).with_name("RESULTADOS_VERIFICACION.txt")
results: list[str] = []
def report(name: str, payload: dict):
    results.append(name + "\n" + json.dumps(payload, ensure_ascii=False, indent=2, default=float))
def close(a,b,rtol=1e-6,atol=1e-9):
    return bool(np.allclose(a,b,rtol=rtol,atol=atol))

# V014: PLU and Hilbert conditioning
A=np.array([[0.,2.,1.],[1.,1.,0.],[2.,0.,1.]])
x_true=np.array([1.,2.,-1.])
b=A@x_true
P,L,U=lu(A)
x=np.linalg.solve(A,b)
assert close(x,x_true)
assert close(P@L@U,A)
H=np.fromfunction(lambda i,j: 1.0/(i+j+1),(12,12),dtype=float)
xh_true=np.ones(12)
bh=H@xh_true
xh=np.linalg.solve(H,bh)
rh=np.linalg.norm(H@xh-bh)/np.linalg.norm(bh)
eh=np.linalg.norm(xh-xh_true)/np.linalg.norm(xh_true)
kh=np.linalg.cond(H,2)
assert rh < 1e-12 and 0.10 < eh < 0.16 and kh > 1e15
report("V014 · PLU y matriz de Hilbert", {
    "b_3x3":b.tolist(),"x_resuelta":x.tolist(),"PLU_reconstruye_A":bool(close(P@L@U,A)),
    "hilbert12_kappa2":kh,"hilbert12_residuo_relativo":rh,"hilbert12_error_hacia_delante":eh})

# V015: four fundamental subspaces of 2x3 rank-1 matrix
A2=np.array([[1.,-2.,-2.],[3.,-6.,-6.]])
rank=int(np.linalg.matrix_rank(A2))
# Verify proposed basis vectors lie in relevant spaces and are independent.
col=np.array([1.,3.]); row=np.array([1.,-2.,-2.])
null1=np.array([2.,1.,0.]); null2=np.array([2.,0.,1.]); left=np.array([-3.,1.])
assert rank==1
assert close(A2@null1,[0,0]) and close(A2@null2,[0,0])
assert close(left@A2,[0,0,0])
assert close(np.linalg.matrix_rank(np.column_stack([null1,null2])),2)
report("V015 · cuatro subespacios", {
    "rank":rank,"dim_col":1,"dim_row":1,"dim_null":2,"dim_left_null":1,
    "A_times_null_basis":[(A2@null1).tolist(),(A2@null2).tolist()],"left_null_times_A":(left@A2).tolist()})

# V016: canonical Cuaderno 4 orthogonal projection + separate Cuaderno 5 validation example
A_ls=np.array([[1.,1.],[1.,0.],[1.,-1.]])
b_ls=np.array([2.,-1.,2.])
theta_ls=np.linalg.lstsq(A_ls,b_ls,rcond=None)[0]
p_ls=A_ls@theta_ls
r_ls=b_ls-p_ls
normal=np.cross(A_ls[:,0],A_ls[:,1])
rss=float(r_ls@r_ls)
assert close(theta_ls,[1.,0.])
assert close(p_ls,[1.,1.,1.])
assert close(r_ls,[1.,-2.,1.])
assert close(A_ls.T@r_ls,[0.,0.])
assert close(A_ls.T@A_ls,np.diag([3.,2.]))
assert close(A_ls.T@b_ls,[3.,0.])
assert abs(rss-6.)<1e-12 and abs(np.linalg.norm(r_ls)-np.sqrt(6))<1e-12
assert close(normal,[ -1.,2.,-1.]) or close(normal,[1.,-2.,1.])
for delta in (np.array([0.1,0.]),np.array([0.,0.1]),np.array([-0.2,0.15])):
    p_alt=A_ls@(theta_ls+delta)
    assert np.linalg.norm(b_ls-p_alt)**2 > rss
# The plot in the data plane uses x=(1,0,-1), y=(2,-1,2), y_hat=1.
x_data=A_ls[:,1]
y_data=b_ls
assert close(x_data,[1.,0.,-1.]) and close(y_data,[2.,-1.,2.])
assert close(np.full(3,theta_ls[0])+theta_ls[1]*x_data,[1.,1.,1.])

# Separate Cuaderno 5 example: 80 synthetic sine observations, seed=77, split random_state=12.
rng=np.random.default_rng(77)
xx=np.linspace(-2,2,80).reshape(-1,1)
yy=np.sin(1.4*xx[:,0]) + .12*rng.normal(size=len(xx))
xtr,xtemp,ytr,ytemp=train_test_split(xx,yy,test_size=.4,random_state=12)
xv,xt,yv,yt=train_test_split(xtemp,ytemp,test_size=.5,random_state=12)
mses={}; models={}
for deg in [1,3,8]:
    model=make_pipeline(PolynomialFeatures(deg,include_bias=False),StandardScaler(),LinearRegression())
    model.fit(xtr,ytr); models[deg]=model
    mses[deg]={"train":float(mean_squared_error(ytr,model.predict(xtr))),
               "validation":float(mean_squared_error(yv,model.predict(xv)))}
best=min(mses,key=lambda d:mses[d]["validation"])
mses[best]["test_once"]=float(mean_squared_error(yt,models[best].predict(xt)))
assert best==3
report("V016 · Cuaderno 4: proyección canónica y Cuaderno 5: validación separada", {
    "A":A_ls.tolist(),"b":b_ls.tolist(),"theta_hat":theta_ls.tolist(),"p":p_ls.tolist(),
    "r=b-p":r_ls.tolist(),"A_transpose_r":(A_ls.T@r_ls).tolist(),
    "normal_vector":normal.tolist(),"RSS":rss,"distance":float(np.linalg.norm(r_ls)),
    "A_transpose_A":(A_ls.T@A_ls).tolist(),"A_transpose_b":(A_ls.T@b_ls).tolist(),
    "MSE_by_degree_Cuaderno5":mses,"validation_choice":best})

# V017: symmetric eigenexample, non-diagonalizable case, tridiagonal spectrum
S=np.array([[2.,1.],[1.,2.]])
lam_s=np.linalg.eigvalsh(S)[::-1]
N=np.array([[0.,1.],[0.,0.]])
alg_mult=int(np.sum(np.isclose(np.linalg.eigvals(N),0)))
rankN=int(np.linalg.matrix_rank(N))
T=np.array([[4.,1.,0.],[1.,3.,1.],[0.,1.,2.]])
lam_T=np.linalg.eigvalsh(T)
assert close(lam_s,[3.,1.])
assert alg_mult==2 and rankN==1
assert close(lam_T,[1.2679491924,3.,4.7320508076],rtol=1e-7)
report("V017 · espectro", {"eigenvalues_S":lam_s.tolist(),"nilpotent_algebraic_mult_zero":alg_mult,"nilpotent_rank":rankN,"tridiagonal_eigenvalues":lam_T.tolist()})

# V018: Tikhonov diagonal example
Ainv=np.diag([1.,0.01]); xtrue=np.array([1.,1.]); eta=np.array([0.,0.005]); bobs=Ainv@xtrue+eta
xnaive=np.linalg.solve(Ainv,bobs)
def tikh(lam): return (Ainv.T@Ainv+lam**2*np.eye(2)) @ np.linalg.solve(Ainv.T@bobs,bobs) if False else (np.linalg.solve(Ainv.T@Ainv+lam**2*np.eye(2),Ainv.T@bobs))
x005=tikh(.005); x02=tikh(.02)
assert close(xnaive,[1.,1.5])
assert close(x005,[1/(1+.005**2), .01*.015/(.01**2+.005**2)])
assert close(x02,[1/(1+.02**2), .01*.015/(.01**2+.02**2)])
report("V018 · Tikhonov", {"b_observed":bobs.tolist(),"x_direct":xnaive.tolist(),"x_lambda_0_005":x005.tolist(),"x_lambda_0_02":x02.tolist()})

# V019: five-point nonlinear least squares and GN/LM one-step example
T5=np.array([0.,1.,2.,3.,4.]); Y5=np.array([5.0,3.1,2.0,1.3,0.9])
def res5(p):
    a,k,c=p; return a*np.exp(-k*T5)+c-Y5
fit5=least_squares(res5,[4.,.4,.1])
sj=np.linalg.svd(fit5.jac,compute_uv=False)
# seeded interactive experiment in Cuaderno 10
rng=np.random.default_rng(13)
t35=np.linspace(0,4,35)
ytrue35=2.4*np.exp(-.75*t35)+.35
yobs35=ytrue35+.04*rng.normal(size=t35.size)
def residual35(p): return p[0]*np.exp(-p[1]*t35)+p[2]-yobs35
p0=np.array([1.2,.25,.1]); r0=residual35(p0)
J=np.column_stack([np.exp(-p0[1]*t35),-p0[0]*t35*np.exp(-p0[1]*t35),np.ones_like(t35)])
pgn=np.linalg.lstsq(J,-r0,rcond=None)[0]
cost0=.5*float(r0@r0)
cost_gn=.5*float(residual35(p0+pgn)@residual35(p0+pgn))
def lmstep(mu):
    Ja=np.vstack([J,np.sqrt(mu)*np.eye(3)])
    rhs=np.r_[-r0,np.zeros(3)]
    p=np.linalg.lstsq(Ja,rhs,rcond=None)[0]
    rr=residual35(p0+p)
    return p,.5*float(rr@rr)
p_lm01,c_lm01=lmstep(.1); p_lm1,c_lm1=lmstep(1.)
fit_lm=least_squares(residual35,p0,method='lm',max_nfev=300)
assert close(fit5.x,[4.70273806,.51203808,.29430466],rtol=1e-6)
assert close(sj,[6.24754529,1.37357130,.29902128],rtol=1e-6)
assert cost_gn>cost0 and c_lm01<cost0 and c_lm1<cost0
assert close(fit_lm.x,[2.40388716,.73831366,.34961470],rtol=2e-5)
report("V019 · GN, LM e identificabilidad", {"fit_5_points":fit5.x.tolist(),"residual_norm_5":float(np.linalg.norm(fit5.fun)),"jacobian_singular_values_5":sj.tolist(),"seed13_cost_initial":cost0,"cost_after_full_GN_step":cost_gn,"cost_after_LM_mu_0_1":c_lm01,"cost_after_LM_mu_1":c_lm1,"fit_35_seed13":fit_lm.x.tolist(),"final_cost_35":float(fit_lm.cost)})

# V020: PCA/covariance, standardization, and leak-free split
rng=np.random.default_rng(14)
covgen=np.array([[2.5,1.6],[1.6,1.4]])
X=rng.multivariate_normal([1.,-1.],covgen,size=180)
Xc=X-X.mean(axis=0)
Sx=Xc.T@Xc/(len(X)-1)
lam,Q=np.linalg.eigh(Sx); order=np.argsort(lam)[::-1]; lam=lam[order]; Q=Q[:,order]
var=lam/lam.sum()
U,s,Vt=np.linalg.svd(Xc,full_matrices=False)
var_svd=s**2/np.sum(s**2)
Xhat=(U[:,:1]*s[:1])@Vt[:1,:]
err_rank1=np.linalg.norm(Xc-Xhat,'fro')/np.linalg.norm(Xc,'fro')
cor=Sx[0,1]/np.sqrt(Sx[0,0]*Sx[1,1])
Sstd=np.corrcoef(X,rowvar=False); lamstd=np.linalg.eigvalsh(Sstd)[::-1]; varstd=lamstd/lamstd.sum()
rng=np.random.default_rng(120)
Xd=rng.normal(size=(240,4)) @ np.array([[2.,0.,0.,0.],[.7,1.,0.,0.],[0.,.3,.8,0.],[0.,0.,.2,.4]])
Xtr,Xrest=train_test_split(Xd,test_size=.4,random_state=12)
Xv,Xte=train_test_split(Xrest,test_size=.5,random_state=12)
sc=StandardScaler().fit(Xtr); Ztr=sc.transform(Xtr)
pca=PCA(n_components=2).fit(Ztr)
assert close(var,[.93039791,.06960209],rtol=1e-6)
assert close(var_svd,var,rtol=1e-8)
assert close(varstd,[.92529850,.07470150],rtol=1e-6)
assert close([len(Xtr),len(Xv),len(Xte)],[144,48,48])
assert close(pca.explained_variance_ratio_,[.38926066,.27235788],rtol=1e-6)
report("V020 · PCA, SVD y validación", {"sample_mean":X.mean(axis=0).tolist(),"sample_covariance":Sx.tolist(),"correlation":float(cor),"eigenvalues":lam.tolist(),"variance_explained":var.tolist(),"PC1":Q[:,0].tolist(),"SVD_variance_explained":var_svd.tolist(),"rank1_relative_reconstruction_error":float(err_rank1),"standardized_variance_explained":varstd.tolist(),"train_val_test_sizes":[len(Xtr),len(Xv),len(Xte)],"train_only_PCA_two_component_variance":pca.explained_variance_ratio_.tolist()})

OUT.write_text("VERIFICACIÓN NUMÉRICA — MATEMÁTICAS APLICADAS III\n\n"+"\n\n".join(results)+"\n\nESTADO: todas las aserciones ejecutadas pasaron. Estas pruebas verifican los ejemplos y valores declarados; no equivalen a una ejecución integral de los notebooks ni a validación experimental de aplicaciones.\n",encoding='utf-8')
print(OUT.read_text(encoding='utf-8'))
