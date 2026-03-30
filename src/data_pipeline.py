import pandas as pd

def load_data(path):
    df = pd.read_csv(path)
    return df

def clean_data(df):
    df = df.dropna()
    df['signal_strength'] = df['signal_strength'].astype(float)
    return df