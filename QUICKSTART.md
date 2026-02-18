# Quick Start Guide 🚀

Get the UK Population Dashboard up and running in 2 minutes!

## Installation (First Time Only)

```bash
# Install dependencies
pip install -r requirements.txt

# Generate data (optional - already done)
python generate_uk_data.py
```

## Run the Dashboard

```bash
streamlit run app.py
```

The dashboard will open automatically at `http://localhost:8501`

## Using the Dashboard

### 1. Select a Year
- Use the dropdown in the sidebar to pick any year from 2010-2019

### 2. Choose a Color Theme
- Pick from 10 color palettes: blues, greens, reds, viridis, etc.

### 3. Explore the Data

**Left Panel:**
- Quick metrics showing top growing and declining regions
- Donut charts showing growth percentage

**Center Panel:**
- Bar chart of all regions
- Heatmap showing trends over time

**Right Panel:**
- Ranked list of regions
- Progress bars by population

**Tabs Below:**
1. **Population Distribution** - Pie chart + statistics
2. **Trends** - Line chart over time
3. **Area Trends** - Stacked area visualization
4. **Year Comparison** - Compare two years side-by-side

## Key Features

✅ **8+ Chart Types** - Bar, Pie, Line, Area, Heatmap, Donut, Metrics, Tables
✅ **Interactive** - Filter by year, change colors, hover for details
✅ **12 UK Regions** - Complete coverage of England, Wales, Scotland, NI
✅ **10 Years of Data** - 2010-2019 population trends
✅ **Real-time Stats** - Dynamic calculations and comparisons

## Keyboard Shortcuts

- `R` - Rerun app
- `q` - Quit

## Stopping the App

Press `Ctrl+C` in the terminal

## Troubleshooting

**Q: Port 8501 already in use?**
```bash
streamlit run app.py --server.port 8502
```

**Q: Need to regenerate data?**
```bash
python generate_uk_data.py
```

**Q: Want to see help in the app?**
- Click the "About This Dashboard" expander at the bottom

---

That's it! Start exploring the data! 📊
