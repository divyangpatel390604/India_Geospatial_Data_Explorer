import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

final_df=pd.read_csv('india.csv')
list_of_states=list(final_df['State'].unique())
list_of_states.insert(0,'Overall India')

st.sidebar.title("India's Data analysis")

selected_state=st.sidebar.selectbox('Select a State',list_of_states)
primary=st.sidebar.selectbox('Select Primary Parameter(Color)',sorted(final_df.columns[5:]))
secondary=st.sidebar.selectbox('Select Secondary Parameter(Size)',sorted(final_df.columns[5:]))

plot=st.sidebar.button('Plot Graph')

if plot:
    if selected_state=='Overall India':
        fig=px.scatter_map(final_df,lat='Latitude',lon='Longitude',size=primary, color=secondary,
                           color_continuous_scale='rainbow',
                           center={'lat': final_df['Latitude'].mean(),
                                   'lon': final_df['Longitude'].mean()},
                           map_style="carto-positron",
                           zoom=3.5,size_max=35,width=1200,height=700,hover_name='District')
        st.plotly_chart(fig,use_container_width=True)
    else:
        state_df=final_df[final_df['State']==selected_state]
        fig=px.scatter_map(state_df,lat='Latitude',lon='Longitude',size=primary, color=secondary,
                           color_continuous_scale='rainbow',
                           center={'lat': final_df[final_df['State']==selected_state]['Latitude'].mean(),
                                   'lon': final_df[final_df['State']==selected_state]['Longitude'].mean()},
                           map_style="carto-positron",
                           zoom=5,size_max=35,width=1200,height=700,hover_name='District')
        st.plotly_chart(fig,use_container_width=True)