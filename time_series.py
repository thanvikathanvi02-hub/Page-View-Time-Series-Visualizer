import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import seaborn as sns

def draw_line_plot():
    df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)
    df = df[(df['value'] >= df['value'].quantile(0.025)) &
            (df['value'] <= df['value'].quantile(0.975))]

    fig, ax = plt.subplots(figsize=(16, 5))
    ax.plot(df.index, df['value'], color='red')
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)
    df = df[(df['value'] >= df['value'].quantile(0.025)) &
            (df['value'] <= df['value'].quantile(0.975))]

    df['year'] = df.index.year
    df['month'] = df.index.month_name()

    df_bar = df.groupby(['year', 'month'])['value'].mean().unstack()
    months = ['January','February','March','April','May','June',
              'July','August','September','October','November','December']
    df_bar = df_bar[months]

    fig = df_bar.plot(kind='bar', figsize=(16, 6)).get_figure()
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months')
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)
    df = df[(df['value'] >= df['value'].quantile(0.025)) &
            (df['value'] <= df['value'].quantile(0.975))]

    df['year'] = df.index.year
    df['month'] = df.index.month

    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    sns.boxplot(data=df, x='year', y='value', ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    sns.boxplot(data=df, x='month', y='value', ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')
    fig.savefig('box_plot.png')
    return fig