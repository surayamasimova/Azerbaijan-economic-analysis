import wbgapi as wb
import pandas as pd
import matplotlib.pyplot as plt

indicators = {
    'NY.GDP.MKTP.CD': 'GDP_USD',
    'SE.XPD.TOTL.GD.ZS': 'Education_Expenditure_Pct_GDP'
}

df = wb.data.DataFrame(indicators.keys(), 'AZE', time=range(2000, 2025)).T
df.index = df.index.str.replace('YR','').astype(int)
df.columns = indicators.values()
df['GDP_Billion_USD'] = df['GDP_USD'] / 1e9

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 18))

ax1.plot(df.index, df['GDP_Billion_USD'], color='#000080', marker='o', linewidth=2.5, markersize=6, zorder=2)
ax1.set_title('Azerbaijan Economic Growth: The Wealth Generation (2000-2024)', fontsize=18, fontweight='bold', pad=30)
ax1.set_ylabel('GDP (Billion USD)', fontsize=14, labelpad=15)
ax1.grid(True, linestyle='--', alpha=0.6)
ax1.set_xticks(df.index)
ax1.tick_params(axis='x', rotation=45, labelsize=11)
ax1.get_yaxis().get_major_formatter().set_scientific(False)

ax1.set_ylim(0, df['GDP_Billion_USD'].max() + 25)

ax1.annotate('2014 Peak\n(Pre-devaluation)',
             xy=(2014, 75.24), xytext=(2006, 90),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1.5, headwidth=8),
             fontsize=12, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="black", alpha=0.8))

real_2022_gdp = df.loc[2022, 'GDP_Billion_USD']
ax1.annotate('2022 Historical High',
             xy=(2022, real_2022_gdp), xytext=(2015, 95),
             arrowprops=dict(facecolor='darkblue', shrink=0.05, width=1.5, headwidth=8),
             fontsize=12, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="darkblue", alpha=0.8))

edu_data = df['Education_Expenditure_Pct_GDP'].dropna()
ax2.plot(edu_data.index, edu_data, color='#8B0000', marker='s', linewidth=2.5, markersize=6, zorder=2)
ax2.set_title('Investment in Human Capital: Education Expenditure as % of GDP', fontsize=18, fontweight='bold', pad=30)
ax2.set_xlabel('Year', fontsize=14, labelpad=15)
ax2.set_ylabel('Percentage of GDP (%)', fontsize=14, labelpad=15)
ax2.grid(True, linestyle='--', alpha=0.6)
ax2.set_xticks(df.index)
ax2.tick_params(axis='x', rotation=45, labelsize=11)

ax2.set_ylim(1.5, 5.5)

real_2011_edu = df.loc[2011, 'Education_Expenditure_Pct_GDP']
ax2.annotate('THE PARADOX:\nEconomic Wealth vs.\nLagging Investment',
             xy=(2011, real_2011_edu), xytext=(2002, 1.8),
             arrowprops=dict(arrowstyle='->', color='black', lw=2, connectionstyle="arc3,rad=.2"),
             fontsize=12, fontweight='bold', color='#333333',
             bbox=dict(boxstyle="round,pad=0.5", fc="#f9f9f9", ec="grey", alpha=0.9))

real_2020_edu = df.loc[2020, 'Education_Expenditure_Pct_GDP']
ax2.annotate('2020: Pandemic Effect\n(GDP Contraction)',
             xy=(2020, real_2020_edu), xytext=(2008, 5.0),
             arrowprops=dict(facecolor='darkgreen', shrink=0.05, width=1.5, headwidth=8),
             fontsize=12, fontweight='bold', color='darkgreen',
             bbox=dict(boxstyle="round,pad=0.5", fc="white", ec="darkgreen", alpha=0.9))

plt.subplots_adjust(hspace=0.4)
plt.savefig('azerbaijan_analysis_clear.png', dpi=300, bbox_inches='tight')
plt.show()
