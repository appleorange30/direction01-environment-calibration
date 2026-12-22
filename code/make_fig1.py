import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Polygon, Circle, Wedge
from matplotlib.colors import to_rgba
import numpy as np, json
from pathlib import Path

OUT=Path(r'C:/Users/XYYL/Desktop/Direction01_SCI_Manuscript_20261222/Figures/')
P={'ink':'#524563','pale':'#CBDDDE','green':'#6EB58D','rose':'#C99C95','blue':'#587197','sky':'#84ADCB','mauve':'#9B7882','mint':'#A0D4B5'}
plt.rcParams.update({'font.family':'Arial','font.size':7.2,'axes.labelsize':7.2,'xtick.labelsize':6.8,'ytick.labelsize':6.8,
 'text.color':P['ink'],'axes.labelcolor':P['ink'],'axes.edgecolor':P['ink'],'xtick.color':P['ink'],'ytick.color':P['ink'],
 'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6,
 'xtick.major.size':2.2,'ytick.major.size':2.2,'pdf.fonttype':42,'ps.fonttype':42,'savefig.dpi':600,'legend.frameon':False})

def rbox(ax,x,y,w,h,fc,ec=None,lw=.0,alpha=1.0,r=.02):
    p=FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0,rounding_size={r}',facecolor=to_rgba(fc,alpha),edgecolor=ec or fc,lw=lw)
    ax.add_patch(p); return p

def arrow(ax,x1,y1,x2,y2,color=None,lw=1.0,style='-|>',ms=8,alpha=1.0,ls='-'):
    a=FancyArrowPatch((x1,y1),(x2,y2),arrowstyle=style,mutation_scale=ms,lw=lw,color=color or P['ink'],alpha=alpha,linestyle=ls,shrinkA=0,shrinkB=0)
    ax.add_patch(a); return a

def letter(ax,s):
    ax.text(-.035,1.075,s,transform=ax.transAxes,fontsize=11,fontweight='bold',va='top',ha='left',color=P['ink'])

fig=plt.figure(figsize=(7.2,4.55))
gs=fig.add_gridspec(2,2,left=.045,right=.985,top=.935,bottom=.045,wspace=.22,hspace=.34)

# ---------- a: paired-environment design ----------
ax=fig.add_subplot(gs[0,0]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off'); letter(ax,'a')
ax.text(0.005,0.955,'Paired design: same participants, two environments',fontsize=7.6,fontweight='bold',va='top')
# scene 1 card
def scene(ax,y,color,subtitle,main,body,icon):
    rbox(ax,.01,y,.98,.305,P['pale'],P['pale'],.7,.45,.022)
    # left accent strip
    rbox(ax,.01,y,.024,.305,color,color,.0,1.0,.01)
    ax.text(.065,y+.245,subtitle,fontsize=6.0,fontweight='bold',color=color,va='center')
    ax.text(.065,y+.155,main,fontsize=9.0,fontweight='bold',va='center')
    ax.text(.065,y+.075,body,fontsize=6.4,va='center')
    # icons on right
    bx,by=.83,y+.153
    if icon=='ward':
        ax.add_patch(Circle((bx,by),.047,facecolor=color,edgecolor='none',alpha=.88))
        ax.add_patch(Rectangle((bx-.024,by-.005),.048,.011,facecolor='white',edgecolor='none'))
        ax.add_patch(Rectangle((bx-.006,by-.024),.012,.048,facecolor='white',edgecolor='none'))
    else:
        verts=[(bx-.042,by+.048),(bx+.042,by+.048),(bx+.042,by-.005),(bx,by-.050),(bx-.042,by-.005)]
        ax.add_patch(Polygon(verts,closed=True,facecolor=color,edgecolor='none',alpha=.88))
        ax.plot([bx-.018,bx-.003,bx+.020],[by+.005,by-.017,by+.023],color='white',lw=1.2,solid_capstyle='round',solid_joinstyle='round')
scene(ax,.54,P['rose'],'SCENE 1 · SIMULATED','Simulated hospital ward','Visual · auditory · olfactory · tactile cues','ward')
scene(ax,.175,P['sky'],'SCENE 2 · SHIELDED','Shielded laboratory','Quiet and electromagnetically shielded enclosure','lab')
ax.text(.01,.085,'n = 14   ·   60 EEG channels   ·   250 Hz   ·   6 runs per scene   ·   order counterbalanced',fontsize=6.0,va='center')
ax.text(.01,.015,'4 classes: left hand, right hand, feet, rest',fontsize=6.2,va='center',color=P['ink'])

# ---------- b: trial timeline and classes ----------
ax=fig.add_subplot(gs[0,1]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off'); letter(ax,'b')
ax.text(.005,.955,'Cued trial: 2 s cue, 4 s task, 4 s rest',fontsize=7.6,fontweight='bold',va='top')
Y=.56; H=.17
segs=[(0.00,.20,'cue','2 s','Cue',P['pale']),(.20,.46,'task','4 s','Motor imagery',P['green']),(.66,.34,'rest','4 s','Rest',P['mint'])]
for xx,ww,key,dur,lab,col in segs:
    rbox(ax,xx,Y,ww,H,col,None,0,1 if key!='rest' else .62,.012)
# labels within or above
ax.text(.10,Y+H*.5,'Cue\n2 s',ha='center',va='center',fontsize=6.5,fontweight='bold')
ax.text(.43,Y+H*.5,'Motor imagery\n4 s',ha='center',va='center',fontsize=6.5,fontweight='bold',color='white' if False else P['ink'])
ax.text(.83,Y+H*.5,'Rest\n4 s',ha='center',va='center',fontsize=6.5,fontweight='bold')
# time ticks under
for xv,txt in [(0,'−2'),(.20,'0'),(.66,'4'),(1,'8')]:
    ax.plot([xv,xv],[Y-.02,Y],color=P['ink'],lw=.55); ax.text(xv,Y-.045,txt,ha='center',va='top',fontsize=5.8)
ax.text(.005,Y-.120,'Time from task onset (s)',fontsize=5.8,va='top')
# bracket over task segment
ax.plot([.20,.20],[Y+H+.025,Y+H+.060],color=P['green'],lw=.7); ax.plot([.66,.66],[Y+H+.025,Y+H+.060],color=P['green'],lw=.7); ax.plot([.20,.66],[Y+H+.060,Y+H+.060],color=P['green'],lw=.7)
ax.text(.43,Y+H+.080,'analysed 0–4 s',ha='center',va='bottom',fontsize=5.9,color=P['green'],fontweight='bold')
# classes chips
ax.text(.006,.325,'4 balanced classes',fontsize=6.2,fontweight='bold',va='center')
chip_cols=[P['blue'],P['sky'],P['green'],P['mint']]; names=['Left hand','Right hand','Feet','Rest']; x0=.006; ww=.235; gap=.02
for i,(nm,c) in enumerate(zip(names,chip_cols)):
    xx=x0+i*(ww+gap)
    rbox(ax,xx,.135,ww,.165,c,None,0,.28,.012)
    ax.add_patch(Circle((xx+.028,.217),.012,facecolor=c,edgecolor='none'))
    ax.text(xx+.048,.217,nm,ha='left',va='center',fontsize=6.1)
    ax.text(xx+ww/2,.154,'60 trials' if i<2 else '60 trials',ha='center',va='center',fontsize=5.3,color=P['ink'])
ax.text(.006,.045,'Two recordings had 70 trials per class (280 total).',fontsize=5.8,va='center',color=P['ink'])

# ---------- c: label-free analysis path ----------
ax=fig.add_subplot(gs[1,0]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off'); letter(ax,'c')
ax.text(.005,.955,'Label-free analysis path',fontsize=7.6,fontweight='bold',va='top')
steps=[('Per-recording z-score\n8–30 Hz band-pass','preprocessing'),
       ('Trial covariance\n10% shrinkage','covariance'),
       ('Euclidean alignment\nunlabelled target covariance','alignment'),
       ('Tangent space → PCA50 → LDA\nsource-trained classifier','classification')]
ys=[.685,.505,.325,.145]; cols=[P['pale'],P['mint'],P['sky'],P['green']]
# vertical rail
ax.plot([.055,.055],[.735,.165],color=P['pale'],lw=1.3,solid_capstyle='round',zorder=0)
for i,((main,sub),yy,col) in enumerate(zip(steps,ys,cols)):
    ax.add_patch(Circle((.055,yy+.055),.034,facecolor=col,edgecolor='white',lw=1.5,zorder=2))
    ax.text(.055,yy+.055,str(i+1),ha='center',va='center',fontsize=7.0,fontweight='bold',zorder=3)
    ax.text(.115,yy+.095,main.split('\n')[0],fontsize=6.9,va='center',fontweight='bold')
    ax.text(.115,yy+.035,main.split('\n')[1],fontsize=6.0,va='center',color=P['ink'])
    if i<3: ax.text(.995,yy+.055,'no target labels' if i==2 else '',ha='right',va='center',fontsize=5.5,color=P['day'] if False else P['ink'],style='italic')
ax.text(.115,.040,'Bidirectional training → test; both directions reported.',fontsize=5.8,va='center')

# ---------- d: calibration budget ----------
ax=fig.add_subplot(gs[1,1]); letter(ax,'d')
sm=json.load(open(r'C:/Users/XYYL/Desktop/_work/direction01/results_summary.json'))
K=np.array(sm['graz']['calibration']['k']); R=np.array(sm['graz']['calibration']['recovery_pct'])
ax.plot(K,R,color=P['green'],lw=1.8,marker='o',ms=3.8,mec='white',mew=.5,zorder=3)
ax.fill_between(K,R,color=P['mint'],alpha=.22,lw=0)
ax.axhline(80,ls=(0,(3,1.5)),lw=.7,color=P['mauve'])
ax.text(39.5,82.5,'80% criterion',ha='right',va='bottom',fontsize=5.8,color=P['mauve'])
ax.scatter([40],[79.949],s=55,facecolor=P['ink'],edgecolor='white',linewidth=.7,zorder=4)
ax.set_xlim(-1.5,42); ax.set_ylim(0,108); ax.set_xticks(K); ax.set_yticks([0,50,100]); ax.set_xlabel('Labelled target trials per class ($k$)'); ax.set_ylabel('Gap recovered (%)')
ax.set_title('  Calibration boundary (Graz, n = 14)',loc='left',fontsize=7.6,fontweight='bold',pad=4)
ax.tick_params(length=2.2,pad=1.5)

fig.savefig(OUT/'Figure1_design_and_analysis.png',bbox_inches='tight',dpi=600)
fig.savefig(OUT/'Figure1_design_and_analysis.pdf',bbox_inches='tight')
plt.close(fig); print('v3 saved')
