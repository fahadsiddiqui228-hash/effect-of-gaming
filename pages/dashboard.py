import streamlit as st
import plotly.express as px
import pandas as pd

st.title('Effect of Gaming Dashboard')

df = pd.read_csv('new.csv')

sidebar = st.sidebar

sidebar.title('Filters')
gender = sidebar.selectbox('Select a Gender',['male','female','all'])

if gender == 'all':
    filtered_data = df
else:
    filtered_data = df[df['Gender']== gender]
    
gametype_data= filtered_data.groupby('Types of Video Games').count()['Gender'].reset_index()
plot1 = px.bar(gametype_data, x='Types of Video Games',y='Gender', color='Types of Video Games', title='Types of Video Games' )
st.markdown('###Types of Video Games')
st.plotly_chart(plot1)
st.markdown("In the above chart, we can see the types of games played by males and females and we can see most people loves to play action and sports games.")

plot2 = px.histogram(
    filtered_data,
    x="Student Age",
    nbins=10,
    title="Age Distribution of Students",
)          
st.plotly_chart(plot2)
st.markdown("In the above chart, we can see the age distribution of students.")

game_type = filtered_data["Types of Video Games"].value_counts().reset_index()
game_type.columns = ["Game Type", "Count"]

plot3 = px.bar(
    game_type,
    x="Game Type",
    y="Count",
    color="Game Type",
    title="Most Popular Game Types"
)
st.plotly_chart(plot3)
st.markdown("In the above chart, we can see types of video games played by males and females.")

duration_counts = filtered_data["Duration of games played"].value_counts().reset_index()
duration_counts.columns = ["Duration", "Count"]

plot4 = px.bar(
    duration_counts,
    x="Duration",
    y="Count",
    color="Duration",
    title="Daily Game Playing Duration"
)
st.plotly_chart(plot4) 
st.markdown('In the above chart, we can see the duration of games played by people and most people play for less than 1 hour.')

top_games = filtered_data["Name the video game you usually play "].value_counts().head(10).reset_index()
top_games.columns = ["Game Name", "Count"]

plot5 = px.bar(
    top_games,
    x="Game Name",
    y="Count",
    color="Game Name",
    title="Top 10 Most Played Video Games"
)
st.plotly_chart(plot5)
st.markdown("In the above chart, we can see the Top 10 most played games with Pubg on highest and candy crush on lowest.")


belief_counts = filtered_data["Do you believe that playing violent video games can lead to aggressive behavior in real life?"].value_counts().reset_index()
belief_counts.columns = ["Response", "Count"]

plot6 = px.pie(
    belief_counts,
    names="Response",
    values="Count",
    title="Belief About Violent Games Causing Aggression"
)
st.plotly_chart(plot6)
st.markdown("In the above chart, we can see 64.6 % people believe that violent games cause aggression.")


delinq = filtered_data["Have you ever been involved in delinquent behaviour? like stealing, breaking things of others"].value_counts().reset_index()
delinq.columns = ["Response", "Count"]

plot7 = px.pie(
    delinq,
    names="Response",
    values="Count",
    title="Involvement in Delinquent Behaviour"
)
st.plotly_chart(plot7)
st.markdown("In the above chart,we can see 71.4 % people involes in delinquent behaviour.")

city_count= filtered_data.groupby("City").count()['Gender']
plot8 = px.bar(city_count, color=city_count.index, title='City Count by Population')
st.plotly_chart(plot8)
st.markdown("In the above chart, we can most popular city is Lahore. ")