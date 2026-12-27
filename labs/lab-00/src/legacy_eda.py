"""Historical delivery EDA, not an enabled pipeline. Requires an authorized private manifest and cloud inputs."""
import ast, collections, csv, hashlib, html, json, math, pathlib, statistics
ROOT = pathlib.Path(__file__).resolve().parents[1]
def quantile(xs, p):
    s=sorted(xs); k=(len(s)-1)*p; lo=math.floor(k); hi=math.ceil(k)
    return s[lo]+(s[hi]-s[lo])*(k-lo)
def describe(xs):
    return dict(n=len(xs),min=min(xs),p25=quantile(xs,.25),median=quantile(xs,.5),p75=quantile(xs,.75),p90=quantile(xs,.9),p95=quantile(xs,.95),p99=quantile(xs,.99),max=max(xs),mean=statistics.mean(xs))
def parse_list(value):
    result=ast.literal_eval(value)
    if not isinstance(result,list) or any(type(x) is not int for x in result):
        raise ValueError('Expected a list of integer identifiers')
    return result
def svg_bars(path, labels, values, title, unit):
    w=850; h=100+len(labels)*43; peak=max(values) or 1
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">{html.escape(title)}</title><rect width="100%" height="100%" fill="#101d2b"/><g font-family="Arial,sans-serif" font-size="16" fill="#e9f0f5">',f'<text x="24" y="32">{html.escape(title)}</text>']
    for i,(label,value) in enumerate(zip(labels,values)):
        y=63+i*43; width=value/peak*480
        s += [f'<text x="24" y="{y+18}">{html.escape(str(label))}</text>',f'<rect x="185" y="{y}" width="{width:.2f}" height="27" fill="#7de3c2"/>',f'<text x="{198+width:.2f}" y="{y+19}">{value:,.1f} {unit}</text>']
    s.append('</g></svg>'); path.write_text(''.join(s))
def main():
    manifest=json.loads((ROOT/'docs/source_manifest.json').read_text()); data={}; audit={}
    for entry in manifest['files']:
        p=ROOT/'data/raw'/entry['name']; digest=hashlib.sha256(p.read_bytes()).hexdigest()
        if digest != entry['sha256']: raise ValueError('Input hash mismatch: '+entry['name'])
        with p.open(newline='') as handle: rows=list(csv.DictReader(handle))
        data[entry['name']]=rows
        audit[entry['name']]={'rows':len(rows),'columns':list(rows[0]),'missing_by_column':{c:sum(r[c]=='' for r in rows) for c in rows[0]},'duplicate_full_rows':len(rows)-len({tuple(r.values()) for r in rows}),'sha256':digest}
    waves=data['courier_wave_info_meituan.csv']; riders=data['dispatch_rider_meituan.csv']; orders=data['dispatch_waybill_meituan.csv']
    sizes=[len(parse_list(r['order_ids'])) for r in waves]
    durations=[(int(r['wave_end_time'])-int(r['wave_start_time']))/60 for r in waves]
    loads=[len(parse_list(r['courier_waybills'])) for r in riders]
    daily=collections.Counter(r['dt'] for r in waves)
    bysize={}
    for size in sorted(set(sizes)):
        ds=[d for n,d in zip(sizes,durations) if n==size and d>0]
        if ds: bysize[str(size)]={'waves':len(ds),'median_duration_minutes':statistics.median(ds)}
    snapshots=[]
    rs=collections.defaultdict(list); os=collections.Counter()
    for row,load in zip(riders,loads): rs[(row['dt'],row['dispatch_time'])].append(load)
    for row in orders: os[(row['dt'],row['dispatch_time'])]+=1
    for key in sorted(set(rs)|set(os)):
        ls=rs[key]
        snapshots.append({'date':key[0],'dispatch_timestamp':int(key[1]),'candidate_rows':len(ls),'pending_order_rows':os[key],'zero_on_hand_share':ls.count(0)/len(ls) if ls else None,'mean_on_hand':statistics.mean(ls) if ls else None})
    key_dupes=lambda rows,fields:len(rows)-len({tuple(r[c] for c in fields) for r in rows})
    result={'scope':'Complete three selected CSV files; not the full waybill archive','source_commit':manifest['commit'],'dates':sorted(daily),'quality':audit,'duplicate_keys':{'wave_date_courier_wave':key_dupes(waves,['dt','courier_id','wave_id']),'rider_date_dispatch_courier':key_dupes(riders,['dt','dispatch_time','courier_id']),'order_date_dispatch_order':key_dupes(orders,['dt','dispatch_time','order_id'])},'wave_count':len(waves),'unique_courier_labels':len({r['courier_id'] for r in waves}),'orders_per_wave':describe(sizes),'wave_duration_minutes':describe(durations),'nonpositive_duration_waves':sum(d<=0 for d in durations),'empty_order_waves':sizes.count(0),'single_order_wave_share':sizes.count(1)/len(sizes),'on_hand_orders_per_candidate_row':describe(loads),'zero_on_hand_candidate_row_share':loads.count(0)/len(loads),'snapshot_count':len(snapshots),'waves_per_day':dict(sorted(daily.items())),'duration_by_wave_size':bysize,'snapshots':snapshots}
    out=ROOT/'reports'; out.mkdir(exist_ok=True)
    (out/'metrics.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    charts=out/'figures'; charts.mkdir(exist_ok=True)
    svg_bars(charts/'daily-waves.svg',list(sorted(daily)),[daily[d] for d in sorted(daily)],'Recorded delivery waves by date','waves')
    grouped=collections.Counter(str(n) if n<7 else '7+' for n in sizes)
    labels=[str(n) for n in range(1,7)]+['7+']
    svg_bars(charts/'wave-size.svg',labels,[grouped[l]/len(sizes)*100 for l in labels],'Orders in a completed wave','% of waves')
    keep=[k for k,v in bysize.items() if v['waves']>=100]
    svg_bars(charts/'duration-by-size.svg',keep,[bysize[k]['median_duration_minutes'] for k in keep],'Median wave duration by order count (groups n ≥ 100)','minutes')
    print(json.dumps({k:v for k,v in result.items() if k not in ['quality','snapshots','duration_by_wave_size']},indent=2))
if __name__=='__main__': main()
