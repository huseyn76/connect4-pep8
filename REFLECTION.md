# PEP 8 Refactoring Reflection

## What Was Refactored
- Extracted board creation, rendering, disc dropping, win checking, draw checking, and game loop logic into clear, single-responsibility functions (`create_board`, `display_board`, `drop_disc`, `check_win`, `is_board_full`, `play_game`).
- Replaced global mutable state with explicit function parameters and return values, guarded by `if __name__ == "__main__":`.
- Added two blank lines around top-level functions, single spaces around operators, and wrapped long lines to stay within 79 characters per PEP 8.
- Added input handling for `q` (quit) and non-numeric inputs so invalid entries do not crash the game with `ValueError`.

## Key Takeaway
Following PEP 8 and breaking code into focused functions improves readability, maintainability, and error resilience without changing core game behavior.
