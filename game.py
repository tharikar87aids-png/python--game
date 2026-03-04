import random
import pandas as pd
from model.train_model import train
from utils.encoder import encode, decode

model = train()

def ai_counter_move(predicted):
    # AI chooses best counter
    if predicted == 0:
        return 1
    elif predicted == 1:
        return 2
    else:
        return 0

def save_data(prev, next_move):
    df = pd.DataFrame([[prev, next_move]], columns=["prev_move", "next_move"])
    df.to_csv("data/game_data.csv", mode="a", header=False, index=False)

print("🎮 Rock Paper Scissors with AI 🤖")
print("Type: rock / paper / scissors")

prev_move = None

while True:
    user_move = input("Your move: ").lower()

    if user_move not in ["rock", "paper", "scissors"]:
        print("Invalid move ❌")
        continue

    encoded_move = encode(user_move)

    if prev_move is not None:
        predicted = model.predict([[prev_move]])[0]
        ai_move = ai_counter_move(predicted)
    else:
        ai_move = random.randint(0, 2)

    print(f"AI move: {decode(ai_move)}")

    # Save data
    if prev_move is not None:
        save_data(prev_move, encoded_move)

    prev_move = encoded_move

    model = train()
