# 02 - Minimax Algorithm

This folder contains implementations of the Minimax algorithm, which creates an unbeatable AI for Tic-Tac-Toe.

## Contents

### 📚 [MINIMAX_ALGORITHM.md](MINIMAX_ALGORITHM.md)
Complete document explaining:
- What the Minimax algorithm is
- How it works step by step
- The game tree
- State evaluation
- Implementation in Python

### 🤖 [ttt_v13a_minimax.py](ttt_v13a_minimax.py)
**Educational Version - Recommended for Learning**

Clear and didactic implementation with separated concerns:
- `minimax()` returns only the **score** (simpler to understand)
- Separate `minimax_move()` function finds the best move
- Step-by-step recursion explained
- Each function has a single responsibility
- **Best for**: Understanding the algorithm

**Trade-off**: `minimax_move()` repeats the loop that `minimax()` already has

**Run:**
```bash
python3 ttt_v13a_minimax.py
```

### 🤖 [ttt_v13b_minimax.py](ttt_v13b_minimax.py)
**Compact Version**

The same algorithm, with the choice of the move inside `minimax()`:
- `minimax()` returns **both score and best move** (tuple)
- More concise `minimax_move()` implementation
- **Best for**: Getting the move together with its score

**Trade-off**: Slightly more complex to understand at first

**Run:**
```bash
python3 ttt_v13b_minimax.py
```

### 📊 Comparison

| Aspect | v13a (Educational) | v13b (Compact) |
|--------|-------------------|------------------|
| **Clarity** | ⭐⭐⭐⭐⭐ Easier to learn | ⭐⭐⭐⭐ More complex |
| **Calls to `minimax()` for the first move** | 549,945 | 549,946 |
| **Code Length** | Longer, more verbose | Shorter, more concise |
| **Best For** | Learning & Teaching | Getting the move with its score |
| **Correctness** | ✅ Fully correct | ✅ Fully correct |

**Both play identically** - they produce the exact same moves and are unbeatable.

### 🔍 Technical Explanation

Both explore the same tree, once, and take the same time. They differ in where the best move is chosen:

```python
# v13a approach:
def minimax(board, is_maximizing):
    # Returns only the score
    return best_score

def minimax_move(board):
    # Must iterate and call minimax() for each possible move
    for move in possible_moves:
        score = minimax(board, False)
        # Compare scores to find best
```

```python
# v13b approach:
def minimax(board, is_maximizing):
    # Returns both score AND the move that achieves it
    return best_score, best_move

def minimax_move(board):
    # Simply extracts the move from minimax result
    _, best_move = minimax(board, True)
    return best_move
```

## What is Minimax?

**Minimax** is a game theory algorithm that:
1. Explores all possible moves
2. Assumes the opponent plays optimally
3. Chooses the move that maximizes the guaranteed minimum gain

### Visual Example

```
        [Current State]
       /      |      \
    [M1]    [M2]    [M3]
    / | \   / | \   / | \
  ...  ...  ...  ...  ...
```

The algorithm:
- **Maximizes** on your turn (seeks best move)
- **Minimizes** on opponent's turn (assumes perfect play)

## Concepts Learned

- 🧠 **Advanced recursion**: Functions that call themselves
- 🎯 **Game algorithms**: Applied game theory
- 🌳 **Game trees**: exploring every possible continuation
- 📊 **Evaluating final positions**: +1, −1 or 0 for a win, a loss or a draw
- ⚡ **Next step**: alpha-beta pruning, not implemented here; it is the first suggested experiment of the [main README](../README.md#-suggested-experiments)


