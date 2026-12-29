import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import linregress


def draw_plot():
    df = pd.read_csv('epa-sea-level.csv')
    level = 'CSIRO Adjusted Sea Level'
    last_year = df['Year'].max()
    target = 2050

    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=130, layout='constrained')
    ax.scatter(df['Year'], df[level], s=22, color='#27496b', alpha=0.75,
               edgecolors='white', linewidths=0.4, label='CSIRO observations')

    # La zona sombreada distingue la proyección de los años con mediciones.
    ax.axvspan(last_year, target, color='#edf4f7', zorder=0)
    ax.text((last_year + target) / 2, 16.8, 'PROJECTION', ha='center',
            color='#516778', fontsize=9, weight='bold')

    def plot_trend(data, color, style):
        fit = linregress(data['Year'], data[level])
        start = data['Year'].min()
        years = np.arange(start, target + 1)
        predicted = fit.intercept + fit.slope * years
        ax.plot(years, predicted, color=color, linestyle=style, linewidth=2.2,
                label=f'Linear fit, {start}–{last_year}')
        ax.annotate(f'{predicted[-1]:.2f} in', (target, predicted[-1]),
                    xytext=(7, 0), textcoords='offset points', va='center',
                    color=color, weight='bold', fontsize=11)

    # Ajustar cada recta solo con las observaciones de su período.
    plot_trend(df, '#00796b', '-')
    plot_trend(df.loc[df['Year'] >= 2000], '#c54e21', '--')

    ax.set_title('Rise in Sea Level', fontsize=17, weight='bold', pad=14)
    ax.set_xlabel('Year', labelpad=9)
    ax.set_ylabel('Sea Level (inches)', labelpad=9)
    ax.set_xticks(np.arange(1850, 2076, 25))
    ax.set_xlim(1870, 2068)
    ax.set_ylim(-1.5, 18)
    ax.set_axisbelow(True)
    ax.grid(axis='y', color='#dce4eb', linewidth=0.7)
    ax.spines[['top', 'right']].set_visible(False)
    ax.legend(loc='upper left', frameon=False, labelspacing=0.8)

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
