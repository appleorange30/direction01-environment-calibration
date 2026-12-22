import json,csv,os,numpy as np
B='C:/Users/XYYL/Desktop/_work/direction01/'; OUT='C:/Users/XYYL/Desktop/Direction01_SCI_Manuscript_20261222/Tables/'; os.makedirs(OUT,exist_ok=True)
r=json.load(open(B+'graz_main_results.json')); c=json.load(open(B+'graz_calibration_results.json')); l=json.load(open(B+'graz_loso_results.json')); cs=json.load(open(B+'graz_classset_results.json')); cl=json.load(open(B+'graz_classwise.json')); sm=json.load(open(B+'results_summary.json')); b=json.load(open(B+'bcic_main_results.json')); bc=json.load(open(B+'bcic_calibration_results.json')); ss=json.load(open(B+'ssmvep_main_results.json'))
sids=[f'S{i:02d}' for i in range(1,15)];
with open(OUT+'S2_graz_per_subject.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['subject','within_scene1','within_scene2','within_mean','cross_scene1_to_scene2','cross_scene2_to_scene1','cross_ea_mean','noEA_scene1_to_scene2','noEA_scene2_to_scene1','noEA_mean','environment_gap','loso_same_environment']);
 for i,s in enumerate(sids): w.writerow([s,r[s]['w1'],r[s]['w2'],r[s]['within'],r[s]['a12'],r[s]['a21'],r[s]['ea'],r[s]['s12'],r[s]['s21'],r[s]['src'],r[s]['within']-r[s]['ea'],np.mean([l['1_same'][i],l['2_same'][i]])])
with open(OUT+'S3_graz_calibration_per_subject.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['subject','direction','k_per_class','accuracy_mean','accuracy_sd_over_splits']);
 for s in sids:
  for d in ['12','21']:
   for k in [0,5,10,20,30,40]: w.writerow([s,d,k,c[s]['k%d_%s'%(k,d)],c[s].get('k%d_sd_%s'%(k,d),'')])
with open(OUT+'S4_graz_calibration_summary.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['k_per_class','total_labels','accuracy_mean','accuracy_sd','ci_low','ci_high','recovery_pct','p_vs_k0','q_BH']); cal=sm['graz']['calibration']; 
 for i,k in enumerate(cal['k']): w.writerow([k,k*4,cal['mean'][i],cal['sd'][i],cal['ci'][i][0],cal['ci'][i][1],cal['recovery_pct'][i],'' if i==0 else cal['p_vs_k0'][i-1],'' if i==0 else cal['q_bh'][i-1]])
# confusion table long
cm=np.array(cl['conf_cross']); cmw=np.array(cl['conf_within']); names=['left_hand','right_hand','feet','rest'];
with open(OUT+'S5_graz_confusion_cross.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['true\\pred']+names); [w.writerow([names[i]]+cm[i].tolist()) for i in range(4)]
with open(OUT+'S5_graz_confusion_within.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['true\\pred']+names); [w.writerow([names[i]]+cmw[i].tolist()) for i in range(4)]
with open(OUT+'S6_graz_classset_per_subject.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['class_set','subject','within_mean','cross_ea_mean','gap']);
 for nm,R in cs.items():
  for s in sids: w.writerow([nm,s,R[s]['within'],R[s]['ea'],R[s]['within']-R[s]['ea']])
with open(OUT+'S7_ssmvep_per_subject.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['subject','within_scene1','within_scene2','within_mean','cross_scene1_to_scene2','cross_scene2_to_scene1','cross_ea_mean','gap']);
 for s in sorted(ss): v=ss[s]; w.writerow([s,v['w1'],v['w2'],v['within'],v['a12'],v['a21'],v['ea'],v['within']-v['ea']])
with open(OUT+'S8_bcic_per_subject.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['subject','within_session0','within_session1','within_mean','cross_session0_to_1','cross_session1_to_0','cross_ea_mean','noEA_session0_to_1','noEA_session1_to_0','noEA_mean']);
 for s in b: v=b[s]; w.writerow([s,v['w0'],v['w1'],v['within'],v['a01'],v['a10'],v['ea'],v['s01'],v['s10'],v['src']])
with open(OUT+'S9_bcic_calibration_per_subject.csv','w',newline='') as f:
 w=csv.writer(f); w.writerow(['subject','direction','k_per_class','accuracy_mean']);
 for s in bc:
  for d in ['01','10']:
   for k in [0,5,10,20,30,40]: w.writerow([s,d,k,bc[s]['k%d_%s'%(k,d)]])
print('wrote CSVs',len(os.listdir(OUT)))
