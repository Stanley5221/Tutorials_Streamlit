# UK Population Dashboard 🇬🇧

A comprehensive, interactive Streamlit dashboard that visualizes UK regional population data from 2010 to 2019.

## Overview

This project provides an in-depth analysis of population trends across 12 UK regions over a 10-year period. The dashboard features multiple visualization types including bar charts, pie charts, line charts, area charts, heatmaps, and more, allowing users to explore population dynamics interactively.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Data](#data)
- [Dashboard Components](#dashboard-components)
- [Requirements](#requirements)
- [File Descriptions](#file-descriptions)

## Features

### Visualization Types

1. **Bar Charts** - Compare population across regions for a selected year
2. **Pie Charts** - Show proportional population distribution
3. **Line Charts** - Track population trends for all regions over time
4. **Area Charts** - Visualize stacked population growth patterns
5. **Heatmaps** - Matrix view of population by year and region
6. **Donut Charts** - Display percentage of growing vs declining regions
7. **Data Tables** - Ranked list of regions with progress bars
8. **Comparison Charts** - Side-by-side year-to-year comparisons

### Interactive Features

- **Year Selector** - Choose any year from 2010 to 2019
- **Color Theme Selector** - 10 different color schemes (blues, greens, reds, viridis, etc.)
- **Tabbed Interface** - Organized sections for different analysis views
- **Metric Cards** - Quick statistics showing gains/losses and regional growth
- **Expandable Sections** - Detailed information and documentation

## Project Structure

```
tutorials/
├── README.md                          # This documentation file
├── app.py                             # Main Streamlit application
├── generate_uk_data.py                # Script to generate UK population data
├── uk_population_reshaped.csv         # Generated dataset (12 regions, 2010-2019)
└── us-population-2010-2019-reshaped.csv # Original US data (reference)
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project

```bash
cd c:\Users\stanl\OneDrive\Desktop\tutorials
```

### Step 2: Install Required Packages

```bash
pip install streamlit pandas altair plotly
```

Or install from a requirements file:

```bash
pip install -r requirements.txt
```

### Step 3: Generate the UK Population Data (Optional)

The dataset is already generated, but if you want to regenerate it:

```bash
python generate_uk_data.py
```

## Usage

### Running the Dashboard

```bash
streamlit run app.py
```

The app will start on `http://localhost:8501`

### Interacting with the Dashboard

1. **Select Year**: Use the sidebar dropdown to choose a year (2010-2019)
2. **Choose Color Theme**: Select from 10 different color palettes
3. **View Analytics**: Navigate through tabs to see different visualizations
4. **Compare Years**: Use the year comparison tool to see side-by-side data
5. **Explore Tables**: Scroll through region data and statistics

## Data

### Data Source

The dataset is generated programmatically based on realistic population growth patterns for UK regions.

### Regions Included

1. **North East** - NE
2. **North West** - NW
3. **Yorkshire** - YH
4. **East Midlands** - EM
5. **West Midlands** - WM
6. **East of England** - EE
7. **London** - LD
8. **South East** - SE
9. **South West** - SW
10. **Wales** - WL
11. **Scotland** - SC
12. **Northern Ireland** - NI

### Time Period

- **Start Year**: 2010
- **End Year**: 2019
- **Total Records**: 120 (12 regions × 10 years)

### Data Format

```csv
states,states_code,id,year,population
North East,NE,1,2010,2596636
North West,NW,2,2010,7033000
...
```

## Dashboard Components

### 1. Left Panel - Key Metrics
- **Gains/Losses**: Top growing and declining regions
- **Regional Growth**: Percentage of growing vs declining regions (donut charts)

### 2. Center Panel - Main Visualizations
- **Population by Region**: Bar chart showing current year distribution
- **Heatmap**: Year-by-region population matrix

### 3. Right Panel - Rankings
- **Top Regions**: Ranked list of regions with progress bars
- **About**: Project information and documentation

### 4. Analytics Section - Tabbed Interface

#### Tab 1: Population Distribution
- Pie chart of population proportions
- Regional statistics (total, average, highest, lowest)

#### Tab 2: Trends
- Line chart showing population trends for all regions over time
- Interactive - hover for details

#### Tab 3: Area Trends
- Stacked area chart visualizing cumulative population growth
- Shows relative contribution of each region

#### Tab 4: Year Comparison
- Select two years to compare
- Side-by-side bar chart showing differences

## Requirements

### Python Packages

```
streamlit>=1.28.0
pandas>=1.5.0
altair>=5.0.0
plotly>=5.0.0
numpy>=1.24.0
```

### System Requirements

- Minimum 2 GB RAM
- Modern web browser (Chrome, Firefox, Safari, Edge)
- Internet connection (for loading fonts and icons)

## File Descriptions

### app.py

Main Streamlit application file containing:

- **Imports**: Streamlit, pandas, Altair, Plotly
- **Configuration**: Page setup and styling
- **Utility Functions**:
  - `make_heatmap()` - Creates year-by-region heatmaps
  - `make_bar_chart()` - Generates bar charts
  - `make_pie_chart()` - Creates pie charts
  - `make_line_chart()` - Builds line charts for trends
  - `make_area_chart()` - Generates stacked area charts
  - `calculate_population_difference()` - Computes year-over-year changes
  - `make_donut()` - Creates donut/ring charts
  - `format_number()` - Formats large numbers (M for millions, K for thousands)

- **Main Layout**:
  - Sidebar with year and color selection
  - Three-column layout (metrics, visualizations, rankings)
  - Tabbed analytics section
  - Footer with documentation

### generate_uk_data.py

Data generation script that:
- Defines 12 UK regions with baseline 2010 populations
- Generates realistic population data for 2010-2019
- Applies growth rates (0.3-0.8% annually)
- Exports to CSV format

### uk_population_reshaped.csv

Generated dataset containing:
- 120 records (12 regions × 10 years)
- Columns: states, states_code, id, year, population
- Used directly by the dashboard

## Customization

### Change Color Themes

Modify the `color_theme_list` in the sidebar:

```python
color_theme_list = ['blues', 'cividis', 'greens', 'inferno', 'magma', 
                    'plasma', 'reds', 'rainbow', 'turbo', 'viridis']
```

Available Altair themes: viridis, plasma, inferno, magma, cividis, etc.

### Modify Chart Dimensions

Adjust width and height in chart functions:

```python
.properties(
    width=700,
    height=350
)
```

### Update Region Data

Edit `generate_uk_data.py` to modify:
- Region names and codes
- Baseline population (2010)
- Growth rate ranges
- Year range

Then run: `python generate_uk_data.py`

## Performance

- **Load Time**: < 1 second (initial load)
- **Interaction Response**: Instantaneous
- **Data Size**: ~12 KB (minimal)
- **Browser Support**: All modern browsers

## Troubleshooting

### Error: "FileNotFoundError: uk_population_reshaped.csv not found"

**Solution**: Run `python generate_uk_data.py` to generate the dataset

### Error: "Module not found: streamlit"

**Solution**: Install requirements with `pip install -r requirements.txt`

### Dashboard not loading

**Solution**: 
- Check if Streamlit is running: `streamlit run app.py`
- Ensure you're accessing `http://localhost:8501`
- Clear browser cache and refresh

### Charts not displaying

**Solution**:
- Ensure Altair data is properly formatted
- Check browser console for JavaScript errors
- Try a different browser

## Future Enhancements

- [ ] Add real data from ONS (Office for National Statistics)
- [ ] Include population density visualizations
- [ ] Add demographic breakdowns (age, gender)
- [ ] Implement forecast models
- [ ] Add export functionality (PDF, Excel)
- [ ] Include historical data (1900+)
- [ ] Add regional comparisons with EU countries
- [ ] Implement drill-down capabilities

## Contributing

To contribute improvements:

1. Test changes locally with `streamlit run app.py`
2. Ensure all visualizations render correctly
3. Update documentation if adding features
4. Commit with clear messages

## License

This project is open source and available for educational and commercial use.

## Author

Created: February 2026

## Support & Feedback

For issues or suggestions, please refer to the "About This Dashboard" section in the app for detailed information about features and usage.

---

**Happy Exploring! 📊**
