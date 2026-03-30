
import matplotlib.pyplot as plt

def plot_points(df):
    plt.scatter(df['x'], df['y'])
    plt.title("Estimated Positions")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()