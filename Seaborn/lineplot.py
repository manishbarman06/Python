import matplotlib.pyplot as plt 
import seaborn as sns

fmri = sns.load_dataset('fmri')
sns.lineplot(x='timepoint', y='signal', hue='region', data=fmri)
plt.show()