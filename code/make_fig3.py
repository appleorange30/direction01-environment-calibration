import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np, json
OUT='C:/Users/XYYL/Desktop/Direction01_SCI_Manuscript_20261222/Figures/'
plt.rcParams.update({'font.family':'Arial','font.size':7.2,'axes.labelsize':7.2,'xtick.labelsize':6.8,'ytick.labelsize':6.8,
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6,
 'xtick.major.size':2.2,'ytick.major.size':2.2,'pdf.fonttype':42,'ps.fonttype':42,'savefig.dpi':600,'legend.frameon':False})
plt.rcParams.update({'text.color':'#524563','axes.labelcolor':'#524563','axes.edgecolor':'#524563','xtick.color':'#524563','ytick.color':'#524563'})
B='C:/Users/XYYL/Desktop/_work/direction01/'
sids=[f'S{i:02d}' for i in range(1,15)]; K=np.array([0,5,10,20,30,40])
c=json.load(open(B+'graz_calibration_results.json')); sm=json.load(open(B+'results_summary.json'))
M=np.array([[np.mean([c[s]['k%d_12'%k],c[s]['k%d_21'%k]]) for k in K] for s in sids])
mean=M.mean(0); ci=np.array(sm['graz']['calibration']['ci']); rec=np.array(sm['graz']['calibration']['recovery_pct'])
within=sm['graz']['within']['mean']
BLUE='#587197'; ORANGE='#6EB58D'; GREY='#9B7882'; GREEN='#6EB58D'

fig=plt.figure(figsize=(7.2,2.45))
gs=fig.add_gridspec(1,3,width_ratios=[1.22,1.0,.96],wspace=.42,left=.065,right=.985,top=.87,bottom=.18)
# a
ax=fig.add_subplot(gs[0,0])
for m in M: ax.plot(K,m,color='#524563',lw=.55,alpha=.22,zorder=1)
ax.fill_between(K,ci[:,0],ci[:,1],color=ORANGE,alpha=.16,lw=0,zorder=2)
ax.plot(K,mean,color=ORANGE,lw=1.5,marker='o',ms=3.6,mec='white',mew=.5,zorder=4)
ax.axhline(within,ls=(0,(4,2)),color=BLUE,lw=.9,zorder=1)
ax.axhline(.25,ls=(0,(3,2)),color='#9B7882',lw=.5)
ax.set_xlim(-1.5,42); ax.set_ylim(.20,.70); ax.set_xticks(K); ax.set_ylabel('Accuracy (%)'); ax.set_yticks([.25,.4,.5,.6]); ax.set_yticklabels(['25','40','50','60'])
ax.set_xlabel('Labelled target trials per class ($k$)')
ax.set_title('Accuracy versus calibration budget',loc='left',fontsize=7.5,pad=4)
ax.text(-.15,1.02,'a',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
# b
ax=fig.add_subplot(gs[0,1])
xb=np.arange(5); ax.bar(xb,rec[1:],width=.68,color=ORANGE,alpha=.62,edgecolor=ORANGE,lw=.6)
for k,rr in zip(xb,rec[1:]): ax.text(k,rr+2.2,'%.1f'%rr,ha='center',va='bottom',fontsize=5.8)
ax.axhline(100,ls=(0,(3,2)),color='#9B7882',lw=.5)
ax.set_xticks(xb); ax.set_xticklabels([str(x) for x in K[1:]]); ax.set_xlim(-.5,4.5); ax.set_ylim(0,112); ax.set_ylabel('Gap recovered (%)'); ax.set_xlabel('Labelled target trials per class ($k$)')
ax.set_title('Normalized recovery',loc='left',fontsize=7.5,pad=4)
ax.text(-.18,1.02,'b',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
# c paired 0 vs 40
ax=fig.add_subplot(gs[0,2])
for i in range(14): ax.plot([0,1],[M[i,0],M[i,5]],color='#524563',alpha=.25,lw=.65,zorder=1)
ax.scatter(np.zeros(14),M[:,0],s=16,color='#9B7882',zorder=3,edgecolor='white',lw=.3)
ax.scatter(np.ones(14),M[:,5],s=16,color=ORANGE,zorder=3,edgecolor='white',lw=.3)
for xv,yv in [(0,M[:,0]),(1,M[:,5])]: ax.plot([xv-.12,xv+.12],[yv.mean()]*2,color='#524563',lw=1.3,zorder=4)
ax.axhline(within,ls=(0,(4,2)),color=BLUE,lw=.9,zorder=0)
ax.set_xlim(-.42,1.42); ax.set_ylim(.18,.95); ax.set_xticks([0,1]); ax.set_xticklabels(['$k$ = 0','$k$ = 40'],fontsize=6.7)
ax.set_ylabel('Accuracy (%)'); ax.set_yticks([.25,.4,.6,.8]); ax.set_yticklabels(['25','40','60','80'])
ax.set_title('Paired budget endpoints',loc='left',fontsize=7.5,pad=4)
ax.text(-.22,1.02,'c',transform=ax.transAxes,fontsize=10,fontweight='bold',va='top')
ax.text(.5,.93,'$P$ = 0.00037',ha='center',va='top',fontsize=6.4)
ax.text(.5,.885,'13/14 improved',ha='center',va='top',fontsize=5.9,color='#524563')
plt.savefig(OUT+'Figure3_calibration_boundary.pdf',bbox_inches='tight')
plt.savefig(OUT+'Figure3_calibration_boundary.png',bbox_inches='tight',dpi=600)
plt.close(fig); print('wrote fig3')
