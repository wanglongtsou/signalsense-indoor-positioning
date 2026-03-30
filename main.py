from src.data_pipeline import load_data, clean_data
from src.feature_engineering import add_features
from src.localization_model import train_model, predict
from src.visualize import plot_points

def main():
    df = load_data("data/sample_signals.csv")
    df = clean_data(df)
    df = add_features(df)
    
    model = train_model(df)
    prediction = predict(model, -68)
    
    print("Predicted location:", prediction)
    
    plot_points(df)

if __name__ == "__main__":
    main()