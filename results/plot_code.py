# import statements
import os
import warnings
import pandas as pd
import numpy as np
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
from plotly.subplots import make_subplots
from IPython.display import IFrame
from scipy.stats import pearsonr, ttest_ind, spearmanr
import statsmodels.formula.api as smf
from sklearn.linear_model import LinearRegression

warnings.filterwarnings('ignore') # ignore warnings for cleaner output

# Load cleaned dataframe from data/02-processed
df = pd.read_csv('../data/02-processed/cleaned.csv');

time_periods = ['1 Year Median Earnings', '4 Year Median Earnings', '5 Year Median Earnings']
period_labels = ['1 Year', '4 Year', '5 Year']

# Scatterplot: Admission Rate vs Earnings with trendline
fig = px.scatter(
    df,
    x='Admission Rate',
    y='5 Year Median Earnings',
    color='Major Category',
    size='Number of Programs',  # Bubble size shows institutional breadth
    hover_data=['Institution', 'Stem or Non-Stem'],
    title='Institutional Selectivity vs 5-Year Earnings',
    labels={
        'Admission Rate': 'Admission Rate (Higher = Less Selective)',
        '5 Year Median Earnings': '5 Year Median Earnings ($)'
    },
    trendline='ols'  # Add regression line
)

fig.update_layout(
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=600
)

fig.update_xaxes(gridcolor='lightgray')
fig.update_yaxes(gridcolor='lightgray')

#========================================================================

# Calculate correlations for selectivity vs earnings by major category
correlations_selectivity = []

for major in df['Major Category'].unique():
    major_data = df[df['Major Category'] == major]
    
    for period in time_periods:
        if len(major_data) > 10:  # Only calculate if sufficient data
            corr, _ = pearsonr(major_data['Admission Rate'].dropna(), 
                             major_data[period].dropna())
            correlations_selectivity.append({
                'Major': major,
                'Period': period.split()[0],
                'Correlation': corr
            })

corr_df_select = pd.DataFrame(correlations_selectivity)

# Create grouped bar chart
fig = px.bar(
    corr_df_select,
    x='Major',
    y='Correlation',
    color='Period',
    barmode='group',
    title="Correlation: Admission Rate vs Earnings by Major (Over Time)",
    labels={'Correlation': 'Pearson Correlation Coefficient'},
    color_discrete_sequence=['#E63946', '#F77F00', '#06A77D']
)

fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)

fig.update_layout(
    xaxis_tickangle=-45,
    height=500,
    yaxis_range=[-0.6, 0.3],
    plot_bgcolor='white',
    paper_bgcolor='white'
)
fig.update_yaxes(gridcolor='lightgray')

#========================================================================

# Calculate correlations for breadth vs earnings by major category
correlations_breadth = []

for major in df['Major Category'].unique():
    major_data = df[df['Major Category'] == major]
    
    for period in time_periods:
        if len(major_data) > 10:
            corr, _ = pearsonr(major_data['Number of Programs'].dropna(), 
                             major_data[period].dropna())
            correlations_breadth.append({
                'Major': major,
                'Period': period.split()[0],
                'Correlation': corr
            })

corr_df_breadth = pd.DataFrame(correlations_breadth)

# Create grouped bar chart
fig = px.bar(
    corr_df_breadth,
    x='Major',
    y='Correlation',
    color='Period',
    barmode='group',
    title="Correlation: Number of Programs vs Earnings by Major (Over Time)",
    labels={'Correlation': 'Pearson Correlation Coefficient'},
    color_discrete_sequence=['#E63946', '#F77F00', '#06A77D']
)

fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)

fig.update_layout(
    xaxis_tickangle=-45,
    height=500,
    yaxis_range=[-0.2, 0.6],
    plot_bgcolor='white',
    paper_bgcolor='white'
)
fig.update_yaxes(gridcolor='lightgray')

#===========================================================================

# Create box plots by major category - clearer than violin plots for comparison
major_categories = sorted(df['Major Category'].unique())

# Define unique color for each major category
color_palette = px.colors.qualitative.Plotly  # or use .Set3, .Pastel, etc.
color_map = {major: color_palette[i % len(color_palette)] 
             for i, major in enumerate(major_categories)}

# Create subplots
fig = make_subplots(
    rows=1, cols=3,
    subplot_titles=('1 Year Post-Graduation', '4 Years Post-Graduation', '5 Years Post-Graduation'),
    horizontal_spacing=0.08
)

for i, period in enumerate(time_periods, 1):
    for major in major_categories:
        data = df[df['Major Category'] == major][period].dropna()
        
        fig.add_trace(
            go.Box(
                y=data,
                x=[major] * len(data),
                name=major,
                legendgroup=major,
                marker_color=color_map[major],
                showlegend=(i == 1),  # Only show legend for first subplot
                boxmean='sd'
            ),
            row=1, col=i
        )

fig.update_layout(
    title_text="Earnings Distribution by Major Category Over Time",
    height=600,
    showlegend=True,
    plot_bgcolor='white',
    paper_bgcolor='white'
)

# Update all y-axes with white background
fig.update_yaxes(
    title_text="Median Earnings ($)", 
    range=[0, 160000], 
    gridcolor='lightgray',
    row=1, col=1
)
fig.update_yaxes(range=[0, 160000], gridcolor='lightgray', row=1, col=2)
fig.update_yaxes(range=[0, 160000], gridcolor='lightgray', row=1, col=3)

# Update x-axes with white background
fig.update_xaxes(tickangle=-45, gridcolor='lightgray')

#============================================================================

# Earning Distributions STEM vs Non STEM
fig = make_subplots(
    rows=1, cols=3,
    subplot_titles=period_labels,
    horizontal_spacing=0.08
)

colors = {'STEM': '#2E86AB', 'Non-STEM': '#A23B72'}

for i, (period, label) in enumerate(zip(time_periods, period_labels), 1):
    for category in ['STEM', 'Non-STEM']:
        data = df[df['Stem or Non-Stem'] == category][period]
        
        fig.add_trace(
            go.Box(
                y=data,
                name=category,
                marker_color=colors[category],
                boxmean='sd',
                showlegend=(i == 1)  # Only show legend for first subplot
            ),
            row=1, col=i
        )

fig.update_layout(
    title_text="Post-Graduation Earnings: STEM vs Non-STEM Comparison",
    height=500,
    showlegend=True,
    boxmode='group',
    plot_bgcolor='white',
    paper_bgcolor='white'
)

fig.update_yaxes(title_text="Median Earnings ($)", row=1, col=1)
fig.update_yaxes(range=[0, 160000],
    gridcolor='lightgray',)

#===========================================================================================

# 3D Scatterplot: Selectivity, Breadth, and Earnings with toggleable correlation planes
# Prepare data for regression planes
X = df[['Admission Rate', 'Number of Programs']].values
y = df['5 Year Median Earnings'].values

# Fit linear regression model (Overall)
model = LinearRegression()
model.fit(X, y)

# Create mesh grid for the plane
admission_range = np.linspace(df['Admission Rate'].min(), df['Admission Rate'].max(), 20)
programs_range = np.linspace(df['Number of Programs'].min(), df['Number of Programs'].max(), 20)
admission_mesh, programs_mesh = np.meshgrid(admission_range, programs_range)

# Predict earnings on the mesh (Overall)
earnings_mesh = model.predict(np.c_[admission_mesh.ravel(), programs_mesh.ravel()])
earnings_mesh = earnings_mesh.reshape(admission_mesh.shape)

# STEM-only regression plane
stem_data = df[df['Stem or Non-Stem'] == 'STEM']
X_stem = stem_data[['Admission Rate', 'Number of Programs']].values
y_stem = stem_data['5 Year Median Earnings'].values
model_stem = LinearRegression()
model_stem.fit(X_stem, y_stem)
earnings_mesh_stem = model_stem.predict(np.c_[admission_mesh.ravel(), programs_mesh.ravel()])
earnings_mesh_stem = earnings_mesh_stem.reshape(admission_mesh.shape)

# Non-STEM regression plane
nonstem_data = df[df['Stem or Non-Stem'] == 'Non-STEM']
X_nonstem = nonstem_data[['Admission Rate', 'Number of Programs']].values
y_nonstem = nonstem_data['5 Year Median Earnings'].values
model_nonstem = LinearRegression()
model_nonstem.fit(X_nonstem, y_nonstem)
earnings_mesh_nonstem = model_nonstem.predict(np.c_[admission_mesh.ravel(), programs_mesh.ravel()])
earnings_mesh_nonstem = earnings_mesh_nonstem.reshape(admission_mesh.shape)

# Create the figure
major_categories = sorted(df['Major Category'].unique())
color_palette = (px.colors.qualitative.Plotly + 
                 px.colors.qualitative.Pastel +
                 px.colors.qualitative.Set2)
color_map = {major: color_palette[i % len(color_palette)] 
             for i, major in enumerate(major_categories)}

fig = go.Figure()

# Add scatter points for each major category
for major in major_categories:
    major_data = df[df['Major Category'] == major]
    
    fig.add_trace(
        go.Scatter3d(
            x=major_data['Admission Rate'],
            y=major_data['Number of Programs'],
            z=major_data['5 Year Median Earnings'],
            mode='markers',
            name=major,
            marker=dict(
                size=5,
                color=color_map[major],
                opacity=0.7,
                line=dict(width=0.5, color='white')
            ),
            legendgroup='majors',
            hovertemplate=(
                '<b>%{customdata[0]}</b><br>' +
                'Major: ' + major + '<br>' +
                'Admission Rate: %{x:.2%}<br>' +
                'Programs: %{y:.0f}<br>' +
                'Earnings: $%{z:,.0f}<br>' +
                '<extra></extra>'
            ),
            customdata=major_data[['Institution']].values
        )
    )

# Count how many scatter traces we have (for indexing purposes)
num_scatter_traces = len(major_categories)

# Add all three regression planes (all will exist, but visibility controlled by buttons)
# Overall plane
fig.add_trace(
    go.Surface(
        x=admission_mesh,
        y=programs_mesh,
        z=earnings_mesh,
        name='Overall Regression',
        colorscale='Blues',
        opacity=0.3,
        showscale=False,
        hovertemplate='Predicted: $%{z:,.0f}<extra></extra>',
        visible=False  # Start hidden
    )
)

# STEM plane
fig.add_trace(
    go.Surface(
        x=admission_mesh,
        y=programs_mesh,
        z=earnings_mesh_stem,
        name='STEM Regression',
        colorscale='Teal',
        opacity=0.3,
        showscale=False,
        hovertemplate='STEM Predicted: $%{z:,.0f}<extra></extra>',
        visible=False
    )
)

# Non-STEM plane
fig.add_trace(
    go.Surface(
        x=admission_mesh,
        y=programs_mesh,
        z=earnings_mesh_nonstem,
        name='Non-STEM Regression',
        colorscale='Reds',
        opacity=0.3,
        showscale=False,
        hovertemplate='Non-STEM Predicted: $%{z:,.0f}<extra></extra>',
        visible=False
    )
)

# Create buttons to toggle planes
buttons = [
    dict(
        label="No Planes",
        method="update",
        args=[{"visible": [True] * num_scatter_traces + [False, False, False]}]
    ),
    dict(
        label="Overall Regression",
        method="update",
        args=[{"visible": [True] * num_scatter_traces + [True, False, False]}]
    ),
    dict(
        label="STEM Regression",
        method="update",
        args=[{"visible": [True] * num_scatter_traces + [False, True, False]}]
    ),
    dict(
        label="Non-STEM Regression",
        method="update",
        args=[{"visible": [True] * num_scatter_traces + [False, False, True]}]
    ),
    dict(
        label="All Planes",
        method="update",
        args=[{"visible": [True] * num_scatter_traces + [True, True, True]}]
    )
]

# Update layout with buttons positioned vertically
fig.update_layout(
    title='3D Analysis: Selectivity, Breadth, and Earnings',
    scene=dict(
        bgcolor='white',
        xaxis=dict(
            title='Admission Rate (Higher = Less Selective)',
            gridcolor='lightgray',
            backgroundcolor='white'
        ),
        yaxis=dict(
            title='Number of Programs',
            gridcolor='lightgray',
            backgroundcolor='white'
        ),
        zaxis=dict(
            title='5 Year Median Earnings ($)',
            gridcolor='lightgray',
            backgroundcolor='white'
        ),
        camera=dict(
            eye=dict(x=1.5, y=1.5, z=1.3)
        )
    ),
    paper_bgcolor='white',
    height=800,
    updatemenus=[
        dict(
            type="buttons",
            direction="down", 
            buttons=buttons,
            pad={"r": 10, "t": 10},
            showactive=True,
            x=0.01,  # Align with legend
            xanchor="left",
            y=0.65,  # Position below the legend
            yanchor="top",
            bgcolor='rgba(255,255,255,0.9)',
            bordercolor='gray',
            borderwidth=1
        )
    ],
    legend=dict(
        yanchor="top",
        y=0.99,
        xanchor="left",
        x=0.01,
        bgcolor='rgba(255,255,255,0.8)'
    )
)