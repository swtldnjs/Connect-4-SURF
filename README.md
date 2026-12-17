# Connect-4 Agents: NegaMax and Monte Carlo Tree Search

**Siwon Song** · Summer Undergraduate Research Fellowship (SURF), University of Wisconsin–Superior · Summer 2022
Supervised by Dr. Josh Stangle. Poster *"Connect-4 via Min-Max Algorithm and Monte Carlo Tree Search"* presented at the National Conference on Undergraduate Research (NCUR 2023), Eau Claire, WI, April 2023.

This project builds Connect-4 playing agents in Python by extending Carsten Friedrich's tic-tac-toe code (2018) from a 3×3 board to the 6×7 Connect-4 board. It then compares a random player, depth-limited NegaMax search, and Monte Carlo Tree Search (MCTS) over 900 games.

## Poster and slides

![Siwon Song with poster 138 at NCUR 2023](presentations/NCUR2023_poster_138.jpg)

*Presenting poster 138 at NCUR 2023, Eau Claire, WI.*

- [Poster](presentations/Poster%20-%20Siwon%20Song.pptx) (NCUR 2023)
- [Presentation slides](presentations/SURF%20presentation.pptx)

GitHub does not preview .pptx files, so download them to view.

## Agents

| Agent | File (class) | How it chooses a move |
|---|---|---|
| Random | `RandomPlayer.py` (`RandomPlayer`) | A random legal move |
| NegaMax, depth 4 | `NegaMaxAgent4.py` (`NegaMaxAgentMiddle4`) | Minimax written in NegaMax form. A full search of Connect-4 is too slow, so the search stops at a fixed depth |
| NegaMax, depth 6 | `NegaMaxWithDepth.py` (`NegaMaxAgentMiddle`) | The same search with depth 6 |
| MCTS | `MCTSAgent.py` (`MCTS`) | Monte Carlo Tree Search: selection by UCB, expansion, a random playout, and backpropagation of the result, repeated for a set number of simulations per move |

All agents are search-based. None of them learns from experience, so there is no training step.

## Results (poster, 2023)

100 games per matchup, 9 matchups. Counts are win / draw / loss for the first-named player (Player 1).

| Matchup | Win | Draw | Loss |
|---|---:|---:|---:|
| Random vs Random | 54 | 1 | 45 |
| NegaMax (depth 4) vs Random | 100 | 0 | 0 |
| Random vs NegaMax (depth 4) | 1 | 0 | 99 |
| Random vs NegaMax (depth 6) | 0 | 0 | 100 |
| NegaMax (depth 4) vs NegaMax (depth 6) | 0 | 100 | 0 |
| NegaMax (depth 6) vs NegaMax (depth 4) | 0 | 100 | 0 |
| MCTS (100) vs Random | 100 | 0 | 0 |
| MCTS (200) vs NegaMax (depth 4) | 28 | 7 | 65 |
| MCTS (400) vs NegaMax (depth 4) | **33** | 5 | 62 |

Doubling MCTS simulations from 200 to 400 per move raised wins against depth-4 NegaMax from 28 to 33 out of 100. With 100 games per matchup, this difference is within chance (two-proportion test, p ≈ 0.44), so it is suggestive rather than conclusive.

## Re-run in 2026

The code in this repository was run again in December 2026 (Python 3, NumPy 2.0). Depth-6 search is slow, so fewer games were played than on the poster. NegaMax chooses moves deterministically, so one game is enough for NegaMax vs NegaMax.

| Matchup | Games | Win | Draw | Loss | Poster (of 100) |
|---|---:|---:|---:|---:|---|
| Random vs Random | 1,000 | 571 | 5 | 424 | 54 / 1 / 45 |
| NegaMax (depth 4) vs Random | 20 | 20 | 0 | 0 | 100 / 0 / 0 |
| Random vs NegaMax (depth 4) | 20 | 1 | 0 | 19 | 1 / 0 / 99 |
| Random vs NegaMax (depth 6) | 3 | 0 | 0 | 3 | 0 / 0 / 100 |
| NegaMax (depth 4) vs NegaMax (depth 6) | 1 | 0 | 1 | 0 | 0 / 100 / 0 |
| NegaMax (depth 6) vs NegaMax (depth 4) | 1 | 0 | 1 | 0 | 0 / 100 / 0 |
| MCTS (100) vs Random | 20 | 20 | 0 | 0 | 100 / 0 / 0 |
| MCTS (100) vs NegaMax (depth 4) | 10 | 1 | 0 | 9 | not on the poster |

The random and NegaMax results agree with the poster. The 200- and 400-simulation MCTS runs were not repeated, because the code fixes the number of simulations at 100 (see Notes).

## Running the code

The modules import from a package named `connect4`, so clone the repository into a folder with that name and run Python from the folder above it. Only NumPy is needed for the agents.

```bash
git clone https://github.com/swtldnjs/Connect-4-SURF.git connect4
pip install numpy
python3 - <<'EOF'
from connect4.Connect4_Board import Board, GameResult, CROSS, NAUGHT
from connect4.RandomPlayer import RandomPlayer
from connect4.NegaMaxAgent4 import NegaMaxAgentMiddle4

def play_game(p1, p2):
    board = Board()
    p1.new_game(CROSS); p2.new_game(NAUGHT)
    while True:
        for player, name in ((p1, "Player 1"), (p2, "Player 2")):
            result, finished = player.move(board)
            if finished:
                return "Draw" if result == GameResult.DRAW else name + " wins"

print(play_game(NegaMaxAgentMiddle4(), RandomPlayer()))
EOF
```

The NegaMax agent prints its score and chosen square for each move (for example `17.5 and 24`). The last line is the result.

The notebooks in `notebooks/` use `play_game` and `battle` from `cutil.py`, which also imports IPython and TensorFlow (used only for optional logging).

## Files

| File | Contents |
|---|---|
| `Connect4_Board.py` | 6×7 board and game rules (adapted from Friedrich) |
| `Connect_4` | An earlier copy of the board code (no file extension) |
| `Player.py`, `RandomPlayer.py` | Player interface and random player |
| `MinMaxAgent.py` | Minimax agent from the tic-tac-toe code |
| `NegaMaxAgent.py` | NegaMax without a depth limit (too slow for a full Connect-4 game) |
| `NegaMaxAgent4.py`, `NegaMaxWithDepth.py`, `NegaMaxWithDepthLeft.py` | Depth-limited NegaMax agents (depth 4, depth 6, and a depth-6 variant) |
| `MCTSAgent.py` | MCTS agent |
| `cutil.py` | Helpers to play games and run matches (`play_game`, `battle`) |
| `notebooks/` | Jupyter notebooks used for the experiments in 2022–2023 |
| `presentations/` | NCUR 2023 poster and SURF presentation slides |

## Notes (2026)

- **Restored in 2026.** The GitHub copy stopped in August 2022 with an unfinished `MCTSAgent.py`. The final agents and notebooks were recovered from the laptop used for the project and added unchanged in December 2026.
- **Wording:** the poster describes the goal as reinforcement learning. That is inaccurate: these agents search the game tree and do not learn.
- **Errata:** the poster says depth 6 wins more often than depth 4, but both head-to-head matchups were 100 draws, so the data do not show this. NegaMax chooses moves deterministically, so those 100 games are the same game repeated.
- **MCTS code, read again in 2026:**
  - The number of simulations is fixed in the code (`number_of_iteration = 100` in `_MCTS`). The 200- and 400-simulation runs on the poster need that line changed.
  - The poster scores a draw as 0, but the code scores it as a loss (−10), because a draw is passed on as `EMPTY` rather than `None`.
  - Immediate wins and losses found in the tree get fixed bonuses (+100,000 and −100) instead of the normal reward. The win bonus applies only during the first 8 simulations (`number_of_iteration >= 93`).
  - The random playout runs on the board stored in the tree node, so it changes that node's board.
- The notebooks do not contain the final 100-game tallies, so the poster's numbers cannot be checked against saved output.

## Credits and license

- Board and player framework adapted from Carsten Friedrich's [tic-tac-toe](https://github.com/fcarsten/tic-tac-toe) (2018), Apache License 2.0. The original copyright headers are kept in the adapted files. Changes: the board was extended to 6×7 with Connect-4 rules, and NegaMax and MCTS agents were added.
- As the poster notes, the code was adapted from Agarwal, Friedrich, and Pons (see References).

## References

1. D. Silver et al., "Mastering the game of Go without human knowledge," *Nature* 550, 354–359 (2017).
2. J. Hui, "Monte Carlo Tree Search (MCTS) in AlphaGo Zero."
3. C. Friedrich, "Teaching a Computer to Play Tic-Tac-Toe."
4. P. Agarwal, "Game AI: Learning to Play Connect-4 Using Monte Carlo Tree Search."
5. P. Pons, "Solving Connect 4: how to build a perfect AI," blog.gamesolver.org.
