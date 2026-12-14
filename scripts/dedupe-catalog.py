import json, os, collections
ROOT=os.path.join(os.path.dirname(__file__),'..')
def p(*a): return os.path.join(ROOT,*a)
seed=json.load(open(p('data','seed.json'),encoding='utf-8'))
seen=set(); out=[]
for prod in seed['products']:
    key=prod['TenSP'].strip().lower()
    if key in seen: continue
    seen.add(key); out.append(prod)
seed['products']=out
json.dump(seed,open(p('data','seed.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump(out,open(p('data','products.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
open(p('js','seed-data.js'),'w',encoding='utf-8').write('window.HZ_SEED='+json.dumps(seed,ensure_ascii=False)+';\n')
print('total',len(out))
print(collections.Counter(x['MaDM'] for x in out))
codes=[x['MaSP'] for x in out]
print('unique codes',len(set(codes)), 'range', codes[0], codes[-1])
