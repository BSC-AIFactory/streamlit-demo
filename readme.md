# Interactive Data Analysis

Interactive application built with Streamlit to explore a sample dataset using filters, key indicators, and visualizations.

## Features

- Interactive data filtering by group.
- Indicators for the number of observations, average age, and average income.
- Scatter plot of age versus income.
- Age distribution by group.
- Satisfaction box plot by group.
- Filtered data table and CSV download.

## Requirements

- Python 3.10 or later.
- `pip` to install dependencies.

The main dependencies are:

- Streamlit
- Pandas
- NumPy
- Plotly

## Installation

From the project root, create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment.

### macOS or Linux

```bash
source venv/bin/activate
```

### Windows (PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

With the virtual environment activated, start Streamlit:

```bash
streamlit run app.py
```

Open the address displayed in the terminal in your browser, usually:

[http://localhost:8501](http://localhost:8501)

## Usage

1. Use the **Select groups** selector in the sidebar to select one or more groups.
2. Review the automatically updated indicators and charts.
3. Inspect the corresponding records in the data table.
4. Click **Download filtered dataset** to download the filtered data as `dataset.csv`.

## Project Files

- `app.py`: Streamlit application implementation.
- `requirements.txt`: required dependencies.
- `readme.md`: project documentation.
