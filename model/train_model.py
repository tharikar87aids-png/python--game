import pandas as pd
from sklearn.linear_model import LogisticRegression

def train():
    data = pd.read_csv("data/game_data.csv")

    X = data[["prev_move"]]
    y = data["next_move"]

    model = LogisticRegression()
    model.fit(X, y)

    return model
