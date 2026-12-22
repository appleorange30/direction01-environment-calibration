import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np, json
from scipy.stats import wilcoxon
OUT='C:/Users/XYYL/Desktop/Direction01_SCI_Manuscript_20261222/Figures/'
plt.rcParams.update({'font.family':'Arial','font.size':7.2,'axes.labelsize':7.2,'xtick.labelsize':6.8,'ytick.labelsize':6.8,
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6,
 'xtick.major.size':2.2,'ytick.major.size':2.2,'pdf.fonttype':42,'ps.fonttype':42,'savefig.dpi':600,'legend.frameon':False})
plt.rcParams.update({'text.color':'#524563','axes.labelcolor':'#524563','axes.edgecolor':'#524563','xtick.color':'#524563','ytick.color':'#524563'})
B='C:/Users/XYYL/Desktop/_work/direction01/'; ORANGE='#C99C95'; BLUE='#587197'
cs=json.load(open(B+'graz_classset_results.json')); sm=json.load(open(B+'results_summary.json')); ss=json.load(open(B+'ssmvep_main_results.json'))
sids=[f'S{i:02d}' for i in range(1,15)]; rng=np.random.default_rng(101)
def ci(x): return np.percentile([np.mean(np.asarray(x)[rng.integers(0,len(x),len(x))]) for _ in range(20000)],[2.5,97.5])
# classset arrays
sets=[('2-class\n'+u'left/right'+'\n(70.5 → 63.6)',cs['left_right'],50),('3-class\n'+u'left/right/feet'+'\n(62.7 → 47.8)',cs['left_right_feet'],33.3),('4-class\n'+u'+ rest'+'\n(56.0 → 31.7)',None,25)]
gaps=[]; cis=[]; labs=[]; chs=[]
for lab,R,ch in sets:
 if R is None: gap=np.array([sm['graz']['within']['mean']-sm['graz']['ea']['mean']]); ciq=np.array(sm['graz']['gap']['ci'])
 else: gap=np.array([R[s]['within']-R[s]['ea'] for s in sids]); lo,hi=ci(gap); ciq=(lo,hi)
 gaps.append(float(gap.mean())); cis.append(ciq); labs.append(lab); chs.append(ch)
gaps=np.array(gaps); cis=np.array(cis)
fig=plt.figure(figsize=(7.2,2.35)); gs=fig.add_gridspec(1,2,width_ratios=[1.2,1.0],wspace=.36,left=.07,right=.985,top=.84,bottom=.22)
ax=fig.add_subplot(gs[0,0]); x=np.arange(3)
ax.bar(x,gaps*100,width=.64,color=ORANGE,alpha=.7,edgecolor=ORANGE,lw=.6)
ax.errorbar(x,gaps*100,yerr=[gaps*100-cis[:,0]*100,cis[:,1]*100-gaps*100],fmt='none',ecolor='#524563',elinewidth=.9,capsize=3.2)
for i,g in enumerate(gaps): ax.text(i,g*100+(cis[i,1]-g)*100+1.4,'%.1f pp'%(g*100),ha='center',va='bottom',fontsize=6.5,fontweight='bold')
ax.set_xticks(x); ax.set_xticklabels(labs,fontsize=6.2); ax.set_ylim(0,36); ax.set_ylabel('Environment gap (pp)')
ax.set_title('Class set shapes the penalty (Graz, n = 14)',loc='left',fontsize=7.5,pad=4); ax.text(-.15,1.035,'a',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
# b
ax=fig.add_subplot(gs[0,1]); ks=list(ss.keys()); w=np.array([ss[s]['within'] for s in ks])*100; e=np.array([ss[s]['ea'] for s in ks])*100;
for i in range(len(ks)): ax.plot([0,1],[w[i],e[i]],color='#524563',alpha=.25,lw=.65,zorder=1)
ax.scatter(np.zeros(len(ks)),w,s=15,color=BLUE,zorder=3,edgecolor='white',lw=.3); ax.scatter(np.ones(len(ks)),e,s=15,color=ORANGE,zorder=3,edgecolor='white',lw=.3)
for xv,yv in [(0,w),(1,e)]:
 ax.plot([xv-.13,xv+.13],[yv.mean()]*2,color='#524563',lw=1.3); lo,hi=ci(yv); ax.errorbar(xv,yv.mean(),yerr=[[yv.mean()-lo],[hi-yv.mean()]],fmt='none',ecolor='#524563',lw=.8,capsize=2)
ax.axhline(50,ls=(0,(3,2)),lw=.5,color='#9B7882'); ax.text(-.36,50.7,'chance',fontsize=5.6,color='#9B7882',va='bottom')
ax.set_xlim(-.42,1.42); ax.set_ylim(35,100); ax.set_xticks([0,1]); ax.set_xticklabels(['Within','Across'],fontsize=6.7); ax.set_ylabel('Accuracy (%)')
ax.set_title('SSMVEP-MI, left/right MI only',loc='left',fontsize=7.5,pad=4); ax.text(-.19,1.035,'b',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
p=wilcoxon(w,e).pvalue; ax.text(.5,.95,'$P$ = %.4g'%p,ha='center',va='top',fontsize=6.3,transform=ax.transAxes); ax.text(.5,.905,'gap %.1f pp'%((w-e).mean()),ha='center',va='top',fontsize=5.9,color='#524563',transform=ax.transAxes)
ax.text(.02,.955,'n = %d'%len(ks),ha='left',va='top',transform=ax.transAxes,fontsize=5.8,color='#524563')
plt.savefig(OUT+'Figure5_classset_and_replication.pdf',bbox_inches='tight'); plt.savefig(OUT+'Figure5_classset_and_replication.png',bbox_inches='tight',dpi=600); plt.close(fig); print('wrote fig5',len(ks),p)
