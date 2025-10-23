# 2048 Game - Offline Python Implementation

A fully offline implementation of the popular 2048 puzzle game using Python and Pygame.

## Features

- **Fully Offline**: No internet connection required after installation
- **Classic 2048 Gameplay**: Slide tiles to combine identical numbers
- **Smooth Graphics**: Beautiful tile colors and animations
- **Score Tracking**: Keep track of your progress
- **Win/Lose Detection**: Automatic game state detection
- **Restart Functionality**: Press 'R' to restart anytime

## Installation

1. Make sure you have Python 3.6+ installed
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Play

1. Run the game:
   ```bash
   python 2048_game.py
   ```

2. Use arrow keys to move tiles:
   - **↑** Move tiles up
   - **↓** Move tiles down
   - **←** Move tiles left
   - **→** Move tiles right

3. Combine identical tiles to create higher numbers
4. Goal: Reach the 2048 tile!
5. Press **R** to restart the game anytime

## Game Rules

- Tiles slide in the direction of the arrow key pressed
- When two tiles with the same number touch, they merge into one
- Each move adds a new tile (2 or 4) to the grid
- The game ends when the grid is full and no moves are possible
- You win by creating a 2048 tile

## Controls

- **Arrow Keys**: Move tiles
- **R**: Restart game
- **ESC/Close Window**: Quit game

## Technical Details

- Built with Python 3 and Pygame
- 4x4 grid implementation
- Random tile spawning (90% chance for 2, 10% chance for 4)
- Efficient merge algorithm
- Responsive 400x500 pixel window

Enjoy playing 2048 offline!
