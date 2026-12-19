#!/usr/bin/env python3
from pathlib import Path
import re, csv, hashlib
import numpy as np
BASE=Path(__file__).resolve().parent.parent
ids={
 'V014':'VID-MAIII-U1-01','V015':'VID-MAIII-U1-02',
 'V016':'VID-MAIII-U2-01','V017':'VID-MAIII-U2-02',
 'V018':'VID-MAIII-U3-01','V019':'VID-MAIII-U3-02','V020':'VID-MAIII-U3-03'}
count=0
for vid,curr in ids.items():
    folder=next(BASE.glob(vid+'_*'))
    text=(folder/'guion.md').read_text(encoding='utf-8')
    scenes=re.findall(r'^## Escena (\d+)',text,re.M)
    assert scenes==[str(i) for i in range(1,9)], (folder.name,scenes)
    with (folder/'storyboard.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f)); headers=list(rows[0])
    assert len(rows)==8,(folder.name,len(rows))
    required={'scene_id','spoken_anchor','visual_state_before','position_and_safe_zone','hold_or_read_time'}
    assert required.issubset(headers),(folder.name,headers)
    assert any(c in headers for c in ('visible_action','visible_action_and_transform'))
    assert any(c in headers for c in ('meaning_proved','mathematical_meaning'))
    assert any(c in headers for c in ('verification_note','fidelity_check'))
    assert all(r.get('spoken_anchor') for r in rows)
    assert all(r.get('hold_or_read_time') for r in rows)
    assert curr in text or curr in (folder/'ficha.md').read_text(encoding='utf-8')
    count+=1

# Cuaderno 4 / V016 canonical consistency.
v016=(BASE/'V016_MINIMOS_CUADRADOS'/'guion.md').read_text(encoding='utf-8')
ficha=(BASE/'V016_MINIMOS_CUADRADOS'/'ficha.md').read_text(encoding='utf-8')
source=(BASE/'V016_MINIMOS_CUADRADOS'/'fuentes_y_alcance.md').read_text(encoding='utf-8')
assert 'b=(2,−1,2)' in v016 or 'b=(2,-1,2)' in v016
assert 'r=b−p=(1,−2,1)' in v016 or 'r=b-p=(1,-2,1)' in v016
assert 'A=[[1,1],[1,0],[1,-1]]' in ficha
assert 'b=[2,-1,2]' in ficha
assert 'Cuaderno_05_ajuste_de_datos_y_validacion.ipynb' in source
A=np.array([[1.,1.],[1.,0.],[1.,-1.]])
b=np.array([2.,-1.,2.]); th=np.linalg.lstsq(A,b,rcond=None)[0]; p=A@th; r=b-p
assert np.allclose(th,[1,0]) and np.allclose(p,[1,1,1]) and np.allclose(r,[1,-2,1])
assert np.allclose(A.T@r,0,atol=1e-12) and abs(r@r-6)<1e-12

# V019 links to Entrega 6, not PCA simulator/Entrega 7.
ficha19=(BASE/'V019_AJUSTE_NO_LINEAL'/'ficha.md').read_text(encoding='utf-8')
sources19=(BASE/'V019_AJUSTE_NO_LINEAL'/'fuentes_y_alcance.md').read_text(encoding='utf-8')
guion19=(BASE/'V019_AJUSTE_NO_LINEAL'/'guion.md').read_text(encoding='utf-8')
story19=(BASE/'V019_AJUSTE_NO_LINEAL'/'storyboard.csv').read_text(encoding='utf-8-sig')
assert 'Entrega 6' in ficha19 and 'Entrega 6' in guion19
assert 'no debe enlazarse desde este episodio' in sources19 and 'corresponde a V020' in sources19
assert 'Cinco observaciones, tres parámetros' in story19
assert 'sensibilidad desigual' in guion19

# V020 still uses Entrega 7 and the two datasets are labelled separately.
v020=(BASE/'V020_PCA_ANALISIS_DE_DATOS'/'guion.md').read_text(encoding='utf-8')
assert 'Entrega 7' in v020 and '240×4' in v020 and '180×2' in v020

print(f'PASS: {count} scripts; 56 storyboard rows; 12 storyboard fields; V016 canonical projection; V019 traceability; V020 dataset split')
