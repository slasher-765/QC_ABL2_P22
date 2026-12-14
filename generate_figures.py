from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
D=P/'data'; I=P/'images'; I.mkdir(exist_ok=True)
r=pd.read_csv(D/'exact_sweep.csv'); s=pd.read_csv(D/'optimal_iterations.csv'); o=pd.read_csv(D/'optimizer_summary.csv'); gates=pd.read_csv(D/'gate_counts.csv')
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.23,'figure.dpi':160})
def save(fig,name):
    fig.tight_layout(); fig.savefig(I/name,dpi=240,bbox_inches='tight',facecolor='white');plt.close(fig)
# Intro example: actual three-qubit curves.
fig,ax=plt.subplots(figsize=(6.4,2.75))
for noise,level,label in [('ideal',0,'Ideal'),('depolarizing',.05,'Depolarising p = 0.05'),('coherent',5,'Coherent 5 degrees')]:
    g=r[(r.n==3)&(r.noise==noise)&np.isclose(r.strength,level)].sort_values('k');ax.plot(g.k,100*g.p_exact,'o-',label=label,linewidth=1.8)
ax.set(xlabel='Grover iterations',ylabel='Success probability (%)',xticks=range(5),ylim=(0,105));ax.legend(loc='lower left',fontsize=8);save(fig,'three_qubit_curves.png')
# Scaling and optimal iteration counts.
fig,(a,b)=plt.subplots(1,2,figsize=(8.0,3.05))
g=s[(s.noise=='depolarizing')&np.isclose(s.strength,.001)].sort_values('n');a.plot(g.n,g.max_p*100,'o-',linewidth=2);a.set(xlabel='Qubits',ylabel='Maximum success (%)',title='Fixed depolarising p = 0.001',xticks=range(3,11),ylim=(0,105))
for x,y in zip(g.n,g.max_p*100):a.annotate(f'{y:.1f}',(x,y),xytext=(0,6),textcoords='offset points',ha='center',fontsize=8)
g=s[(s.n==10)&((s.noise=='ideal')|((s.noise=='depolarizing')&(s.strength<=.01)))].sort_values('strength');labels=[f'{x*100:g}%' for x in g.strength]; bars=b.bar(labels,g.best_k);b.bar_label(bars,padding=2,fontsize=9);b.set(xlabel='Depolarising parameter',ylabel='Best iteration count',title='Ten-qubit search',ylim=(0,29));save(fig,'depolarising_results.png')
# Coherent + break even.
fig,(a,b)=plt.subplots(1,2,figsize=(8.0,3.1))
g=s[(s.n==3)&s.noise.isin(['ideal','coherent'])].sort_values('strength');x=np.arange(len(g));a.plot(x,100*g.max_p,'o-',linewidth=1.8);a.set(xticks=x,xticklabels=[f'{v:g}' for v in g.strength],xlabel='Coherent error (degrees)',ylabel='Maximum success (%)',ylim=(0,105),title='Three-qubit coherent noise');a.tick_params(axis='x',labelsize=8)
g=s[(s.n==10)&((s.noise=='ideal')|((s.noise=='depolarizing')&(s.strength<=.02)))].sort_values('strength');x=np.arange(len(g));b.plot(x,g.min_cost,'o-',label='Minimum quantum cost');b.axhline(512.5,ls='--',label='Classical, no replacement');b.axhline(1024,ls=':',label='Classical, replacement');b.set(xticks=x,xticklabels=[f'{v*100:g}%' for v in g.strength],xlabel='Depolarising parameter',ylabel='Expected oracle calls',title='Ten-qubit break-even',ylim=(0,1150));b.legend(fontsize=7,loc='lower right');save(fig,'coherent_and_break_even.png')
# optimization results
m=o.groupby('method')[['mean_search_shots','mean_regret']].mean().reindex(['full_grid','budget_grid','optuna_tpe']); labels=['Full grid','Budget grid','Optuna']
fig,(a,b)=plt.subplots(1,2,figsize=(7.4,2.8));bars=a.bar(labels,m.mean_search_shots);a.bar_label(bars,fmt='%.0f',padding=2);a.set(ylabel='Average search shots',ylim=(0,6100),title='Measurement budget');bars=b.bar(labels,m.mean_regret*100);b.bar_label(bars,fmt='%.2f',padding=2);b.set(ylabel='Mean regret (percentage points)',ylim=(0,7.2),title='Optimization accuracy');save(fig,'optimizer_comparison.png')
# Actual full-grid heatmap for best k; all eight levels.
g=s[s.noise=='depolarizing'].pivot(index='n',columns='strength',values='best_k');fig,ax=plt.subplots(figsize=(6.8,3.15));im=ax.imshow(g.to_numpy(),aspect='auto',cmap='Blues',vmin=0,vmax=8);ax.set(xticks=range(len(g.columns)),xticklabels=[f'{x*100:g}%' for x in g.columns],yticks=range(len(g.index)),yticklabels=g.index,xlabel='Depolarising parameter',ylabel='Qubits');ax.grid(False)
for i in range(len(g.index)):
 for j in range(len(g.columns)):
  v=int(g.iloc[i,j]);ax.text(j,i,str(v),ha='center',va='center',color='white' if v>=5 else 'black',fontsize=9)
fig.colorbar(im,ax=ax,label='Best iteration count',shrink=.86);save(fig,'optimal_iteration_heatmap.png')
# Standalone graphs for the expanded report.
fig,ax=plt.subplots(figsize=(6.4,3.05));ax.plot(gates.n,gates.oracle_cx,'o-',label='Oracle CX');ax.plot(gates.n,gates.total_cx,'s-',label='Total CX per iteration');ax.set(xlabel='Number of qubits',ylabel='CNOT gate count',xticks=range(3,11));ax.legend();save(fig,'gate_counts.png')
fig,ax=plt.subplots(figsize=(6.4,3.0));g=s[(s.noise=='depolarizing')&np.isclose(s.strength,.001)].sort_values('n');ax.plot(g.n,100*g.max_p,'o-',linewidth=2);ax.set(xlabel='Number of qubits',ylabel='Maximum success (%)',xticks=range(3,11),ylim=(0,105));
for x,y in zip(g.n,100*g.max_p):ax.annotate(f'{y:.2f}',(x,y),xytext=(0,7),textcoords='offset points',ha='center',fontsize=8)
save(fig,'fixed_noise_scaling.png')
fig,ax=plt.subplots(figsize=(6.5,3.1));g=r[(r.n==10)&((r.noise=='ideal')|((r.noise=='depolarizing')&r.strength.isin([.001,.003,.005])))];
for (kind,p),v in g.groupby(['noise','strength']):
 v=v.sort_values('k');ax.plot(v.k,100*v.p_exact,label='Ideal' if kind=='ideal' else f'p = {p:g}',lw=1.8)
ax.set(xlabel='Grover iterations',ylabel='Success probability (%)',yscale='log',ylim=(.000001,120));ax.legend(fontsize=8);save(fig,'ten_qubit_curves.png')
fig,ax=plt.subplots(figsize=(6.4,3.0));g=s[(s.n==3)&s.noise.isin(['ideal','coherent'])].sort_values('strength');x=np.arange(len(g));ax.plot(x,100*g.max_p,'o-');ax.set(xticks=x,xticklabels=[f'{v:g}' for v in g.strength],xlabel='Coherent error (degrees; tested levels)',ylabel='Maximum success (%)',ylim=(55,102));save(fig,'coherent_three.png')
fig,ax=plt.subplots(figsize=(6.4,3.0));g=s[(s.n==10)&((s.noise=='ideal')|((s.noise=='depolarizing')&(s.strength<=.02)))].sort_values('strength');x=np.arange(len(g));ax.plot(x,g.min_cost,'o-',label='Minimum quantum cost');ax.axhline(512.5,ls='--',label='Classical without replacement');ax.axhline(1024,ls=':',label='Classical with replacement');ax.set(xticks=x,xticklabels=[f'{v*100:g}%' for v in g.strength],xlabel='Depolarising parameter (tested levels)',ylabel='Expected oracle calls',ylim=(0,1150));ax.legend(fontsize=8,loc='lower right');save(fig,'break_even_ten.png')
f=pd.read_csv(D/'fitted_curves.csv');fig,axs=plt.subplots(1,2,figsize=(7.6,3.0));
for ax,kind,p in zip(axs,['depolarizing','coherent'],[.001,5]):
 g=f[(f.n==8)&(f.noise==kind)&np.isclose(f.strength,p)].sort_values('k');ax.plot(g.k,g.p_exact,'o',ms=3,label='Aer');ax.plot(g.k,g.p_fit,'-',label='Fit');ax.set(xlabel='Iterations',ylabel='Success probability',title=f'{kind}, {p:g}');ax.legend(fontsize=8)
save(fig,'fit_examples.png')
# Schematic, deliberately labelled conceptual rather than experimental.
from matplotlib.patches import FancyBboxPatch
fig,ax=plt.subplots(figsize=(7,2.2));ax.set(xlim=(0,10),ylim=(0,3));ax.axis('off')
for x,t in [(0.1,'Prepare\nqubits'),(2.15,'Hadamard\ngates'),(4.2,'Oracle'),(6.25,'Diffuser'),(8.3,'Measure')]:
 ax.add_patch(FancyBboxPatch((x,1.0),1.55,1.0,boxstyle='round,pad=.08',facecolor='#e6eef8',edgecolor='#264e78'));ax.text(x+.775,1.5,t,ha='center',va='center',fontsize=11)
 if x<8:ax.annotate('',xy=(x+2.02,1.5),xytext=(x+1.60,1.5),arrowprops=dict(arrowstyle='->',color='#444'))
ax.annotate('',xy=(4.97,.93),xytext=(7.02,.93),arrowprops=dict(arrowstyle='->',connectionstyle='arc3,rad=.55',color='#264e78'));ax.text(6,.25,'Repeat oracle + diffuser k times',ha='center',fontsize=10);save(fig,'grover_workflow.png')
fig,axs=plt.subplots(1,2,figsize=(6.6,2.5));
for ax,typ in zip(axs,['Depolarising: random disturbance','Coherent: systematic extra rotation']):
 ax.set_aspect('equal');ax.set_xlim(-1.2,1.2);ax.set_ylim(-1.2,1.2);ax.axis('off');ax.add_patch(plt.Circle((0,0),1,fill=False,color='#9da7b4'));ax.arrow(0,0,0,.88,head_width=.08,color='#264e78',length_includes_head=True);ax.set_title(typ,fontsize=10)
 if typ.startswith('Depolarising'):
  for a in [-.8,-.35,.25,.7,1.5]:ax.arrow(0,0,.65*np.sin(a),.65*np.cos(a),head_width=.055,color='#d28c48',alpha=.7,length_includes_head=True)
 else:ax.arrow(0,0,.42,.77,head_width=.08,color='#d28c48',length_includes_head=True)
save(fig,'noise_concept.png')
