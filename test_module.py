import unittest
import pandas as pd
import matplotlib.pyplot as plt
from medical_data_visualizer import *

class TestMedicalDataVisualizer(unittest.TestCase):
    
    def test_load_data(self):
        df = load_data()
        self.assertIsInstance(df, pd.DataFrame)
        self.assertTrue(len(df) > 0)
        self.assertIn('age', df.columns)
        self.assertIn('height', df.columns)
        self.assertIn('weight', df.columns)
    
    def test_add_overweight_column(self):
        df = load_data()
        df = add_overweight_column(df)
        self.assertIn('overweight', df.columns)
        self.assertTrue(df['overweight'].dtype in [int, bool])
        self.assertTrue(df['overweight'].max() <= 1)
        self.assertTrue(df['overweight'].min() >= 0)
    
    def test_normalize_data(self):
        df = load_data()
        df = normalize_data(df)
        self.assertTrue(df['cholesterol'].dtype in [int, bool])
        self.assertTrue(df['gluc'].dtype in [int, bool])
        self.assertTrue(df['cholesterol'].max() <= 1)
        self.assertTrue(df['gluc'].max() <= 1)
    
    def test_draw_cat_plot(self):
        fig = draw_cat_plot()
        self.assertIsInstance(fig, plt.Figure)
    
    def test_draw_heat_map(self):
        fig = draw_heat_map()
        self.assertIsInstance(fig, plt.Figure)

if __name__ == "__main__":
    unittest.main()