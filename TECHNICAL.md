# Technical Documentation

## Architecture Overview

The UK Population Dashboard is built on a three-tier architecture:

```
┌─────────────────────────────────────────────┐
│       Streamlit Web Interface (UI)          │
│  - User interactions                        │
│  - Session management                       │
│  - Widget rendering                         │
└────────────────────┬────────────────────────┘
                     │
┌────────────────────▼────────────────────────┐
│   Data Processing & Visualization Layer     │
│  - Pandas (data manipulation)               │
│  - Altair (declarative visualization)       │
│  - Plotly (interactive charts)              │
└────────────────────┬────────────────────────┘
                     │
┌────────────────────▼────────────────────────┐
│         Data Layer                          │
│  - CSV file (uk_population_reshaped.csv)    │
│  - In-memory DataFrame                      │
└─────────────────────────────────────────────┘
```

## Code Structure

### 1. Imports and Configuration

```python
import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px
```

**Purpose**: Load required libraries for web framework, data manipulation, and visualization.

### 2. Page Configuration

```python
st.set_page_config(
    page_title="UK Population Dashboard",
    page_icon="🇬🇧",
    layout="wide",
    initial_sidebar_state="expanded"
)
```

**Configuration Details**:
- `page_title`: Browser tab title
- `page_icon`: Emoji/icon in browser tab
- `layout="wide"`: Uses full width of browser
- `initial_sidebar_state="expanded"`: Sidebar visible by default

### 3. Custom Styling

CSS styling applied via `st.markdown()` with `unsafe_allow_html=True`:

```python
[data-testid="block-container"] {
    padding-left: 2rem;
    padding-right: 2rem;
}
```

**Purpose**: Fine-tune padding and spacing for professional appearance.

## Function Reference

### Chart Creation Functions

#### `make_heatmap(input_df, input_y, input_x, input_color, input_color_theme)`

**Parameters**:
- `input_df`: DataFrame with year, states, population
- `input_y`: Y-axis column (year)
- `input_x`: X-axis column (states)
- `input_color`: Column to color by (population)
- `input_color_theme`: theme name (viridis, plasma, etc.)

**Returns**: Altair Chart object

**Use Case**: Visualize population density across regions over time

#### `make_bar_chart(input_df, input_color_theme)`

**Parameters**:
- `input_df`: DataFrame for current year
- `input_color_theme`: Color scheme

**Returns**: Altair Chart object

**Use Case**: Compare population across regions

#### `make_pie_chart(input_df, input_color_theme)`

**Parameters**:
- `input_df`: DataFrame for selected year
- `input_color_theme`: Color scheme

**Returns**: Altair Chart object

**Use Case**: Show proportional population distribution

#### `make_line_chart(input_df, input_color_theme)`

**Parameters**:
- `input_df`: Full DataFrame (all years)
- `input_color_theme`: Color scheme

**Returns**: Altair Chart object (interactive)

**Use Case**: Track trends for each region over time

#### `make_area_chart(input_df, input_color_theme)`

**Parameters**:
- `input_df`: Full DataFrame
- `input_color_theme`: Color scheme

**Returns**: Altair Chart object

**Use Case**: Show cumulative population growth by region

#### `calculate_population_difference(input_df, input_year)`

**Parameters**:
- `input_df`: Full DataFrame
- `input_year`: Selected year

**Returns**: DataFrame with population differences

**Logic**:
```python
current_year_pop - previous_year_pop = population_difference
```

**Use Case**: Identify fastest growing/declining regions

#### `make_donut(input_response, input_text, input_color)`

**Parameters**:
- `input_response`: Percentage value (0-100)
- `input_text`: Label text
- `input_color`: Color scheme ('blue', 'green', 'orange', 'red')

**Returns**: Layered Altair Chart (background + ring + text)

**Use Case**: Display percentages in ring/donut format

#### `format_number(num)`

**Parameters**:
- `num`: Integer number to format

**Returns**: Formatted string

**Logic**:
- > 1,000,000 → Display as "X.X M" (millions)
- > 1,000 → Display as "X K" (thousands)

**Use Case**: Make large numbers human-readable

## Data Flow

### 1. Data Loading

```python
df_reshaped = pd.read_csv('uk_population_reshaped.csv')
```

**Columns Loaded**:
- `states`: Region name (string)
- `states_code`: 2-letter code (string)
- `id`: Unique region ID (int)
- `year`: Year of data (int)
- `population`: Population count (int)

### 2. Data Filtering

```python
year_list = list(df_reshaped.year.unique())[::-1]
selected_year = st.selectbox('Select a year', year_list)
df_selected_year = df_reshaped[df_reshaped.year == selected_year]
```

**Process**:
1. Extract unique years
2. Reverse order (newest first)
3. User selects from dropdown
4. Filter DataFrame to selected year

### 3. Data Transformation

```python
df_selected_year_sorted = df_selected_year.sort_values(by="population", ascending=False)
```

**Purpose**: Sort regions by population for ranking display

### 4. Data Aggregation

```python
total_pop = df_selected_year['population'].sum()
avg_pop = df_selected_year['population'].mean()
```

**Purpose**: Calculate summary statistics for metrics

## Performance Optimization

### 1. Data Caching

```python
@st.cache_data
def load_data():
    return pd.read_csv('uk_population_reshaped.csv')
```

*Note*: Not used in current version but recommended for large datasets

### 2. Vectorized Operations

All calculations use pandas vectorized operations (`.sum()`, `.mean()`) rather than Python loops.

### 3. Lazy Rendering

Charts only rendered when tab is selected, reducing initial load time.

## Altair vs Plotly

### Altair (Used for Most Charts)

**Advantages**:
- Declarative syntax (easier to understand)
- Lightweight JSON output
- Built-in interactivity
- Better performance for web

**Disadvantages**:
- Limited 3D capabilities
- No geographic maps (basic)

**Used For**:
- Bar charts
- Line charts
- Pie charts
- Area charts
- Heatmaps
- Donut charts

### Plotly

**Advantages**:
- Geographic mapping
- 3D visualization
- More interactive controls

**Disadvantages**:
- Heavier library
- More verbose syntax

**Used For**:
- None currently (replaced with Altair bar chart)

## Session State

Streamlit manages session state automatically:

```python
st.session_state  # Dictionary persisting across reruns
```

**Values Managed**:
- `selected_year`: User's year selection
- `selected_color_theme`: User's color choice

**Behavior**: Automatically saved when user changes dropdowns

## Interactive Elements

### Selectbox (Year Selection)

```python
selected_year = st.selectbox('Select a year', year_list, index=len(year_list)-1)
```

**Features**:
- Dropdown menu
- `index` parameter sets default (last year by default)
- Triggered update on change

### Selectbox (Color Theme)

```python
selected_color_theme = st.selectbox('Select a color theme', color_theme_list)
```

### Tabs

```python
tabs = st.tabs(['Tab1', 'Tab2', 'Tab3', 'Tab4'])
with tabs[0]:
    # Content for Tab 1
```

### Expandable Sections

```python
with st.expander('About', expanded=False):
    st.markdown('Content here')
```

**Parameters**:
- `expanded=False`: Collapsed by default

## Data Validation

### Input Validation

```python
if selected_year > 2010:
    # Perform calculation requiring previous year
else:
    # Default values (2010 has no previous year)
```

**Purpose**: Handle edge cases (first year has no YoY change)

### Error Handling

Current version doesn't include explicit error handling but should add:

```python
try:
    df_reshaped = pd.read_csv('uk_population_reshaped.csv')
except FileNotFoundError:
    st.error("Data file not found. Please run generate_uk_data.py")
```

## Scalability Considerations

### Current Limitations

- **Data Size**: 120 rows (not an issue)
- **Update Frequency**: Manual (CSV file)
- **Concurrent Users**: Limited (depends on server)
- **Real-time Data**: Not supported (static CSV)

### Scaling Options

1. **Database Integration**
   - Replace CSV with SQL database
   - Real-time data updates

2. **API Integration**
   - Connect to ONS (Office for National Statistics) API
   - Automatic data refresh

3. **Cloud Deployment**
   - Deploy on Streamlit Cloud, AWS, or Google Cloud
   - Share with team/public

4. **Caching Layer**
   - Add Redis cache for computed values
   - Reduce processing time

## Color Themes Reference

Altair provides these schemes:

```
'accent', 'category10', 'category20', 'category20b', 'category20c',
'dark2', 'paired', 'pastel1', 'pastel2', 'set1', 'set2', 'set3',
'tableau10', 'tableau20',

'blues', 'greens', 'greys', 'oranges', 'purples', 'reds',
'turbo', 'viridis', 'inferno', 'magma', 'plasma',
'cividis', 'rainbow'
```

**Continuous Scales**: blues, greens, reds, viridis, plasma, etc.
**Categorical Scales**: category10, set1, paired, etc.

## Dependencies Breakdown

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | ≥1.28.0 | Web framework |
| pandas | ≥1.5.0 | Data manipulation |
| altair | ≥5.0.0 | Visualization |
| plotly | ≥5.0.0 | Interactive charts |
| numpy | ≥1.24.0 | Numerical operations |

## File I/O Operations

### Reading Data

```python
df_reshaped = pd.read_csv('uk_population_reshaped.csv')
```

**Performance**: ~10ms for 120 rows

### Writing Data (in generate_uk_data.py)

```python
df.to_csv('uk_population_reshaped.csv', index=True)
```

## Browser Requirements

- **Memory**: 50-100 MB for dashboard
- **Network**: < 1 MB initial load
- **JavaScript**: Required (Altair charts)
- **Cookies**: Not required
- **Local Storage**: Optional (browser cache)

## Development Tips

### Adding a New Chart Function

```python
def make_new_chart(input_df, input_color_theme):
    chart = alt.Chart(input_df).mark_TYPE().encode(
        x='column:type',
        y='column:type',
        color=alt.Color('column:N', scale=alt.Scale(scheme=input_color_theme))
    ).properties(width=700, height=400)
    return chart
```

### Adding a New Metric

```python
new_metric = df_selected_year['population'].max()
st.metric(label="Maximum Population", value=format_number(new_metric))
```

### Adding a New Filter

```python
selected_region = st.selectbox('Select Region', df_reshaped['states'].unique())
df_filtered = df_reshaped[df_reshaped['states'] == selected_region]
```

## Debugging

### Enable Debug Mode

```bash
streamlit run app.py --logger.level=debug
```

### Common Issues & Fixes

| Issue | Cause | Solution |
|-------|-------|----------|
| Blank chart | Data empty | Check DataFrame filtering |
| Slow render | Large data | Add caching |
| Theme not applied | Invalid theme name | Use valid Altair scheme |
| Layout broken | Container overflow | Reduce columns/width |

---

**For questions or contributions, refer to README.md**
