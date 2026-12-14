# Offline replay of selected calculations on saved numerical evidence.
import json, hashlib, math
from decimal import Decimal
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

raw = Path(__file__).with_name('values.json').read_bytes()
check(hashlib.sha256(raw).hexdigest() == '2dbe181c6024dcf8ef1540328b1ddfdf0280fc46c01081a717c42908af93a0db', 'input fingerprint')
data = json.loads(raw)
check(len(data)==4,'four curves')
for name, row in data.items():
    check(abs(row['high']-row['figure'])<=2.5,name+' high amplitude')
    check(len(row['crossings'])==1,name+' crossing count')
    k=row['crossings'][0]
    check(1/1.3<=k/row['reference_k']<=1.3,name+' crossing location')
    print(name,row['high'],k)
print('PASS: selected summary calculations')
