import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(layout='wide')

df=pd.read_csv('india.csv')
print(df.sample(3))

list_of_states=df['State'].unique().tolist()
list_of_states.insert(0, 'Overall India')

st.sidebar.title("India's Data Vizualization")
selected_state=st.sidebar.selectbox('Select a state', list_of_states)

primary=st.sidebar.selectbox('Select primary parameter', sorted(df.columns[[4,10,11,12,13]].tolist()))
secondary=st.sidebar.selectbox('Select secondary parameter', sorted(df.columns[[4,10,11,12,13]].tolist()))

plot=st.sidebar.button('Plot Graph')

if plot:
    st.text('Size reflects Primary parameter')
    st.text('Color reflects Secondary parameter')
    
    if selected_state=='Overall India':
        #plot for India
        fig = px.scatter_mapbox(df,
                                lat='Latitude',
                                lon='Longitude',
                                size=primary,
                                color=secondary,
                                mapbox_style='carto-positron',
                                zoom=3,
                                size_max=35,
                                width=1800,
                                height=800,
                                hover_name='District'
                                )

        st.plotly_chart(fig, config={"scrollZoom": True}, use_container_width=True)

    else:
        state_df=df[df['State']==selected_state]

        fig = px.scatter_mapbox(state_df,
                                lat='Latitude',
                                lon='Longitude',
                                size=primary,
                                color=secondary,
                                mapbox_style='carto-positron',
                                zoom=3,
                                size_max=35,
                                width=1800,
                                height=800,
                                color_continuous_scale=px.colors.sequential.Plasma,
                                hover_name='District'
                                )

        st.plotly_chart(fig, config={"scrollZoom": True}, use_container_width=True)