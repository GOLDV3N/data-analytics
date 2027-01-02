import matplotlib.pyplot as plt 
days=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
instagram=[12,15,14,16,19,24,22]
youtube=[9,9,11,10,13,18,16]
tiktok=[19,21,18,23,27,32,29]
names=["instagram","youtube","Tiktok"]
data=[instagram,youtube,tiktok]
colors=["pink","red","black"]
fig,axes=plt.subplots(2,2,figsize=(12,8))
ax1=axes[0,0]
for i in range(3):
    ax1.plot(days,data[i],marker="o",label=names[i])
ax1.set_title("daily post trends")
ax1.set_xlabel("days")
ax1.set_ylabel("posts")
ax1.legend()
ax1.grid(True)


ax2=axes[0,1]
totals=[sum(values) for values in data]
ax2.bar(names,totals,color=colors)
ax2.set_title=("total weekly posts")
ax2.set_xlabel("platforms")
ax2.set_ylabel("posts")

ax3=axes[1,0]