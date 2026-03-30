from sklearn.neighbors import KNeighborsRegressor

def train_model(df):
    X = df[['signal_strength']]
    y = df[['x', 'y']]
    
    model = KNeighborsRegressor(n_neighbors=2)
    model.fit(X, y)
    
    return model

def predict(model, signal_strength):
    return model.predict([[signal_strength]])