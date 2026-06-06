import pandas as pd
import numpy as np
import os

def generate_data():
    if not os.path.exists('data'):
        os.makedirs('data')
    
    np.random.seed(42)
    n = 2000
    
    # All 7 days
    days_list = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    
    data = {
        'Hour': np.random.randint(0, 24, n),
        'Day': np.random.choice(days_list, n),
        'Weather': np.random.choice(['Clear', 'Rainy', 'Snowy'], n)
    }
    df = pd.DataFrame(data)
    
    def logic(row):
        working_days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
        
        # Rush Hour Logic
        if row['Hour'] in [7, 8, 9, 17, 18] and row['Day'] in working_days:
            return 'High'
        
        # Weather Logic
        if row['Weather'] in ['Rainy', 'Snowy']:
            return 'Medium'
        
        # Weekend Mid-day Logic
        if row['Day'] in ['Saturday', 'Sunday'] and 10 <= row['Hour'] <= 16:
            return 'Medium'
            
        return 'Low'
        
    df['Congestion'] = df.apply(logic, axis=1)
    df.to_csv('data/traffic_data.csv', index=False)
    return df

def preprocess_for_ai(df):
    day_map = {
        'Monday': 0, 'Tuesday': 1, 'Wednesday': 2, 'Thursday': 3, 
        'Friday': 4, 'Saturday': 5, 'Sunday': 6
    }
    
    weather_map = {'Clear': 0, 'Rainy': 1, 'Snowy': 2}
    target_map = {'Low': 0, 'Medium': 1, 'High': 2}
    
    processed_df = df.copy()
    processed_df['Day'] = processed_df['Day'].map(day_map)
    processed_df['Weather'] = processed_df['Weather'].map(weather_map)
    processed_df['Congestion'] = processed_df['Congestion'].map(target_map)
    
    # FIXED THE TYPO HERE:
    return processed_df, day_map, weather_map, target_map