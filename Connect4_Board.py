#
# Copyright 2018 Carsten Friedrich (Carsten.Friedrich@gmail.com). All rights reserved
#

import numpy as np
from enum import Enum


class GameResult(Enum):
    """
    Enum to encode different states of the game. A game can be in progress (NOT_FINISHED), lost, won, or draw
    """
    NOT_FINISHED = 0
    NAUGHT_WIN = 1
    CROSS_WIN = 2
    DRAW = 3


#
# Values to encode the current content of a field on the board. A field can be empty, contain a naught, or
# contain a cross
#
EMPTY = 0  # type: int
NAUGHT = 1  # type: int
CROSS = 2  # type: int

#
# Define the length and width of the board. Has to be 3 at the moment, or some parts of the code will break. Also,
# the game mechanics kind of require this dimension unless other rules are changed as well. Encoding as a variable
# to make the code more readable
#
BOARD_ROW = 6
BOARD_COL = 7  # type: int
BOARD_SIZE = BOARD_ROW * BOARD_COL  # type: int


class Board:
    """
    The class to encode a tic-tac-toe board, including its current state of pieces.
    Also contains various utility methods.
    """

    #
    # We will use these starting positions and directions when checking if a move resulted in the game being
    # won by one of the sides.
    #
    WIN_CHECK_DIRS = {0: [(0, 1), (1, 0), (1, 1)],
                      1: [(0, 1), (1, 0), (1, 1)],
                      2: [(0, 1), (1, 0), (1, 1)],
                      3: [(0, 1), (1, 0), (1, 1), (1, -1)],
                      4: [(1, 0), (1, -1)],
                      5: [(1, 0), (1, -1)],
                      6: [(1, 0), (1, -1)],
                      7: [(0, 1), (1, 0), (1, 1)],
                      8: [(0, 1), (1, 0), (1, 1)],
                      9: [(0, 1), (1, 0), (1, 1)],
                      10:[(0, 1), (1, 0), (1, 1), (1, -1)],
                      11:[(1, 0), (1, -1)],
                      12:[(1, 0), (1, -1)],
                      13:[(1, 0), (1, -1)],
                      14:[(0, 1), (1, 0), (1, 1)],
                      15:[(0, 1), (1, 0), (1, 1)],
                      16:[(0, 1), (1, 0), (1, 1)],
                      17:[(0, 1), (1, 0), (1, 1), (1, -1)],
                      18:[(1, 0), (1, -1)],
                      19:[(1, 0), (1, -1)],
                      20:[(1, 0), (1, -1)],
                      21:[(0, 1)],
                      22:[(0, 1)],
                      23:[(0, 1)],
                      24:[(0, 1)],
                      28:[(0, 1)],
                      29:[(0, 1)],
                      30:[(0, 1)],
                      31:[(0, 1)],
                      35:[(0, 1)],
                      36:[(0, 1)],
                      37:[(0, 1)],
                      38:[(0, 1)]}

    def hash_value(self) -> int:
        """
        Encode the current state of the game (board positions) as an integer. Will be used for caching evaluations
        :return: A collision free hash value representing the current board state
        """
        res = ""
        for i in range(BOARD_SIZE):
            res += str(self.state[i])

        return res

    @staticmethod
    def other_side(side: int) -> int:
        """
        Utility method to return the value of the other player than the one passed as input
        :param side: The side we want to know the opposite of
        :return: The opposite side to the one passed as input
        """
        if side == EMPTY:
            raise ValueError("EMPTY has no 'other side'")

        if side == CROSS:
            return NAUGHT

        if side == NAUGHT:
            return CROSS

        raise ValueError("{} is not a valid side".format(side))

    def __init__(self, s=None):
        """
        Create a new Board. If a state is passed in, we use that otherwise we initialize with an empty board
        :param s: Optional board state to initialise the board with
        """
        if s is None:
            self.state = np.ndarray(shape=(1, BOARD_SIZE), dtype=int)[0]
            self.reset()
        else:
            self.state = s.copy()

    def coord_to_pos(self, coord: (int, int)) -> int:
        """
        Converts a 2D board position to a 1D board position.
        Various parts of code prefer one over the other.
        :param coord: A board position in 2D coordinates
        :return: The same board position in 1D coordinates
        """
        return coord[0] * BOARD_COL + coord[1]

    def pos_to_coord(self, pos: int) -> (int, int):
        """
        Converts a 1D board position to a 2D board position.
        Various parts of code prefer one over the other.
        :param pos: A board position in 1D coordinates
        :return: The same board position in 2D coordinates
        """
        return pos // BOARD_COL, pos % BOARD_COL

    def reset(self):
        """
        Resets the game board. All fields are set to be EMPTY.
        """
        self.state.fill(EMPTY)

    def num_empty(self) -> int:
        """
        Counts and returns the number of empty fields on the board.
        :return: The number of empty fields on the board
        """
        return np.count_nonzero(self.state == EMPTY)

    def random_empty_spot(self) -> int:
        """
        Returns a random empty spot on the board in 1D coordinates
        :return: A random empty spot on the board in 1D coordinates
        """
        i = np.random.randint(7)
        while(True):
            if self.state[5 * 7 + i] == EMPTY:
                return 5 * 7 + i
            elif self.state[4 * 7 + i] == EMPTY:
                return 4 * 7 + i
            elif self.state[3 * 7 + i] == EMPTY:
                return 3 * 7 + i
            elif self.state[2 * 7 + i] == EMPTY:
                return 2 * 7 + i
            elif self.state[1 * 7 + i] == EMPTY:
                return 1 * 7 + i
            elif self.state[0 * 7 + i] == EMPTY:
                return 0 * 7 + i
            else:
                i += 1
                i %= 7
            
        """
        for i in range(6):
            if self.state[5 * 7 + i] == EMPTY:
                if index == 0:
                    return 5 * 7 + i
                else:
                    index = index - 1
        index = np.random.randint(self.num_empty())
        for i in range(BOARD_SIZE):
            if self.state[i] == EMPTY:
                if index == 0:
                    return i
                else:
                    index = index - 1
"""
    def can_play(self, pos: int) -> (bool):
        """
        """
        if self.state[pos + 7 * 5] != EMPTY:
            if self.state[pos + 7 * 4] != EMPTY:
                if self.state[pos + 7 * 3] != EMPTY:
                    if self.state[pos + 7 * 2] != EMPTY:
                        if self.state[pos + 7 * 1] != EMPTY:
                            if self.state[pos] != EMPTY:
                                return False
        return True
    
    
    def is_winning_move(self, position: int, side: int) -> (bool):
        """
        
        """
        if self.can_play(position) != True:
            return False
        else:
            if self.state[position + 7 * 5] == EMPTY:
                position = position + 7 * 5
            elif self.state[position + 7 * 4] == EMPTY:
                position = position + 7 * 4
            elif self.state[position + 7 * 3] == EMPTY:
                position = position + 7 * 3
            elif self.state[position + 7 * 2] == EMPTY:
                position = position + 7 * 2
            elif self.state[position + 7 * 1] == EMPTY:
                position = position + 7 * 1
            else:
                position = position
                            
            self.state[position] = side
            if self.check_win():
                self.state[position] = EMPTY
                return True
            else:
                self.state[position] = EMPTY
        return False
        
    
    def number_of_moves(self) -> int:
        return BOARD_SIZE - self.num_empty()

    def is_legal(self, pos: int) -> bool:
        """
        Tests whether a board position can be played, i.e. is currently empty
        :param pos: The board position in 1D that is to be checked
        :return: Whether the position can be played
        """
        return (0 <= pos < BOARD_SIZE) and (self.state[pos] == EMPTY)

    def move(self, position: int, side: int) -> (np.ndarray, GameResult, bool):
        """
        Places a piece of side "side" at position "position". The position is to be provided as 1D.
        Throws a ValueError if the position is not EMPTY
        returns the new state of the board, the game result after this move, and whether this move has finished the game
        :param position: The position where we want to put a piece
        :param side: What piece we want to play (NAUGHT, or CROSS)
        :return: The game state after the move, The game result after the move, Whether the move finished the game
        """
        if self.state[position] != EMPTY:
            print('Illegal move')
            raise ValueError("Invalid move")

        self.state[position] = side

        if self.check_win():
            return self.state, GameResult.CROSS_WIN if side == CROSS else GameResult.NAUGHT_WIN, True

        if self.num_empty() == 0:
            return self.state, GameResult.DRAW, True

        return self.state, GameResult.NOT_FINISHED, False

    def apply_dir(self, pos: int, direction: (int, int)) -> int:
        """
        Applies 2D direction dir to 1D position pos.
        Returns the resulting 1D position, or -1 if the resulting position would not be a valid board position.
        Used internally to check whether either side has won the game.
        :param pos: What position in 1D to apply the direction to
        :param direction: The direction to apply in 2D
        :return: The resulting 1D position, or -1 if the resulting position would not be a valid board position.
        """
        row = pos // BOARD_COL
        col = pos % BOARD_COL
        row += direction[0]
        if row < 0 or row > BOARD_COL - 1:
            return -1
        col += direction[1]
        if col < 0 or col > BOARD_COL - 1:
            return -1

        return row * BOARD_COL + col

    def check_win_in_dir(self, pos: int, direction: (int, int)) -> bool:
        """
        Checks and returns whether there are 3 pieces of the same side in a row if following direction dir
        Used internally to check whether either side has won the game.
        :param pos: The position in 1D from which to check if we have 3 in a row
        :param direction: The direction in 2D in which to check for 3 in a row
        :return: Whether there are 3 in a row of the same side staring from position pos and going in direction
        `direction`
        """
        c = self.state[pos]
        if c == EMPTY:
            return False

        p1 = int(self.apply_dir(pos, direction))
        p2 = int(self.apply_dir(p1, direction))
        p3 = int(self.apply_dir(p2, direction))

        if p1 == -1 or p2 == -1 or p3 == -1:
            return False

        if c == self.state[p1] and c == self.state[p2] and c == self.state[p3]:
            return True

        return False

    def who_won(self) -> int:
        """
        Check whether either side has won the game and return the winner
        :return: If one player has won, that player; otherwise EMPTY
        """
        for start_pos in self.WIN_CHECK_DIRS:
            if self.state[start_pos] != EMPTY:
                for direction in self.WIN_CHECK_DIRS[start_pos]:
                    res = self.check_win_in_dir(start_pos, direction)
                    if res:
                        return self.state[start_pos]

        return EMPTY

    def check_win(self) -> bool:
        """
        Check whether either side has won the game
        :return: Whether a side has won the game
        """
        for start_pos in self.WIN_CHECK_DIRS:
            if self.state[start_pos] != EMPTY:
                for direction in self.WIN_CHECK_DIRS[start_pos]:
                    res = self.check_win_in_dir(start_pos, direction)
                    if res:
                        return True

        return False

    def state_to_char(self, pos, html=False):
        """
        Return 'x', 'o', or ' ' depending on what piece is on 1D position pos. Ig `html` is True,
        return '&ensp' instead of ' ' to enforce a white space in the case of HTML output
        :param pos: The position in 1D for which we want a character representation
        :param html: Flag indicating whether we want an ASCII (False) or HTML (True) character
        :return: 'x', 'o', or ' ' depending on what piece is on 1D position pos. Ig `html` is True,
        return '&ensp' instead of ' '
        """
        if (self.state[pos]) == EMPTY:
            return '&ensp;' if html else ' '

        if (self.state[pos]) == NAUGHT:
            return 'o'

        return 'x'

    def html_str(self) -> str:
        """
        Format and return the game state as a HTML table
        :return: The game state as a HTML table string
        """
        data = self.state_to_charlist(True)
        html = '<table border="1"><tr>{}</tr></table>'.format(
            '</tr><tr>'.join(
                '<td>{}</td>'.format('</td><td>'.join(str(_) for _ in row)) for row in data)
        )
        return html

    def state_to_charlist(self, html=False):
        """
        Convert the game state to a list of list of strings (e.g. for creating a HTML table view of it).
        Useful for displaying the current state of the game.
        :param html: Flag indicating whether we want an ASCII (False) or HTML (True) character
        :return: A list of lists of character representing the game state.
        """
        res = []
        for i in range(BOARD_ROW):
            line = [self.state_to_char(i * BOARD_COL, html),
                    self.state_to_char(i * BOARD_COL + 1, html),
                    self.state_to_char(i * BOARD_COL + 2, html),
                    self.state_to_char(i * BOARD_COL + 3, html),
                    self.state_to_char(i * BOARD_COL + 4, html),
                    self.state_to_char(i * BOARD_COL + 5, html),
                    self.state_to_char(i * BOARD_COL + 6, html)]
            res.append(line)

        return res

    def __str__(self) -> str:
        """
        Return ASCII representation of the board
        :return: ASCII representation of the board
        """
        board_str = ""
        for i in range(BOARD_ROW):
            board_str += self.state_to_char(i * BOARD_COL) + '|' + self.state_to_char(i * BOARD_COL + 1) + '|' + self.state_to_char(i * BOARD_COL + 2) + '|' + self.state_to_char(i * BOARD_COL + 3) + '|' + self.state_to_char(i * BOARD_COL + 4) + '|' + self.state_to_char(i * BOARD_COL + 5) + '|' + self.state_to_char(i * BOARD_COL + 6) + "\n"

            if i != 5:
                board_str += "-----\n"

        board_str += "\n"
        return board_str

    def print_board(self):
        """
        Print an ASCII representation of the board
        """
        for i in range(BOARD_ROW):
            board_str = self.state_to_char(i * BOARD_COL) + '|' + self.state_to_char(i * BOARD_COL + 1) + '|' + self.state_to_char(i * BOARD_COL + 2) + '|' + self.state_to_char(i * BOARD_COL + 3) + '|' + self.state_to_char(i * BOARD_COL + 4) + '|' + self.state_to_char(i * BOARD_COL + 5) + '|' + self.state_to_char(i * BOARD_COL + 6)

            print(board_str)
            if i != 5:
                print("-----")

        print("")
