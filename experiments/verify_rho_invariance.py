"""Exact finite evidence for hard-core rho-invariance; JSON artifact."""
import json, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
binp=ROOT/'work'/'rho_invariance_bin'
binp.parent.mkdir(exist_ok=True)
subprocess.run(['gcc','-O3','-o',str(binp),str(ROOT/'experiments'/'verify_rho_invariance.c')],check=True)
rows=[]
for L in (3,4,5):
 txt=subprocess.check_output([str(binp),str(L)],text=True)
 rr=[]
 for line in txt.splitlines():
  if line.startswith('rho '):
   p=line.split();rr.append({'rho':int(p[1]),'hits':p[3],'total':p[5],'ratio':float(p[7])})
 ratios={r['ratio'] for r in rr};counts={(r['hits'],r['total']) for r in rr}
 rows.append({'quotient_precision':L,'units_tested':len(rr),'all_hit_counts_identical':len(counts)==1,'all_ratios_identical':len(ratios)==1,'ratio':rr[0]['ratio'],'rows':rr})
out={'experiment':'hardcore rho invariance exact finite evidence','method':'exact weighted enumeration of the true finite hard-core (b,g) joint law at stripping depth s=2; no randomness','rows':rows,'negative_control':'image sets for distinct rho are not identical at small K, so the equality is distribution-level rather than instance-wise image equality','theorem_status':'sharp exact finite evidence; inverse-limit invariance not yet proved'}
out['all_pass']=all(r['all_hit_counts_identical'] for r in rows)
path=ROOT/'results'/'rho_invariance_verification.json'
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'all_pass':out['all_pass'],'ratios':[r['ratio'] for r in rows]}))
