def add_features(df):
    df['signal_normalized'] = (df['signal_strength'] - df['signal_strength'].mean()) / df['signal_strength'].std()
    return df