"""
Nightjar Transport Canada -- Project 2
Trade Compliance & Documentation Analysis: Telecommunications Equipment
Author: Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111
GitHub: github.com/nicholasstevenr
"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
SEED=1731; rng=np.random.default_rng(SEED)
months=np.arange(1,25)
compliance=(97.8+rng.normal(0,0.8,24)).clip(93,100)
exceptions=(3.5+rng.normal(0,0.6,24)).clip(0.3)
pk_m=int(np.argmax(compliance))+1; pk_c=round(float(compliance[np.argmax(compliance)]),2)
tr_m=int(np.argmin(exceptions))+1; tr_e=round(float(exceptions[np.argmin(exceptions)]),2)
print(f"Compliance peak M{pk_m}={pk_c}% | Exception trough M{tr_m}={tr_e}%")
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150,sharex=True)
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months,compliance,color=TEAL,linewidth=2,marker="o",markersize=3)
ax1.axhline(97.8,color=RED,linestyle="--",linewidth=1.2,label="Base Compliance 97.8%")
ax1.set_ylabel("Compliance Rate (%)",color=SLATE); ax1.legend(fontsize=8); ax1.set_ylim(88,101)
ax1.set_title("Nightjar Transport Canada -- Trade Compliance: Telecom Equipment",color=NAVY,fontweight="bold",fontsize=10)
ax2.plot(months,exceptions,color=AMBER,linewidth=2,marker="s",markersize=3)
ax2.axhline(3.5,color=RED,linestyle="--",linewidth=1.2,label="Base Exceptions 3.5%")
ax2.set_ylabel("Exception Rate (%)",color=SLATE); ax2.set_xlabel("Month",color=SLATE); ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig("chart_p2.png",dpi=150,bbox_inches="tight"); plt.close(); print("chart_p2.png saved.")
