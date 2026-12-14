import json, os, re, math, unicodedata, collections
ROOT=os.path.join(os.path.dirname(__file__),'..')
def p(*a): return os.path.join(ROOT,*a)
def strip_accents(s):
    s=s.replace('đ','d').replace('Đ','D')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn').lower()
STOP=set('va o cua la co cho trong voi va cac nhung mot nhieu cho duoc tsan pham danh muc theo'.split())
def tokens(text):
    return [t for t in re.findall(r'[a-z0-9]+', strip_accents(text or '')) if len(t)>1 and t not in STOP]
seed=json.load(open(p('data','seed.json'),encoding='utf-8')) if os.path.exists(p('data','seed.json')) else json.load(open(p('data','products.json'),encoding='utf-8'))
prods = seed['products'] if isinstance(seed,dict) else seed
# add one DM05 product if needed to reach >=10 per category
from collections import Counter
cnt=Counter(x['MaDM'] for x in prods)
added=None
if cnt.get('DM05',0)<10:
    code='SP053'
    if not any(x['MaSP']==code for x in prods):
        row={"MaSP":code,"TenSP":"Chậu cây treo macrame Bohemian","MaDM":"DM05","MaTH":"TH02","TenDM":"Trang trí","TenTH":"Nordic Craft","GiaGoc":890000,"GiaKhuyenMai":690000,
        "DanhSachHinhAnh":["assets/images/products/sp011.svg","assets/images/products/sp011-2.svg","assets/images/products/sp011-3.svg"],
        "ThanhPhan":"Dây cotton macrame đan tay, chậu đất nung tráng men","CongDung":"Chậu cây treo trang trí góc cửa sổ, ban công tạo mảng xanh boho",
        "MoTaChiTiet":"Chậu cây treo macrame Bohemian; bảo hành dây treo 12 tháng; vệ sinh bằng khăn khô.","TonKho":19,"LuotBan":143,"LaNoiBat":False,"LaBanChay":True,"TrangThai":"Hoạt động","MauSac":["Kem tự nhiên","Nâu đất"],"NgayThem":"2026-12-05","TuKhoa":"chau cay treo macrame bohemian trang tri ban cong","MoTaNgan":"Chậu cây treo trang trí góc cửa sổ, ban công tạo mảng xanh boho"}
        # reuse sp042 images if exist else sp011
        import glob
        cand=sorted(glob.glob(p('assets','images','products','sp04*.svg')))
        if cand:
            main=cand[0].replace(ROOT+'/','').replace('\\','/')
            row['DanhSachHinhAnh']=[main]+[c.replace(ROOT+'/','').replace('\\','/') for c in cand[1:3]] or [main]
        prods.append(row); added=code
        if isinstance(seed,dict):
            json.dump(seed,open(p('data','seed.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
        json.dump(prods,open(p('data','products.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
        open(p('js','seed-data.js'),'w',encoding='utf-8').write('window.HZ_SEED='+json.dumps({"categories":seed.get('categories',[]),"brands":seed.get('brands',[]),"products":prods,"promotions":seed.get('promotions',[])},ensure_ascii=False)+';\n')
        print('added',code, Counter(x['MaDM'] for x in prods))
# TF-IDF index
docs=[]
for pr in prods:
    text=' '.join([pr.get('TenSP',''),pr.get('TenDM',''),pr.get('TenTH',''),pr.get('ThanhPhan',''),pr.get('CongDung',''),pr.get('TuKhoa',''),pr.get('MoTaChiTiet','')])
    docs.append(tokens(text))
N=len(docs); df=collections.Counter()
for d in docs:
    for t in set(d): df[t]+=1
idf={t: round(math.log((N+1)/(c+1))+1,4) for t,c in df.items()}
index=[]
for pr,d in zip(prods,docs):
    tf=collections.Counter(d); vec={t: round((1+math.log(c))*idf[t],4) for t,c in tf.items()}
    norm=math.sqrt(sum(v*v for v in vec.values())) or 1
    vec={t: round(v/norm,4) for t,v in vec.items()}
    index.append({"MaSP":pr['MaSP'],"tokens":vec})
out={"version":1,"model":"tfidf-charword-cosine-v1","nDocs":N,"vocabSize":len(idf),"idfTop":sorted(idf.items(),key=lambda x:-x[1])[:30],"normalized":True,"products":index}
json.dump(out,open(p('data','vector-index.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('index',N,'docs vocab',len(idf),'-> data/vector-index.json')
print(Counter(x['MaDM'] for x in prods))
