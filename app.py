import streamlit as st
import pandas as pd
import preprocessor
import helper
import plotly.express as px

# ------------------ LOAD DATA ------------------
df = pd.read_csv('athlete_events.csv')
region_df = pd.read_csv('noc_regions.csv')

df = preprocessor.preprocess(df, region_df)

# ------------------ SIDEBAR ------------------
st.sidebar.title("Olympics Analysis")
st.sidebar.image(
    'https://f2fa1cdd9340fae53fcb49f577292458.cdn.bubble.io/cdn-cgi/image/w=,h=,f=auto,dpr=1,fit=contain/f1668170930744x715945933506628700/001.jpg'
)

user_menu = st.sidebar.radio(
    'Select an option',
    (
        'Medal Tally',
        'Overall Analysis',
        'Country-wise Analysis'
    )
)

# ------------------ MEDAL TALLY ------------------
if user_menu == 'Medal Tally':
    st.header("Medal Tally")

    years, country = helper.country_year_list(df)

    selected_year = st.selectbox("Select Year", years)
    selected_country = st.selectbox("Select Country", country)

    result = helper.fetch_medal_tally(df, selected_year, selected_country)

    st.dataframe(result)

    # Top 10 countries graph
    top_n = result.head(10)

    fig = px.bar(
        top_n,
        x='region',
        y=['Gold', 'Silver', 'Bronze'],
        title='Top 10 Countries Medal Distribution'
    )

    st.plotly_chart(fig, use_container_width=True)
elif user_menu == 'Overall Analysis':

    st.title("Top Statistics")

    editions = df['Year'].nunique() - 1
    cities = df['City'].nunique()
    sports = df['Sport'].nunique()
    events = df['Event'].nunique()
    athletes = df['Name'].nunique()
    nations = df['region'].nunique()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Editions")
        st.title(editions)

    with col2:
        st.subheader("Hosts")
        st.title(cities)

    with col3:
        st.subheader("Sports")
        st.title(sports)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Events")
        st.title(events)

    with col2:
        st.subheader("Nations")
        st.title(nations)

    with col3:
        st.subheader("Athletes")
        st.title(athletes)

    # 🔥 NOW OUTSIDE columns → full width

    # Nations over time
    nations_df = helper.participating_nations_over_time(df)

    fig1 = px.line(
        nations_df,
        x="Edition",
        y="No of Countries",
        title="Participating Nations Over Time"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Events over time
    events_df = helper.events_over_time(df)

    fig2 = px.line(
        events_df,
        x='Year',
        y='No of Events',
        title='Events Over the Years'
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Athlete table
    st.title("Most Successful Athletes")

    sports_list = df['Sport'].dropna().unique().tolist()
    sports_list.sort()
    sports_list.insert(0, 'Overall')

    selected_sport = st.selectbox("Select Sport", sports_list)

    athlete_df = helper.athlete_medal_tally(df)

    if selected_sport != 'Overall':
        athlete_df = athlete_df[athlete_df['Sport'] == selected_sport]

    st.dataframe(athlete_df.head(50))
elif user_menu == 'Country-wise Analysis':

    st.title("Country-wise Analysis")

    # country dropdown
    countries = df['region'].dropna().unique().tolist()
    countries.sort()

    selected_country = st.selectbox("Select Country", countries)

    # 📈 medal trend
    trend_df = helper.country_medal_trend(df, selected_country)

    fig = px.line(trend_df, x='Year', y='Medals',
                  title=f"{selected_country} Medal Trend")

    st.plotly_chart(fig, use_container_width=True)
    # 🔥 heatmap
    st.title(f"{selected_country} - Sport Performance Heatmap")

    heatmap_df = helper.country_sport_heatmap(df, selected_country)

    fig = px.imshow(
        heatmap_df,
        aspect='auto',
        title="Medals by Sport & Year"
    )

    st.plotly_chart(fig, use_container_width=True)
    # 🏅 top athletes
    st.title(f"Top Athletes from {selected_country}")

    athlete_df = helper.country_top_athletes(df, selected_country)

    st.dataframe(athlete_df.head(50))