import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np, json
from scipy.stats import wilcoxon
from matplotlib.colors import LinearSegmentedColormap
OUT='C:/Users/XYYL/Desktop/Direction01_SCI_Manuscript_20261222/Figures/'
plt.rcParams.update({'font.family':'Arial','font.size':7.2,'axes.labelsize':7.2,'xtick.labelsize':6.8,'ytick.labelsize':6.8,
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6,
 'xtick.major.size':2.2,'ytick.major.size':2.2,'pdf.fonttype':42,'ps.fonttype':42,'savefig.dpi':600,'legend.frameon':False})
plt.rcParams.update({'text.color':'#524563','axes.labelcolor':'#524563','axes.edgecolor':'#524563','xtick.color':'#524563','ytick.color':'#524563'})
cmap=LinearSegmentedColormap.from_list('supplied_palette_blues',['#FFFFFF','#CBDDDE','#84ADCB','#587197','#524563'])
B='C:/Users/XYYL/Desktop/_work/direction01/'; cl=json.load(open(B+'graz_classwise.json')); r=json.load(open(B+'graz_main_results.json')); sids=[f'S{i:02d}' for i in range(1,15)]
# --- S1 confusion matrices ---
cm=np.array(cl['conf_cross'],float); cw=np.array(cl['conf_within'],float)
cwp=cw/cw.sum(1,keepdims=True); cmp=cm/cm.sum(1,keepdims=True)
fig,axs=plt.subplots(1,2,figsize=(7.2,2.85),constrained_layout=True)
names=['Left hand','Right hand','Feet','Rest']
for ax,M,title,letter in zip(axs,[cwp,cmp],['Within environment (5-fold CV)','Cross environment (EA)'],['a','b']):
 im=ax.imshow(M,cmap=cmap,vmin=0,vmax=.65)
 ax.set_xticks(range(4)); ax.set_yticks(range(4)); ax.set_xticklabels(names,fontsize=6.6); ax.set_yticklabels(names,fontsize=6.6)
 ax.set_xlabel('Predicted class'); ax.set_ylabel('True class'); ax.set_title(title,loc='left',fontsize=7.5,pad=4)
 for i in range(4):
  for j in range(4):
   ax.text(j,i,'%.0f'%(M[i,j]*100),ha='center',va='center',fontsize=6.7,color='white' if M[i,j]>.35 else '#524563')
 ax.text(-.28,1.06,letter,transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
fig.colorbar(im,ax=axs,shrink=.75,label='Row-normalized trial proportion (%)')
fig.savefig(OUT+'Supplementary_Figure_S1_confusion.pdf',bbox_inches='tight'); fig.savefig(OUT+'Supplementary_Figure_S1_confusion.png',bbox_inches='tight',dpi=600); plt.close(fig)
# --- S2 direction-specific ---
a12=np.array([r[s]['a12'] for s in sids])*100; a21=np.array([r[s]['a21'] for s in sids])*100
rng=np.random.default_rng(12)
def ci(x): return np.percentile([np.mean(x[rng.integers(0,len(x),len(x))]) for _ in range(20000)],[2.5,97.5])
fig,ax=plt.subplots(figsize=(3.6,2.8),constrained_layout=True)
for i in range(14): ax.plot([0,1],[a12[i],a21[i]],color='#524563',alpha=.28,lw=.65)
ax.scatter(np.zeros(14),a12,s=16,color='#587197',zorder=3,edgecolor='white',lw=.3); ax.scatter(np.ones(14),a21,s=16,color='#C99C95',zorder=3,edgecolor='white',lw=.3)
for xv,yv in [(0,a12),(1,a21)]:
 ax.plot([xv-.13,xv+.13],[yv.mean()]*2,color='#524563',lw=1.3); lo,hi=ci(yv); ax.errorbar(xv,yv.mean(),yerr=[[yv.mean()-lo],[hi-yv.mean()]],fmt='none',ecolor='#524563',lw=.8,capsize=2)
ax.set_xlim(-.42,1.42); ax.set_ylim(18,50); ax.set_xticks([0,1]); ax.set_xticklabels(['Scene 1 → 2','Scene 2 → 1'],fontsize=6.7); ax.set_ylabel('Accuracy (%)')
ax.set_title('Direction-specific accuracy (Graz, n = 14)',loc='left',fontsize=7.4,pad=4)
ax.text(.5,.955,'$P$ = 0.055',ha='center',va='top',transform=ax.transAxes,fontsize=6.3); ax.text(.5,.90,'9/14 higher for 1 → 2',ha='center',va='top',transform=ax.transAxes,fontsize=5.9,color='#524563')
ax.text(-.2,1.05,'a',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
fig.savefig(OUT+'Supplementary_Figure_S2_direction.pdf',bbox_inches='tight'); fig.savefig(OUT+'Supplementary_Figure_S2_direction.png',bbox_inches='tight',dpi=600); plt.close(fig)
print('wrote supplementary figures')
