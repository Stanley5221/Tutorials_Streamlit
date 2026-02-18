import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px

# Load data
df_reshaped = pd.read_csv('uk_population_reshaped.csv')

st.set_page_config(
    page_title="UK Population Dashboard",
    page_icon="🇬🇧",
    layout="wide",
    initial_sidebar_state="expanded")
alt.themes.enable("dark")

st.markdown("""
<style>
[data-testid="block-container"] {
    padding-left: 2rem;
    padding-right: 2rem;
    padding-top: 1rem;
    padding-bottom: 0rem;
    margin-bottom: -7rem;
}
[data-testid="stVerticalBlock"] {
    padding-left: 0rem;
    padding-right: 0rem;
}
[data-testid="stMetric"] {
    background-color: #393939;
    text-align: center;
    padding: 15px 0;
}
[data-testid="stMetricLabel"] {
  display: flex;
  justify-content: center;
  align-items: center;
}
[data-testid="stMetricDeltaIcon-Up"] {
    position: relative;
    left: 38%;
    -webkit-transform: translateX(-50%);
    -ms-transform: translateX(-50%);
    transform: translateX(-50%);
}
[data-testid="stMetricDeltaIcon-Down"] {
    position: relative;
    left: 38%;
    -webkit-transform: translateX(-50%);
    -ms-transform: translateX(-50%);
    transform: translateX(-50%);
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title('�🇧 UK Population Dashboard')
    
    year_list = list(df_reshaped.year.unique())[::-1]
    
    selected_year = st.selectbox('Select a year', year_list, index=len(year_list)-1)
    df_selected_year = df_reshaped[df_reshaped.year == selected_year]
    df_selected_year_sorted = df_selected_year.sort_values(by="population", ascending=False)
    color_theme_list = ['blues', 'cividis', 'greens', 'inferno', 'magma', 'plasma', 'reds', 'rainbow', 'turbo', 'viridis']
    selected_color_theme = st.selectbox('Select a color theme', color_theme_list)

def make_heatmap(input_df, input_y, input_x, input_color, input_color_theme):
    heatmap = alt.Chart(input_df).mark_rect().encode(
            y=alt.Y(f'{input_y}:O', axis=alt.Axis(title="Year", titleFontSize=18, titlePadding=15, titleFontWeight=900, labelAngle=0)),
            x=alt.X(f'{input_x}:O', axis=alt.Axis(title="", titleFontSize=18, titlePadding=15, titleFontWeight=900)),
            color=alt.Color(f'max({input_color}):Q',
                             legend=None,
                             scale=alt.Scale(scheme=input_color_theme)),
            stroke=alt.value('black'),
            strokeWidth=alt.value(0.25),
        ).properties(width=900
        ).configure_axis(
        labelFontSize=12,
        titleFontSize=12
        ) 
    # height=300
    return heatmap

def make_bar_chart(input_df, input_color_theme):
    chart = alt.Chart(input_df).mark_bar().encode(
        x=alt.X('states:O', axis=alt.Axis(labelAngle=45, title="Region")),
        y=alt.Y('population:Q', axis=alt.Axis(title="Population")),
        color=alt.Color('population:Q', scale=alt.Scale(scheme=input_color_theme), legend=None),
        tooltip=['states:N', 'population:Q']
    ).properties(
        width=700,
        height=350
    )
    return chart

def make_pie_chart(input_df, input_color_theme):
    chart = alt.Chart(input_df).mark_arc().encode(
        theta='population:Q',
        color=alt.Color('states:N', scale=alt.Scale(scheme=input_color_theme)),
        tooltip=['states:N', 'population:Q']
    ).properties(
        width=400,
        height=400
    )
    return chart

def make_line_chart(input_df, input_color_theme):
    chart = alt.Chart(input_df).mark_line(point=True).encode(
        x=alt.X('year:O', axis=alt.Axis(title="Year")),
        y=alt.Y('population:Q', axis=alt.Axis(title="Population")),
        color=alt.Color('states:N', scale=alt.Scale(scheme=input_color_theme)),
        tooltip=['states:N', 'year:N', 'population:Q']
    ).properties(
        width=900,
        height=400
    ).interactive()
    return chart

def make_area_chart(input_df, input_color_theme):
    chart = alt.Chart(input_df).mark_area(opacity=0.7).encode(
        x=alt.X('year:O', axis=alt.Axis(title="Year")),
        y=alt.Y('population:Q', axis=alt.Axis(title="Population")),
        color=alt.Color('states:N', scale=alt.Scale(scheme=input_color_theme)),
        tooltip=['states:N', 'year:N', 'population:Q']
    ).properties(
        width=900,
        height=350
    )
    return chart

def calculate_population_difference(input_df, input_year):
  selected_year_data = input_df[input_df['year'] == input_year].reset_index()
  previous_year_data = input_df[input_df['year'] == input_year - 1].reset_index()
  selected_year_data['population_difference'] = selected_year_data.population.sub(previous_year_data.population, fill_value=0)
  return pd.concat([selected_year_data.states, selected_year_data.id, selected_year_data.population, selected_year_data.population_difference], axis=1).sort_values(by="population_difference", ascending=False)

def make_donut(input_response, input_text, input_color):
  if input_color == 'blue':
      chart_color = ['#29b5e8', '#155F7A']
  if input_color == 'green':
      chart_color = ['#27AE60', '#12783D']
  if input_color == 'orange':
      chart_color = ['#F39C12', '#875A12']
  if input_color == 'red':
      chart_color = ['#E74C3C', '#781F16']
    
  source = pd.DataFrame({
      "Topic": ['', input_text],
      "% value": [100-input_response, input_response]
  })
  source_bg = pd.DataFrame({
      "Topic": ['', input_text],
      "% value": [100, 0]
  })
    
  plot = alt.Chart(source).mark_arc(innerRadius=45, cornerRadius=25).encode(
      theta="% value",
      color= alt.Color("Topic:N",
                      scale=alt.Scale(
                          #domain=['A', 'B'],
                          domain=[input_text, ''],
                          # range=['#29b5e8', '#155F7A']),  # 31333F
                          range=chart_color),
                      legend=None),
  ).properties(width=130, height=130)
    
  text = plot.mark_text(align='center', color="#29b5e8", font="Lato", fontSize=32, fontWeight=700, fontStyle="italic").encode(text=alt.value(f'{input_response} %'))
  plot_bg = alt.Chart(source_bg).mark_arc(innerRadius=45, cornerRadius=20).encode(
      theta="% value",
      color= alt.Color("Topic:N",
                      scale=alt.Scale(
                          # domain=['A', 'B'],
                          domain=[input_text, ''],
                          range=chart_color),  # 31333F
                      legend=None),
  ).properties(width=130, height=130)
  return plot_bg + plot + text

def format_number(num):
    if num > 1000000:
        if not num % 1000000:
            return f'{num // 1000000} M'
        return f'{round(num / 1000000, 1)} M'
    return f'{num // 1000} K'

col = st.columns((1.5, 4.5, 2), gap='medium')

with col[0]:
    st.markdown('#### Gains/Losses')
    df_population_difference_sorted = calculate_population_difference(df_reshaped, selected_year)
    if selected_year > 2010:
        first_state_name = df_population_difference_sorted.states.iloc[0]
        first_state_population = format_number(df_population_difference_sorted.population.iloc[0])
        first_state_delta = format_number(df_population_difference_sorted.population_difference.iloc[0])
    else:
        first_state_name = '-'
        first_state_population = '-'
        first_state_delta = ''
    st.metric(label=first_state_name, value=first_state_population, delta=first_state_delta)
    if selected_year > 2010:
        last_state_name = df_population_difference_sorted.states.iloc[-1]
        last_state_population = format_number(df_population_difference_sorted.population.iloc[-1])   
        last_state_delta = format_number(df_population_difference_sorted.population_difference.iloc[-1])   
    else:
        last_state_name = '-'
        last_state_population = '-'
        last_state_delta = ''
    st.metric(label=last_state_name, value=last_state_population, delta=last_state_delta)
    
    st.markdown('#### Regional Growth')
    if selected_year > 2010:
        # Filter regions with population difference > 50000
        df_greater_50000 = df_population_difference_sorted[df_population_difference_sorted.population_difference > 50000]
        df_less_50000 = df_population_difference_sorted[df_population_difference_sorted.population_difference < -50000]
        
        # % of Regions with population difference > 50000
        states_migration_greater = round((len(df_greater_50000)/df_population_difference_sorted.states.nunique())*100)
        states_migration_less = round((len(df_less_50000)/df_population_difference_sorted.states.nunique())*100)
        donut_chart_greater = make_donut(states_migration_greater, 'Growing Regions', 'green')
        donut_chart_less = make_donut(states_migration_less, 'Declining Regions', 'red')
    else:
        states_migration_greater = 0
        states_migration_less = 0
        donut_chart_greater = make_donut(states_migration_greater, 'Growing Regions', 'green')
        donut_chart_less = make_donut(states_migration_less, 'Declining Regions', 'red')
    migrations_col = st.columns((0.2, 1, 0.2))
    with migrations_col[1]:
        st.write('Growing')
        st.altair_chart(donut_chart_greater)
        st.write('Declining')
        st.altair_chart(donut_chart_less)

with col[1]:
    st.markdown('#### Population by Region')
    
    bar_chart = make_bar_chart(df_selected_year, selected_color_theme)
    st.altair_chart(bar_chart, use_container_width=True)
    
    heatmap = make_heatmap(df_reshaped, 'year', 'states', 'population', selected_color_theme)
    st.altair_chart(heatmap, use_container_width=True)

with col[2]:
    st.markdown('#### Top Regions')
    st.dataframe(df_selected_year_sorted,
                 column_order=("states", "population"),
                 hide_index=True,
                 use_container_width=True,
                 column_config={
                    "states": st.column_config.TextColumn(
                        "Region",
                    ),
                    "population": st.column_config.ProgressColumn(
                        "Population",
                        format="%f",
                        min_value=0,
                        max_value=max(df_selected_year_sorted.population),
                     )}
                 )

# New section: Additional Analytics
st.markdown('---')
st.markdown('### 📊 Comprehensive Analytics')

tabs = st.tabs(['Population Distribution', 'Trends', 'Area Trends', 'Year Comparison'])

with tabs[0]:
    col_pie = st.columns(2, gap='medium')
    with col_pie[0]:
        st.markdown('#### Population Distribution (Pie Chart)')
        pie_chart = make_pie_chart(df_selected_year, selected_color_theme)
        st.altair_chart(pie_chart, use_container_width=True)
    
    with col_pie[1]:
        st.markdown('#### Regional Statistics')
        total_pop = df_selected_year['population'].sum()
        avg_pop = df_selected_year['population'].mean()
        max_pop = df_selected_year['population'].max()
        min_pop = df_selected_year['population'].min()
        
        col_stats = st.columns(2)
        with col_stats[0]:
            st.metric(label="Total Population", value=format_number(total_pop))
            st.metric(label="Average Population", value=format_number(int(avg_pop)))
        with col_stats[1]:
            st.metric(label="Highest", value=format_number(max_pop))
            st.metric(label="Lowest", value=format_number(min_pop))

with tabs[1]:
    st.markdown('#### Population Trends Over Time')
    line_chart = make_line_chart(df_reshaped, selected_color_theme)
    st.altair_chart(line_chart, use_container_width=True)

with tabs[2]:
    st.markdown('#### Stacked Area Chart')
    area_chart = make_area_chart(df_reshaped, selected_color_theme)
    st.altair_chart(area_chart, use_container_width=True)

with tabs[3]:
    st.markdown('#### Year-over-Year Comparison')
    year_comparison = st.selectbox('Compare year with:', sorted(df_reshaped.year.unique())[-10:], index=1)
    
    df_comparison = pd.concat([
        df_reshaped[df_reshaped.year == selected_year].assign(Period='Selected Year'),
        df_reshaped[df_reshaped.year == year_comparison].assign(Period=f'{year_comparison}')
    ])
    
    comparison_chart = alt.Chart(df_comparison).mark_bar().encode(
        x='states:O',
        y='population:Q',
        color='Period:N',
        xOffset='Period:N',
        tooltip=['states:N', 'Period:N', 'population:Q']
    ).properties(
        width=900,
        height=400
    )
    st.altair_chart(comparison_chart, use_container_width=True)

# Footer with information
st.markdown('---')
with st.expander('ℹ️ About This Dashboard', expanded=False):
    st.markdown('''
    ### UK Population Dashboard
    
    A comprehensive dashboard showcasing population trends across UK regions from 2010 to 2019.
    
    **Features:**
    - **Bar Charts**: Population distribution by region
    - **Pie Charts**: Proportional population breakdown
    - **Line Charts**: Temporal trends for all regions
    - **Area Charts**: Stacked population growth visualization
    - **Heatmaps**: Year-by-region population matrix
    - **Donut Charts**: Growing vs declining regions
    - **Metrics**: Key statistics and comparisons
    - **Data Table**: Top regions by population
    - **Year Comparison**: Side-by-side comparison of different years
    
    **Regions Included:**
    North East, North West, Yorkshire, East Midlands, West Midlands, East of England, 
    London, South East, South West, Wales, Scotland, Northern Ireland
    
    **Data:** Generated UK regional population dataset (2010-2019)
    ''')