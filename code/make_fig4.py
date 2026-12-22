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
B='C:/Users/XYYL/Desktop/_work/direction01/'; sids=[f'S{i:02d}' for i in range(1,10)]; K=np.array([0,5,10,20,30,40])
b=json.load(open(B+'bcic_main_results.json')); bc=json.load(open(B+'bcic_calibration_results.json'))
rng=np.random.default_rng(77)
def arr(k): return np.array([b[s][k] for s in sids])
def ci(x): return np.percentile([x[rng.integers(0,len(x),len(x))].mean() for _ in range(20000)],[2.5,97.5])
within=arr('within'); ea=arr('ea'); src=arr('src'); gap=within-ea
M=np.array([[np.mean([bc[s]['k%d_01'%k],bc[s]['k%d_10'%k]]) for k in K] for s in sids]); mean=M.mean(0); cci=np.array([ci(M[:,i]) for i in range(6)])
BLUE='#587197'; ORANGE='#C99C95'; GREY='#9B7882'; PURPLE='#84ADCB'
fig=plt.figure(figsize=(7.2,2.45)); gs=fig.add_gridspec(1,3,width_ratios=[1.05,1.12,1.0],wspace=.45,left=.065,right=.99,top=.87,bottom=.18)
ax=fig.add_subplot(gs[0,0])
for i in range(9): ax.plot([0,1],[within[i],ea[i]],color='#9B7882',alpha=.35,lw=.7)
ax.scatter(np.zeros(9),within,s=18,color=BLUE,zorder=3,edgecolor='white',lw=.3); ax.scatter(np.ones(9),ea,s=18,color=ORANGE,zorder=3,edgecolor='white',lw=.3)
for xv,yv in [(0,within),(1,ea)]:
 ax.plot([xv-.13,xv+.13],[yv.mean()]*2,color='#524563',lw=1.3); lo,hi=ci(yv); ax.errorbar(xv,yv.mean(),yerr=[[yv.mean()-lo],[hi-yv.mean()]],fmt='none',ecolor='#524563',lw=.8,capsize=2)
ax.set_xlim(-.38,1.38); ax.set_ylim(.21,.95); ax.set_xticks([0,1]); ax.set_xticklabels(['Within\nsession','Cross\nsession'],fontsize=6.7)
ax.set_ylabel('Accuracy (%)'); ax.set_yticks([.25,.4,.6,.8]); ax.set_yticklabels(['25','40','60','80'])
ax.axhline(.25,ls=(0,(3,2)),lw=.5,color='#9B7882'); ax.text(-.34,.265,'chance',fontsize=5.7,color='#9B7882')
ax.set_title('BCIC IV 2a (4-class): session shift',loc='left',fontsize=7.5,pad=4); ax.text(-.25,1.02,'a',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
ax.text(.5,.92,'$P$ = 0.055',ha='center',va='top',fontsize=6.5); ax.text(.5,.885,'7/9 lower',ha='center',va='top',fontsize=5.9,color='#524563')
# b calibration
ax=fig.add_subplot(gs[0,1])
for i in range(9): ax.plot(K,M[i],color='#524563',alpha=.22,lw=.5)
ax.fill_between(K,cci[:,0],cci[:,1],color=PURPLE,alpha=.17,lw=0)
ax.plot(K,mean,color=PURPLE,lw=1.5,marker='o',ms=3.4,mec='white',mew=.4,zorder=4)
ax.axhline(within.mean(),ls=(0,(4,2)),color=BLUE,lw=.9)
ax.axhline(.25,ls=(0,(3,2)),lw=.5,color='#9B7882')
ax.set_xlim(-1.5,42); ax.set_ylim(.48,.82); ax.set_xticks(K); ax.set_xlabel('Labelled target trials per class ($k$)'); ax.set_ylabel('Accuracy (%)'); ax.set_yticks([.5,.6,.7,.8]); ax.set_yticklabels(['50','60','70','80'])
ax.set_title('Calibration of session shift',loc='left',fontsize=7.5,pad=4); ax.text(-.15,1.02,'b',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
# c compare gaps
ax=fig.add_subplot(gs[0,2])
gr=json.load(open(B+'results_summary.json'))['graz']['gap']; mean_g=gr['mean']; cg=gr['ci']; mean_b=float(gap.mean()); cb=ci(gap)
x=np.arange(2); vals=[mean_g,mean_b]; errs=[[mean_g-cg[0],mean_b-cb[0]],[cg[1]-mean_g,cb[1]-mean_b]]
ax.bar(x,vals,color=[ORANGE,PURPLE],alpha=.65,edgecolor='none',width=.64)
ax.errorbar(x,vals,yerr=errs,fmt='none',ecolor='#524563',elinewidth=.9,capsize=3.2)
for i,v in enumerate(vals): ax.text(i,v+errs[1][i]+.009,'%.1f pp'%(100*v),ha='center',va='bottom',fontsize=6.2)
ax.set_xticks(x); ax.set_xticklabels(['Graz\nenvironment','BCIC IV 2a\nsession'],fontsize=6.6); ax.set_ylim(0,.34); ax.set_ylabel('Within−cross accuracy (pp)')
ax.set_title('Shift magnitude (4 classes)',loc='left',fontsize=7.5,pad=4); ax.text(-.19,1.02,'c',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
ax.text(1,.285,'%.1f× smaller'%(mean_g/mean_b),ha='center',va='top',fontsize=5.9,color='#524563')
plt.savefig(OUT+'Figure4_session_shift_comparison.pdf',bbox_inches='tight'); plt.savefig(OUT+'Figure4_session_shift_comparison.png',bbox_inches='tight',dpi=600); plt.close(fig); print('wrote fig4')
