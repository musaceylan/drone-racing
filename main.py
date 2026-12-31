"""Learn altitude control for a simulated side-view gate race."""
import argparse
import random
from collections import defaultdict

# Each tick advances one column. Gates span three adjacent altitude cells.
GATES = {4: 7, 8: 2, 12: 6, 16: 3, 20: 8}
FINISH = max(GATES)
ACTIONS = (-1, 0, 1)


def step(state, thrust):
    x, y, speed = state
    speed = min(2, max(-2, speed + thrust))
    x += 1
    y += speed
    next_state = x, y, speed
    if not 0 <= y <= 10 or (x in GATES and abs(y - GATES[x]) > 1):
        return next_state, -10, True
    if x == FINISH:
        return next_state, 20, True
    return next_state, 5 if x in GATES else .1, False


def flight(q, start, rng, epsilon=0, learn=False):
    state = (0, start, 0)
    path = [start]
    while True:
        action = (rng.choice(ACTIONS) if rng.random() < epsilon else
                  max(ACTIONS, key=lambda a: q.get((state, a), 0.)))
        nxt, reward, done = step(state, action)
        path.append(nxt[1])
        if learn:
            future = 0 if done else max(q[nxt, a] for a in ACTIONS)
            q[state, action] += .25 * (reward + .95 * future - q[state, action])
        if done:
            return reward > 0, path
        state = nxt


def train(episodes, seed):
    q = defaultdict(float)
    rng = random.Random(seed)
    for i in range(episodes):
        epsilon = max(.05, 1 - i / (.8 * episodes))
        flight(q, rng.randint(3, 7), rng, epsilon, learn=True)
    return q


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--episodes", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.episodes < 1:
        parser.error("episodes must be positive")
    policy = train(args.episodes, args.seed)
    rng = random.Random(args.seed + 1)
    wins = 0
    for start in range(3, 8):
        won, route = flight(policy, start, rng)
        wins += won
        print("finish" if won else "crash", route)
    print(f"Greedy finishes on the training course: {wins}/5")
