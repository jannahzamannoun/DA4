import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# 1 - Import data (Make sure to parse dates and set index to 'date')
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')

# 2 - Clean data by filtering out top 2.5% and bottom 2.5% of page views
df = df[
    (df['value'] >= df['value'].quantile(0.025)) &
    (df['value'] <= df['value'].quantile(0.975))
]


def draw_line_plot():
    # Copy data for modification
    df_line = df.copy()

    # Create the matplotlib figure
    fig, ax = plt.subplots(figsize=(15, 5))
    
    # Plot the line chart
    ax.plot(df_line.index, df_line['value'], color='red', linewidth=1)
    
    # Titles and labels
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Save image and return fig (Don't modify)
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    # Copy data and prepare elements for bar plot
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.strftime('%B')

    # Group data by year and month, calculating the mean page views
    df_grouped = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # Order columns sequentially from January to December
    months_order = [
        'January', 'February', 'March', 'April', 'May', 'June', 
        'July', 'August', 'September', 'October', 'November', 'December'
    ]
    df_grouped = df_grouped.reindex(columns=months_order)

    # Draw the bar plot
    fig = df_grouped.plot(kind='bar', figsize=(10, 8), ylabel='Average Page Views', xlabel='Years').get_figure()
    
    # Customize the legend structure
    plt.legend(title='Months', labels=months_order)

    # Save image and return fig (Don't modify)
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():
    # Prepare data for box plots (this part is partially in the boilerplate)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Ensure month strings order correctly starting from Jan
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    # Set up matplotlib subplots side-by-side
    fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(16, 6))

    # Draw Year-wise Box Plot (Trend)
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0], palette='Set2')
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Draw Month-wise Box Plot (Seasonality)
    sns.boxplot(x='month', y='value', data=df_box, ax=axes[1], order=month_order, palette='Set3')
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    # Save image and return fig (Don't modify)
    fig.savefig('box_plot.png')
    return fig
