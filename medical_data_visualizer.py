import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Import the data from medical_examination.csv and assign it to the df variable.
def load_data():
    df = pd.read_csv('medical_examination.csv')
    return df

# Add an overweight column to the data
def add_overweight_column(df):
    # Calculate BMI: weight (kg) / (height (m))^2
    df['bmi'] = df['weight'] / ((df['height'] / 100) ** 2)
    # If BMI > 25 then overweight (1), else not overweight (0)
    df['overweight'] = (df['bmi'] > 25).astype(int)
    df.drop('bmi', axis=1, inplace=True)
    return df

# Normalize the data: 0 always good, 1 always bad
def normalize_data(df):
    # For cholesterol: 1 = good (0), >1 = bad (1)
    df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
    # For glucose: 1 = good (0), >1 = bad (1)
    df['gluc'] = (df['gluc'] > 1).astype(int)
    return df

# Draw Categorical Plot
def draw_cat_plot():
    # Load and preprocess data
    df = load_data()
    df = add_overweight_column(df)
    df = normalize_data(df)
    
    # Create DataFrame for cat plot using specified columns
    df_cat = pd.melt(df, id_vars=['cardio'], 
                     value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])
    
    # Group and reformat the data to split by 'cardio'
    df_cat['total'] = 1
    df_cat = df_cat.groupby(['cardio', 'variable', 'value'], as_index=False).count()
    
    # Draw the catplot with 'sns.catplot()'
    fig = sns.catplot(
        x='variable', 
        y='total', 
        hue='value', 
        col='cardio', 
        data=df_cat, 
        kind='bar'
    ).fig
    
    # Do not modify the next two lines
    fig.savefig('catplot.png')
    return fig

# Draw Heat Map
def draw_heat_map():
    # Load the data
    df = load_data()
    
    # Clean the data
    # Diastolic pressure is higher than systolic
    df_heat = df[df['ap_lo'] <= df['ap_hi']]
    
    # Height is less than the 2.5th percentile
    height_lower = df_heat['height'].quantile(0.025)
    df_heat = df_heat[df_heat['height'] >= height_lower]
    
    # Height is higher than the 97.5th percentile
    height_upper = df_heat['height'].quantile(0.975)
    df_heat = df_heat[df_heat['height'] <= height_upper]
    
    # Weight is less than the 2.5th percentile
    weight_lower = df_heat['weight'].quantile(0.025)
    df_heat = df_heat[df_heat['weight'] >= weight_lower]
    
    # Weight is higher than the 97.5th percentile
    weight_upper = df_heat['weight'].quantile(0.975)
    df_heat = df_heat[df_heat['weight'] <= weight_upper]
    
    # Calculate the correlation matrix
    corr = df_heat.corr()
    
    # Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))
    
    # Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 9))
    
    # Draw the heatmap with 'sns.heatmap()'
    sns.heatmap(
        corr, 
        mask=mask, 
        annot=True, 
        fmt='.1f', 
        center=0, 
        square=True, 
        linewidths=.5, 
        cbar_kws={"shrink": .5}
    )
    
    # Do not modify the next two lines
    fig.savefig('heatmap.png')
    return fig

# Test the functions
if __name__ == "__main__":
    # Test data loading and preprocessing
    df = load_data()
    print("Original data shape:", df.shape)
    print("First 5 rows:")
    print(df.head())
    
    df = add_overweight_column(df)
    print("\nAfter adding overweight column:")
    print(df[['height', 'weight', 'overweight']].head())
    
    df = normalize_data(df)
    print("\nAfter normalizing data:")
    print(df[['cholesterol', 'gluc']].head())
    
    # Generate plots
    print("\nGenerating categorical plot...")
    cat_fig = draw_cat_plot()
    print("Categorical plot saved as 'catplot.png'")
    
    print("\nGenerating heat map...")
    heat_fig = draw_heat_map()
    print("Heat map saved as 'heatmap.png'")