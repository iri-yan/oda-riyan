import numpy as np

def fetch_medal_tally(df, year, country):

    medal_df = df.drop_duplicates(
        subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal']
    )

    medal_df = medal_df.dropna(subset=['region'])

    if year == 'Overall' and country == 'Overall':
        temp_df = medal_df
        x = temp_df.groupby('region')[['Gold', 'Silver', 'Bronze']].sum().reset_index()
        x = x.sort_values('Gold', ascending=False)

    elif year == 'Overall' and country != 'Overall':
        temp_df = medal_df[medal_df['region'] == country]
        x = temp_df.groupby('Year')[['Gold', 'Silver', 'Bronze']].sum().reset_index()

    elif year != 'Overall' and country == 'Overall':
        temp_df = medal_df[medal_df['Year'] == int(year)]
        x = temp_df.groupby('region')[['Gold', 'Silver', 'Bronze']].sum().reset_index()
        x = x.sort_values('Gold', ascending=False)

    else:
        temp_df = medal_df[
            (medal_df['Year'] == int(year)) &
            (medal_df['region'] == country)
        ]
        x = temp_df.groupby('region')[['Gold', 'Silver', 'Bronze']].sum().reset_index()

    x['total'] = x['Gold'] + x['Silver'] + x['Bronze']

    return x


def country_year_list(df):
    years = df["Year"].unique().tolist()
    years.sort()
    years.insert(0, 'Overall')

    country = np.unique(df['region'].dropna().values).tolist()
    country.sort()
    country.insert(0, 'Overall')

    return years, country


def participating_nations_over_time(df):

    df = df.drop_duplicates(['Year', 'region'])

    nations = df.groupby('Year')['region'].nunique().reset_index()

    nations.columns = ['Edition', 'No of Countries']

    return nations


def events_over_time(df):

    df = df.drop_duplicates(['Year', 'Event'])

    events = df.groupby('Year')['Event'].count().reset_index()

    events.columns = ['Year', 'No of Events']

    return events


def athlete_medal_tally(df):

    temp_df = df.dropna(subset=['Medal'])

    medal_tally = temp_df.groupby(['Name', 'Sport', 'region', 'Medal']) \
        .size().unstack(fill_value=0).reset_index()

    for col in ['Gold', 'Silver', 'Bronze']:
        if col not in medal_tally.columns:
            medal_tally[col] = 0

    medal_tally['Total'] = (
        medal_tally['Gold'] +
        medal_tally['Silver'] +
        medal_tally['Bronze']
    )

    medal_tally = medal_tally.sort_values('Total', ascending=False)

    return medal_tally
def country_medal_trend(df, country):

    temp_df = df.dropna(subset=['Medal'])
    temp_df = df.drop_duplicates(
        subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'],
    )
    temp_df = temp_df[temp_df['region'] == country]

    trend = temp_df.groupby('Year')['Medal'].count().reset_index()

    trend.rename(columns={'Medal': 'Medals'}, inplace=True)

    return trend
def country_sport_heatmap(df, country):

    temp_df = df.dropna(subset=['Medal'])
    temp_df = df.drop_duplicates(
        subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'],
    )
    temp_df = temp_df[temp_df['region'] == country]

    heatmap_df = temp_df.pivot_table(
        index='Sport',
        columns='Year',
        values='Medal',
        aggfunc='count'
    ).fillna(0)

    return heatmap_df
def country_top_athletes(df, country):

    temp_df = df.dropna(subset=['Medal'])
    temp_df = temp_df[temp_df['region'] == country]

    athlete_df = temp_df.groupby(['Name', 'Sport'])['Medal'] \
        .count().reset_index()

    athlete_df.rename(columns={'Medal': 'Medals'}, inplace=True)

    athlete_df = athlete_df.sort_values('Medals', ascending=False)

    return athlete_df