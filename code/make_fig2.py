import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np, json, os
from scipy.stats import wilcoxon
OUT='C:/Users/XYYL/Desktop/Direction01_SCI_Manuscript_20261222/Figures/'
plt.rcParams.update({'font.family':'Arial','font.size':7.2,'axes.labelsize':7.2,'xtick.labelsize':6.8,'ytick.labelsize':6.8,
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6,
 'xtick.major.size':2.2,'ytick.major.size':2.2,'pdf.fonttype':42,'ps.fonttype':42,'savefig.dpi':600,'legend.frameon':False})
plt.rcParams.update({'text.color':'#524563','axes.labelcolor':'#524563','axes.edgecolor':'#524563','xtick.color':'#524563','ytick.color':'#524563'})
B='C:/Users/XYYL/Desktop/_work/direction01/'
sids=[f'S{i:02d}' for i in range(1,15)]
r=json.load(open(B+'graz_main_results.json')); ls=json.load(open(B+'graz_loso_results.json')); cl=json.load(open(B+'graz_classwise.json'))
def arr(k): return np.array([r[s][k] for s in sids])
within=arr('within'); ea=arr('ea'); src=arr('src'); a12=arr('a12'); a21=arr('a21')
loso=np.mean(np.array([ls['1_same'],ls['2_same']]),axis=0)
rng=np.random.default_rng(42)
def bootci(x): return np.percentile([x[rng.integers(0,len(x),len(x))].mean() for _ in range(20000)],[2.5,97.5])
BLUE='#587197'; ORANGE='#C99C95'; GREY='#9B7882'; GREEN='#6EB58D'; LIGHTBLUE='#A0D4B5'

fig=plt.figure(figsize=(7.2,2.55))
gs=fig.add_gridspec(1,3,width_ratios=[1.0,1.13,.98],wspace=.45,left=.065,right=.99,top=.88,bottom=.16)
# -- a paired plot
ax=fig.add_subplot(gs[0,0])
for i in range(14):
 ax.plot([0,1],[within[i],ea[i]],color='#9B7882',alpha=.35,lw=.7,zorder=1)
ax.scatter(np.zeros(14),within,s=15,color=BLUE,zorder=3,edgecolor='white',linewidth=.3)
ax.scatter(np.ones(14),ea,s=15,color=ORANGE,zorder=3,edgecolor='white',linewidth=.3)
for xv,yv,c in [(0,within,BLUE),(1,ea,ORANGE)]:
 m=yv.mean(); lo,hi=bootci(yv); ax.plot([xv-.13,xv+.13],[m,m],color='#524563',lw=1.35,zorder=4)
 ax.errorbar(xv+.0,m,yerr=[[m-lo],[hi-m]],fmt='none',ecolor='#524563',elinewidth=.8,capsize=2,zorder=2)
ax.set_xlim(-.38,1.38); ax.set_ylim(.18,.82); ax.set_xticks([0,1]); ax.set_xticklabels(['Within\nenvironment','Cross\nenvironment'],fontsize=6.7)
ax.set_ylabel('Accuracy (%)'); ax.set_yticks([.25,.4,.6,.8]); ax.set_yticklabels(['25','40','60','80'])
ax.axhline(.25,ls=(0,(3,2)),lw=.5,color='#9B7882')
ax.text(-.35,.265,'chance',fontsize=5.7,color='#9B7882',va='bottom')
ax.text(.5,.775,'$P$ = 0.00061',ha='center',fontsize=6.6,va='top')
ax.text(.5,.742,'13/14 lower',ha='center',fontsize=6.1,va='top',color='#524563')
ax.set_title('Paired environment shift',loc='left',fontsize=7.5,pad=4)
ax.text(-.30,1.02,'a',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')

# -- b comparison dot bars
ax=fig.add_subplot(gs[0,1])
labels=['5-fold\nwithin env','LOSO\nsame env','Cross env\nEA','Cross env\nno EA']
data=[within,loso,ea,src]; cols=[BLUE,GREEN,ORANGE,GREY]
x=np.arange(4)
for i,(v,c) in enumerate(zip(data,cols)):
 ax.bar(i,v.mean(),width=.68,color=c,alpha=.30,edgecolor=c,lw=.7,zorder=1)
 ax.scatter(i+np.linspace(-.18,.18,14),v,s=8,color=c,zorder=3,alpha=.80,linewidth=0)
 ax.plot([i-.25,i+.25],[v.mean()]*2,color='#524563',lw=1.2,zorder=4)
 ax.text(i,max(v.max(),v.mean())+.035,'%.1f'%(100*v.mean()),ha='center',va='bottom',fontsize=6.2)
ax.set_xticks(x); ax.set_xticklabels(labels,fontsize=6.3)
ax.set_ylim(0,1.02); ax.set_ylabel('Accuracy (%)'); ax.set_yticks([.25,.4,.6,.8]); ax.set_yticklabels(['25','40','60','80'])
ax.axhline(.25,ls=(0,(3,2)),lw=.5,color='#9B7882')
ax.set_title('Comparators and baseline',loc='left',fontsize=7.5,pad=4)
ax.text(-.24,1.02,'b',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
# bracket annotation above
ax.annotate('',xy=(1,.94),xytext=(0,.94),arrowprops=dict(arrowstyle='<->',lw=.6,color='#9B7882'))
ax.text(.5,.955,'14.6 pp',ha='center',va='bottom',fontsize=5.9,color='#524563')
ax.annotate('',xy=(2,.86),xytext=(0,.86),arrowprops=dict(arrowstyle='<->',lw=.6,color='#9B7882'))
ax.text(1,.875,'24.2 pp lower',ha='center',va='bottom',fontsize=5.9,color='#524563')
# (brackets overlap a bit above labels; acceptable)
# -- c classwise recall
ax=fig.add_subplot(gs[0,2])
classes=['Left\nhand','Right\nhand','Feet','Rest']; w=np.array(cl['recall_within']); cr=np.array(cl['recall_cross'])
xx=np.arange(4); wd=.34
ax.bar(xx-wd/2,w*100,width=wd,color=BLUE,alpha=.32,edgecolor=BLUE,lw=.7,label='Within env')
ax.bar(xx+wd/2,cr*100,width=wd,color=ORANGE,alpha=.75,edgecolor=ORANGE,lw=.7,label='Cross env')
for i in range(4):
 ax.text(xx[i]-wd/2,w[i]*100+1.5,'%.0f'%(w[i]*100),ha='center',va='bottom',fontsize=5.6)
 ax.text(xx[i]+wd/2,cr[i]*100+1.5,'%.0f'%(cr[i]*100),ha='center',va='bottom',fontsize=5.6)
ax.axhline(25,ls=(0,(3,2)),lw=.5,color='#9B7882')
ax.set_xticks(xx); ax.set_xticklabels(classes,fontsize=6.6)
ax.set_ylim(0,78); ax.set_ylabel('Recall (%)'); ax.set_yticks([0,25,50,75])
ax.set_title('Class-resolved recall',loc='left',fontsize=7.5,pad=4)
ax.text(-.24,1.02,'c',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
ax.legend(loc='upper left',bbox_to_anchor=(.0,1.0),fontsize=5.9,handlelength=1.0,labelspacing=.2)
plt.savefig(OUT+'Figure2_environment_gap.pdf',bbox_inches='tight')
plt.savefig(OUT+'Figure2_environment_gap.png',bbox_inches='tight',dpi=600)
plt.close(fig); print('wrote fig2')
print('loso sd',loso.std(ddof=1),'loso CI',bootci(loso),'ea CI',bootci(ea),'within CI',bootci(within))
