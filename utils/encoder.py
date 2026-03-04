def encode(move):
    mapping = {"rock": 0, "paper": 1, "scissors": 2}
    return mapping[move]

def decode(num):
    mapping = {0: "rock", 1: "paper", 2: "scissors"}
    return mapping[num]
