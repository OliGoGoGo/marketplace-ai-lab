"""Real coupon survey EDA and a transparent acceptance-probability baseline.
No causal uplift or observed redemption is estimated. Python standard library only.
"""
import argparse,collections,csv,hashlib,io,json,math,pathlib,urllib.request,zipfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
def download():
    m=json.loads((ROOT/'coupon/docs/source_manifest.json').read_text())
    p=ROOT/'data/raw'/m['file']; p.parent.mkdir(exist_ok=True,parents=True)
    if not p.exists():
        payload=urllib.request.urlopen(m['archive_url'],timeout=90).read()
        if hashlib.sha256(payload).hexdigest()!=m['archive_sha256']: raise ValueError('Archive hash mismatch')
        with zipfile.ZipFile(io.BytesIO(payload)) as z: p.write_bytes(z.read(m['file']))
    if hashlib.sha256(p.read_bytes()).hexdigest()!=m['file_sha256']: raise ValueError('Input hash mismatch')
    return p
MISSING={'','nan','null','NA'}
def profile(row):
    # All predictors, including coupon/context, form a profile group. No label in hash.
    return json.dumps([(k,v) for k,v in sorted(row.items()) if k!='Y'],separators=(',',':'))
def partition(key):
    bucket=int(hashlib.sha256(('coupon-v1:'+key).encode()).hexdigest()[:8],16)%100
    return 'train' if bucket<70 else ('validation' if bucket<85 else 'test')
def auc(ys,ps):
    # Mann-Whitney rank AUC; ties receive average rank.
    pairs=sorted(zip(ps,ys)); n1=sum(ys); n0=len(ys)-n1
    if not n1 or not n0: return None
    rank_sum=0; i=0
    while i<len(pairs):
        j=i+1
        while j<len(pairs) and pairs[j][0]==pairs[i][0]: j+=1
        rank_sum+=sum(y for _,y in pairs[i:j])*((i+1+j)/2)
        i=j
    return (rank_sum-n1*(n1+1)/2)/(n1*n0)
def evaluate(rows,fn):
    ys=[int(r['Y']) for r in rows]; ps=[min(1-1e-12,max(1e-12,fn(r))) for r in rows]
    return {'n':len(rows),'acceptance_rate':sum(ys)/len(ys),'brier':sum((p-y)**2 for p,y in zip(ps,ys))/len(ys),'log_loss':-sum(y*math.log(p)+(1-y)*math.log(1-p) for p,y in zip(ps,ys))/len(ys),'roc_auc':auc(ys,ps)}
def fit_coupon(rows,alpha):
    base=sum(int(r['Y']) for r in rows)/len(rows); counts=collections.Counter(); yes=collections.Counter()
    for r in rows: counts[r['coupon']]+=1; yes[r['coupon']]+=int(r['Y'])
    probs={k:(yes[k]+alpha*base)/(n+alpha) for k,n in counts.items()}
    return lambda r:probs.get(r['coupon'],base),probs

def main():
    p=download()
    with p.open(newline='') as f: rows=list(csv.DictReader(f))
    if set(r['Y'] for r in rows)!={'0','1'}: raise ValueError('Unexpected label')
    signatures=[profile(r) for r in rows]
    split={k:[] for k in ['train','validation','test']}
    for row,sig in zip(rows,signatures): split[partition(sig)].append(row)
    base=sum(int(r['Y']) for r in split['train'])/len(split['train'])
    candidates=[]
    for alpha in [1,10,100]:
        fn,_=fit_coupon(split['train'],alpha)
        candidates.append({'smoothing':alpha,**evaluate(split['validation'],fn)})
    best=min(candidates,key=lambda r:r['log_loss'])['smoothing']
    fn,probs=fit_coupon(split['train'],best)
    groups={}
    for field in ['coupon','expiration','destination','time','toCoupon_GEQ15min']:
        counts=collections.Counter(r[field] for r in rows); positive=collections.Counter()
        for r in rows: positive[r[field]]+=int(r['Y'])
        groups[field]=[{field:k,'n':counts[k],'accepted':positive[k],'acceptance_rate':positive[k]/counts[k]} for k in sorted(counts)]
    conflicts=collections.defaultdict(set)
    for sig,r in zip(signatures,rows): conflicts[sig].add(r['Y'])
    result={'source':'UCI In-Vehicle Coupon Recommendation, DOI 10.24432/C5GS4P','scope':'Survey responses about hypothetical driving scenarios; not Meituan, transactions, or randomized no-coupon comparisons','n':len(rows),'predictor_count':len(rows[0])-1,'accepted':sum(int(r['Y']) for r in rows),'acceptance_rate':sum(int(r['Y']) for r in rows)/len(rows),'full_duplicate_rows':len(rows)-len({tuple(r.values()) for r in rows}),'predictor_profile_count':len(conflicts),'profiles_with_conflicting_labels':sum(len(v)>1 for v in conflicts.values()),'missing_by_column':{k:sum(r[k] in MISSING for r in rows) for k in rows[0]},'constant_predictors':[k for k in rows[0] if k!='Y' and len({r[k] for r in rows})==1],'direction_flags_complementary':all(int(r['direction_same'])+int(r['direction_opp'])==1 for r in rows),'groups':groups,'split_method':'SHA256 coupon-v1 + sorted all-predictor profile, first 8 hex digits mod 100; <70 train, <85 validation, else test. Same profile never spans partitions; no respondent IDs are provided.','split_rows':{k:len(v) for k,v in split.items()},'validation_candidates':candidates,'selected_smoothing':best,'train_coupon_probabilities':probs,'test_global_baseline':evaluate(split['test'],lambda r:base),'test_coupon_baseline':evaluate(split['test'],fn)}
    out=ROOT/'coupon/reports'; out.mkdir(parents=True,exist_ok=True)
    (out/'metrics.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    # Sensitivity check: exact duplicate removal and same held-out protocol.
    unique=list({tuple(r.items()):r for r in rows}.values())
    s={k:[] for k in split}
    for r in unique:s[partition(profile(r))].append(r)
    a=min([1,10,100],key=lambda a:evaluate(s['validation'],fit_coupon(s['train'],a)[0])['log_loss'])
    b=sum(int(r['Y']) for r in s['train'])/len(s['train'])
    sensitivity={'n':len(unique),'selected_smoothing':a,'test_global_baseline':evaluate(s['test'],lambda r:b),'test_coupon_baseline':evaluate(s['test'],fit_coupon(s['train'],a)[0]),'note':'Sensitivity analysis only; not a model selection criterion. Primary release preserves the source survey rows.'}
    (out/'dedup_sensitivity.json').write_text(json.dumps(sensitivity,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['groups','missing_by_column','validation_candidates','train_coupon_probabilities']},indent=2))
if __name__=='__main__': main()
