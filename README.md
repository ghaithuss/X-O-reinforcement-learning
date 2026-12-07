# Tic-Tac-Toe AI that learns by playing against itself

An AI that starts knowing **nothing** about tic-tac-toe, not even what a good move is.
It plays **500,000 games against itself**, learns from every win, loss and draw,
and ends up as a player you can't beat.

No strategy is programmed. Blocking, winning and good openings are all **discovered** by the AI.

## How to run

No installs needed. It only uses Python's built-in `random` and `pickle`.

```bash
python train.py   # the AI trains (about 20 seconds) and saves its brain to brain.pkl
python play.py    # play against the trained AI in the terminal
```

## How it learns

The idea is **reinforcement learning**: learning by trial and error, from rewards.

**1. Self-play.** The same brain plays both X and O, so every game teaches it both roles.

**2. A notebook during the game.** Every move is written down as a pair:
`(state, move)` = "on this board, I played this cell".

**3. Rewards at the end.** When the game ends, every move of the game gets a reward:

| Result | Reward |
|---|---|
| Win  | +1 |
| Loss | −1 |
| Draw | +0.5 |

**4. The brain = averages (Monte Carlo learning).** For each `(state, move)`, the AI keeps:
- `totals`: the sum of all the rewards it got
- `counts`: how many times it played it

The value of a move is the average reward, the *espérance*:

```
Q(state, move) = totals / counts
```

A move that often leads to wins gets a high Q. A move that often leads to losses gets a low one.

**5. Explore vs exploit (ε-greedy).** At each move:
- with probability **ε**, the AI plays a **random** move (explore: try new things)
- otherwise it plays the move with the **highest Q** (exploit: use what it knows)

ε starts at 1 (100% random) and shrinks after every game (`ε = ε × 0.99999`),
so the AI explores a lot at the start and plays its best at the end.
In `play.py`, ε is (almost) 0: no more exploring, only its best moves.

## Files

| File | Role |
|---|---|
| `board.py`  | The board and the rules: play a move, find the winner, check for a draw |
| `agent.py`  | The brain (`Agent`), one self-play game (`training_game`) and the learning step (`learn`) |
| `train.py`  | Trains the AI for 500,000 games and saves the brain to `brain.pkl` |
| `play.py`   | Loads the brain and lets you play against it |

## Results

- After 500,000 games, the brain knows about **16,000** `(state, move)` pairs.
- Against a **perfect** player (minimax, it never makes a mistake), in 2,000 test games
  (1,000 as X and 1,000 as O): **0 losses**, all draws. A draw is the best possible result
  against perfect play.

## What I learned the hard way

- **Too little exploring breaks the AI.** With 500,000 games but a fast decay (`0.9999`),
  ε hit almost 0 after 50,000 games. The AI then replayed the same game against itself
  450,000 times, became stubborn, and got **4× worse** as O.
- **Too much exploring breaks it too.** With a decay too close to 1, ε never went down.
  The AI played randomly forever and only learned how to beat random players.
- **The right decay depends on the number of games:** ε reaches about 0.007 after
  `games ≈ 5 / (1 − decay)` games. For 500,000 games that gives `decay = 0.99999`.
- **The AI only knows what it has seen.** In training, X always starts. When I made the AI
  start as O, it faced boards it had never seen and played nonsense. The fix: whoever
  starts plays X.

## Next

- A home screen with difficulty levels (an AI trained for 100 / 10,000 / 500,000 games)
- Moving from averages to the real Q-learning update, then to neural networks (Deep Q-Learning)