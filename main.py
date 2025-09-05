import medical_data_visualizer
from test_module import *

if __name__ == "__main__":
    # Run tests
    test_load_data()
    test_add_overweight_column()
    test_normalize_data()
    test_draw_cat_plot()
    test_draw_heat_map()
    print("All tests passed!")