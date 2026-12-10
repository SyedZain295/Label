#!/usr/bin/env python3
"""Usage: python3 qa/final/analyze_final.py  -> writes set4_regraded_results.csv, set4_relevance_evidence.csv, final_metrics.json"""
import json,csv,sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
import regrade_data as R
rep=json.load(open(D+'/replay_set4.json'));cat=json.load(open(D+'/catalogue_v11.json'))
orig={i['id']:{k:v['grade'] for k,v in i['grades'].items()} for i in json.load(open(D+'/../grades_v12_public.json'))['items']}
lang={c['title']:c['lang'] for c in cat}
def gr(q,t,lenient=False,u=0):
    if t in (None,'(none)'): return 'NG'
    g=R.grade(t,q)[0]
    if lenient and (q,t) in R.LENIENT: g=R.LENIENT[(q,t)]
    if g=='U': return 'U' if u=='U' else u
    return g
rows=[];cover={}
for r in rep['rows']:
    q=r['id'];ql=r['ui_language'];gs=r['guides'];first=gs[0]['title'] if gs else None
    same=[c for c in cat if c['lang']==ql]
    lf=same[0]['title']
    t=r['detected_topic'];tb=r['baseline_topic_first']
    # fallback-policy sensitivity: topic baseline falls back to first other-language guide with coverage
    s2=[c for c in same if c['coverage'].get(t,0)==2]
    o2=[c for c in cat if c['lang']!=ql and c['coverage'].get(t,0)==2]
    tbf=(o2[0]['title'] if (not s2 and o2) else tb)
    cand=[c['title'] for c in cat]
    ver=[c for c in cand if gr(q,c,u=0)==2]; unv=[c for c in cand if R.grade(c,q)[0]=='U']
    r.update(first=first,lf=lf,tb=tb,tbf=tbf,verified_direct=ver,unverified=unv)
    rows.append(r)
def stats(u):
    out={}
    sysn={'v11':'first','language_only':'lf','topic_matching':'tb','topic_matching_with_fallback':'tbf'}
    for len_ in (False,True):
        res={}
        for n,k in sysn.items():
            gs=[gr(r['id'],r[k],len_,u) for r in rows]
            direct=sum(g==2 for g in gs)
            direct_lang=sum(g==2 and lang[r[k]]==r['ui_language'] for g,r in zip(gs,rows) if r[k])
            res[n]=dict(direct=direct,direct_in_requested_language=direct_lang,no_guide=sum(g=='NG' for g in gs))
        ans=[r for r in rows if any(gr(r['id'],c,len_,0)==2 for c in lang)]
        ans_same=[r for r in rows if any(gr(r['id'],c,len_,0)==2 and lang[c]==r['ui_language'] for c in lang)]
        ans_unv_possible=[r for r in rows if r['unverified'] and r not in ans]
        res['coverage_any_language']=len(ans);res['coverage_same_language']=len(ans_same)
        res['coverage_unresolved_unverified_candidates']=len(ans_unv_possible)
        res['answerable_subset_ids']=[r['id'] for r in ans]
        for n,k in sysn.items(): res[n]['direct_on_answerable']=sum(gr(r['id'],r[k],len_,u)==2 for r in ans)
        pw={}
        for b in ('language_only','topic_matching','topic_matching_with_fallback'):
            W=T=L=0;nov=0;ng=0;unvp=0
            for r in rows:
                a=gr(r['id'],r['first'],len_,'U' if u==0 else u);c=gr(r['id'],r[sysn[b]],len_,'U' if u==0 else u)
                if a=='NG' or c=='NG': ng+=1;continue
                if a=='U' or c=='U': unvp+=1;continue
                nov+=1;W+=a>c;T+=a==c;L+=a<c
            pw[b]=dict(W=W,T=T,L=L,verified_pairs=nov,no_guide_pairs=ng,unverified_pairs=unvp)
        res['paired_v11_vs']=pw
        out['lenient' if len_ else 'strict']=res
    return out
M={'u_as_0':stats(0),'u_as_original_grade':None}
# alt: treat unverified diabetesDE as its ORIGINAL (unverified) grade
_orig=R.grade
def g_orig(g,q):
    x=_orig(g,q)
    return (orig[q].get(g,0),'original grade, unverified') if x[0]=='U' else x
R.grade=g_orig;M['u_as_original_grade']=stats(0);R.grade=_orig
# v11 shown-guide categories (strict, U=0)
cats={'direct_first':0,'related_reading_only':0,'no_guide':0,'labelled_partial_by_app':0}
for r in rows:
    if not r['guides']: cats['no_guide']+=1
    elif gr(r['id'],r['first'],False,0)==2: cats['direct_first']+=1
    else: cats['related_reading_only']+=1
    if any('only in part' in g['text'] or 'nur teilweise' in g['text'] for g in r['guides']): cats['labelled_partial_by_app']+=1
M['v11_display_categories']=cats
ng=[r for r in rows if not r['guides']]
M['v11_no_guide_cases']={'ids':[r['id'] for r in ng],'detected_topic_unknown':all(r['detected_topic']=='unknown' for r in ng),
 'catalogue_has_verified_direct_guide':[r['id'] for r in ng if r['verified_direct']],
 'language_only_baseline_direct_on_these':[r['id'] for r in ng if gr(r['id'],r['lf'],False,0)==2],
 'missing_guide_not_ranking_problem':[r['id'] for r in ng if not r['verified_direct']],
 'routing_miss_with_answer_available':[r['id'] for r in ng if r['verified_direct']]}
M['v11_shown_guide_but_no_direct']=[r['id'] for r in rows if r['guides'] and gr(r['id'],r['first'],False,0)!=2 and not any(gr(r['id'],g['title'],False,0)==2 for g in r['guides'])]
M['v11_direct_guide_exists_but_not_first']=[r['id'] for r in rows if r['guides'] and gr(r['id'],r['first'],False,0)!=2 and any(gr(r['id'],g['title'],False,0)==2 for g in r['guides'])]
M['routing_match']=f"{sum(r['detected_topic']==r['expected_topic'] for r in rows)}/24"
M['first_guide_language_mismatch']=[r['id'] for r in rows if r['first'] and lang[r['first']]!=r['ui_language']]
M['cross_language_direct_answers']=[r['id'] for r in rows if r['first'] and lang[r['first']]!=r['ui_language'] and gr(r['id'],r['first'],False,0)==2]
M['js_errors']=sum(len(r['js_errors']) for r in rows)
M['build']={k:rep[k] for k in('app','app_sha256','holdout_sha256','original_grades_sha256','browser','run_at')}
json.dump(M,open(D+'/final_metrics.json','w'),indent=1,ensure_ascii=False)
# per-question CSV
reason={'K02':'DUK states voluntary','K05':'NHS has no exemptions; criterion unsupported (see ambiguity)','K10':'NHS lists items per serving','K12':'DUK/NHS both explain portion caveat','K04':'DUK thresholds only partial','K09':'DUK gives RI per portion','L04':'LK page has no natursüß content'}
def oldg(q,t): return '' if t is None else orig[q].get(t,'')
with open(D+'/set4_regraded_results.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['id','language','question','criterion','expected_topic','detected_topic','routing_match','v11_guides_in_order','v11_first','v11_first_lang','language_match','cross_language_fallback_shown','no_guide_response','v11_orig_grade','v11_new_grade','lang_only_first','lang_only_orig','lang_only_new','topic_first','topic_orig','topic_new','verified_direct_guides','unverified_candidates','outcome_v11_vs_lang','outcome_v11_vs_topic','changed','change_reason','ambiguity_flag','source_url'])
    for r in rows:
        q=r['id']
        def oc(a,b):
            if 'NG' in (a,b): return 'no-guide'
            if 'U' in (a,b): return 'unverified'
            return 'win' if a>b else 'tie' if a==b else 'loss'
        a,b,c=gr(q,r['first'],False,'U'),gr(q,r['lf'],False,'U'),gr(q,r['tb'],False,'U')
        oa,ob,oc_=oldg(q,r['first']),oldg(q,r['lf']),oldg(q,r['tb'])
        ch=any(str(x)!=str(y) for x,y in((oa,a),(ob,b),(oc_,c)) if x!='' and y!='NG')
        w.writerow([q,r['ui_language'],r['question'],r['criterion'],r['expected_topic'],r['detected_topic'],r['detected_topic']==r['expected_topic'],' | '.join(g['title']+' <'+g['href']+'>' for g in r['guides']) or '(none)',r['first'] or '(none)',lang.get(r['first'],''),(lang[r['first']]==r['ui_language']) if r['first'] else '',any(lang[g['title']]!=r['ui_language'] for g in r['guides']),not r['guides'],oa,a,r['lf'],ob,b,r['tb'] or '(none)',oc_,c,'; '.join(r['verified_direct']) or '(none)','; '.join(r['unverified']) or '',oc(a,b),oc(a,c),ch,reason.get(q,'') if ch else '',R.AMBIG.get(q,''),r['source_url']])
with open(D+'/set4_relevance_evidence.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['id','guide','guide_language','grade_revised','grade_original','unverified','evidence','url','used_as_first_by'])
    for r in rows:
        q=r['id']
        for g in lang:
            gg,ev=R.grade(g,q)
            used=[n for n,k in (('v11','first'),('language_only','lf'),('topic_matching','tb')) if r[k]==g]
            if gg==0 and not used and ev.startswith('off-topic'): continue
            w.writerow([q,g,lang[g],gg,orig[q].get(g,''),gg=='U',ev,R.URL.get(g,''),'+'.join(used)])
print(json.dumps({k:M[k] for k in ('v11_display_categories','routing_match','cross_language_direct_answers')}))
for k in ('u_as_0','u_as_original_grade'):
    for m in ('strict','lenient'):
        s=M[k][m];print(k,m,{n:(s[n]['direct'],s[n]['direct_in_requested_language'],s[n]['direct_on_answerable']) for n in ('v11','language_only','topic_matching','topic_matching_with_fallback')},'cov',s['coverage_any_language'],s['coverage_same_language'],s['coverage_unresolved_unverified_candidates'],{b:(v['W'],v['T'],v['L'],v['verified_pairs'],v['no_guide_pairs'],v['unverified_pairs']) for b,v in s['paired_v11_vs'].items()})
