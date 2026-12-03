# Player1.py
#
# author: Stephen Adams
# date  : 2024-10-19
#
# This file contains the code for Player 1 in a Tic-Tac-Toe game. It is intentionally not simplified or generalized to
# attempt to avoid merge conflicts between the partners.
import random

def getValue( board, position ):
    """
    Returns the value at the given position on the board, from the simple 1-9 index.
    """
    return board[ (position - 1) // 3 ][ (position - 1) % 3 ]

def getMove(board):
    """
    Determines the next move for Player 1. Player 1 will always be 'X'.
    
    Since studnets will not have yet learned lists, we will use indicies 1-9 to represent the Tic-Tac-Toe board as follows:

        1 | 2 | 3
        ---------
        4 | 5 | 6
        ---------
        7 | 8 | 9

    To avoid requring list notation in this function, we will use the getValue function to get the value at a given position.

    Parameters:
    board (list of list of str): The current state of the Tic-Tac-Toe board.

    Returns:
    integer: The index of the next move between 1 and 9.
    """
    
    # Step 1: win if X has two in a line and the third spot is empty.

    # top row
    if ( getValue( board, 1 ) == "X" and getValue( board, 2 ) == "X" and getValue( board, 3 ) == " " ):
        return 3
    if ( getValue( board, 1 ) == "X" and getValue( board, 3 ) == "X" and getValue( board, 2 ) == " " ):
        return 2
    if ( getValue( board, 2 ) == "X" and getValue( board, 3 ) == "X" and getValue( board, 1 ) == " " ):
        return 1

    # middle row
    if ( getValue( board, 4 ) == "X" and getValue( board, 5 ) == "X" and getValue( board, 6 ) == " " ):
        return 6
    if ( getValue( board, 4 ) == "X" and getValue( board, 6 ) == "X" and getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 5 ) == "X" and getValue( board, 6 ) == "X" and getValue( board, 4 ) == " " ):
        return 4

    # bottom row
    if ( getValue( board, 7 ) == "X" and getValue( board, 8 ) == "X" and getValue( board, 9 ) == " " ):
        return 9
    if ( getValue( board, 7 ) == "X" and getValue( board, 9 ) == "X" and getValue( board, 8 ) == " " ):
        return 8
    if ( getValue( board, 8 ) == "X" and getValue( board, 9 ) == "X" and getValue( board, 7 ) == " " ):
        return 7

    # left column
    if ( getValue( board, 1 ) == "X" and getValue( board, 4 ) == "X" and getValue( board, 7 ) == " " ):
        return 7
    if ( getValue( board, 1 ) == "X" and getValue( board, 7 ) == "X" and getValue( board, 4 ) == " " ):
        return 4
    if ( getValue( board, 4 ) == "X" and getValue( board, 7 ) == "X" and getValue( board, 1 ) == " " ):
        return 1

    # middle column
    if ( getValue( board, 2 ) == "X" and getValue( board, 5 ) == "X" and getValue( board, 8 ) == " " ):
        return 8
    if ( getValue( board, 2 ) == "X" and getValue( board, 8 ) == "X" and getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 5 ) == "X" and getValue( board, 8 ) == "X" and getValue( board, 2 ) == " " ):
        return 2

    # right column
    if ( getValue( board, 3 ) == "X" and getValue( board, 6 ) == "X" and getValue( board, 9 ) == " " ):
        return 9
    if ( getValue( board, 3 ) == "X" and getValue( board, 9 ) == "X" and getValue( board, 6 ) == " " ):
        return 6
    if ( getValue( board, 6 ) == "X" and getValue( board, 9 ) == "X" and getValue( board, 3 ) == " " ):
        return 3

    # diagonal from 1
    if ( getValue( board, 1 ) == "X" and getValue( board, 5 ) == "X" and getValue( board, 9 ) == " " ):
        return 9
    if ( getValue( board, 1 ) == "X" and getValue( board, 9 ) == "X" and getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 5 ) == "X" and getValue( board, 9 ) == "X" and getValue( board, 1 ) == " " ):
        return 1

    # diagonal from 3
    if ( getValue( board, 3 ) == "X" and getValue( board, 5 ) == "X" and getValue( board, 7 ) == " " ):
        return 7
    if ( getValue( board, 3 ) == "X" and getValue( board, 7 ) == "X" and getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 5 ) == "X" and getValue( board, 7 ) == "X" and getValue( board, 3 ) == " " ):
        return 3

    # Step 2: block if Player 2 (O) has two in a line and the third spot is empty.

    # top row
    if ( getValue( board, 1 ) == "O" and getValue( board, 2 ) == "O" and getValue( board, 3 ) == " " ):
        return 3
    if ( getValue( board, 1 ) == "O" and getValue( board, 3 ) == "O" and getValue( board, 2 ) == " " ):
        return 2
    if ( getValue( board, 2 ) == "O" and getValue( board, 3 ) == "O" and getValue( board, 1 ) == " " ):
        return 1

    # middle row
    if ( getValue( board, 4 ) == "O" and getValue( board, 5 ) == "O" and getValue( board, 6 ) == " " ):
        return 6
    if ( getValue( board, 4 ) == "O" and getValue( board, 6 ) == "O" and getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 5 ) == "O" and getValue( board, 6 ) == "O" and getValue( board, 4 ) == " " ):
        return 4

    # bottom row
    if ( getValue( board, 7 ) == "O" and getValue( board, 8 ) == "O" and getValue( board, 9 ) == " " ):
        return 9
    if ( getValue( board, 7 ) == "O" and getValue( board, 9 ) == "O" and getValue( board, 8 ) == " " ):
        return 8
    if ( getValue( board, 8 ) == "O" and getValue( board, 9 ) == "O" and getValue( board, 7 ) == " " ):
        return 7

    # left column
    if ( getValue( board, 1 ) == "O" and getValue( board, 4 ) == "O" and getValue( board, 7 ) == " " ):
        return 7
    if ( getValue( board, 1 ) == "O" and getValue( board, 7 ) == "O" and getValue( board, 4 ) == " " ):
        return 4
    if ( getValue( board, 4 ) == "O" and getValue( board, 7 ) == "O" and getValue( board, 1 ) == " " ):
        return 1

    # middle column
    if ( getValue( board, 2 ) == "O" and getValue( board, 5 ) == "O" and getValue( board, 8 ) == " " ):
        return 8
    if ( getValue( board, 2 ) == "O" and getValue( board, 8 ) == "O" and getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 5 ) == "O" and getValue( board, 8 ) == "O" and getValue( board, 2 ) == " " ):
        return 2

    # right column
    if ( getValue( board, 3 ) == "O" and getValue( board, 6 ) == "O" and getValue( board, 9 ) == " " ):
        return 9
    if ( getValue( board, 3 ) == "O" and getValue( board, 9 ) == "O" and getValue( board, 6 ) == " " ):
        return 6
    if ( getValue( board, 6 ) == "O" and getValue( board, 9 ) == "O" and getValue( board, 3 ) == " " ):
        return 3

    # diagonal from 1
    if ( getValue( board, 1 ) == "O" and getValue( board, 5 ) == "O" and getValue( board, 9 ) == " " ):
        return 9
    if ( getValue( board, 1 ) == "O" and getValue( board, 9 ) == "O" and getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 5 ) == "O" and getValue( board, 9 ) == "O" and getValue( board, 1 ) == " " ):
        return 1

    # diagonal from 3
    if ( getValue( board, 3 ) == "O" and getValue( board, 5 ) == "O" and getValue( board, 7 ) == " " ):
        return 7
    if ( getValue( board, 3 ) == "O" and getValue( board, 7 ) == "O" and getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 5 ) == "O" and getValue( board, 7 ) == "O" and getValue( board, 3 ) == " " ):
        return 3

    # Step 3: otherwise take the best open spot (corners first, then center, then sides).
    if ( getValue( board, 1 ) == " " ):
        return 1
    if ( getValue( board, 9 ) == " " ):
        return 9
    if ( getValue( board, 3 ) == " " ):
        return 3
    if ( getValue( board, 7 ) == " " ):
        return 7
    if ( getValue( board, 5 ) == " " ):
        return 5
    if ( getValue( board, 2 ) == " " ):
        return 2
    if ( getValue( board, 4 ) == " " ):
        return 4
    if ( getValue( board, 6 ) == " " ):
        return 6
    if ( getValue( board, 8 ) == " " ):
        return 8

    # Only reached if the board is full.
    return random.randint(1, 9)
