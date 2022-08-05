#
# Copyright 2018 Carsten Friedrich (Carsten.Friedrich@gmail.com). All rights reserved
#

from connect4.Connect4_Board import Board, EMPTY, GameResult
from connect4.Player import Player


class NegaMax(Player):
    """
    A computer player implementing the Min Max algorithm.
    This player behaves deterministically. That is, for a given board position the player will always make the same
    move, even if other moves with the same evaluation exist.
    Already evaluated board positions are cached for efficiency.
    """

    WIN_VALUE = 1
    DRAW_VALUE = 0
    LOSS_VALUE = -1

    def __init__(self):
        """
        Getting ready for playing tic tac toe.
        """
        self.side = None
        """
        Cache to store the evaluation of board positions that we have already looked at. This avoids repeating a lot
        of work as we do not look at all the possible continuation from this position again.
        """
        self.cache = {}
        super().__init__()

    def new_game(self, side: int):
        """
        Setting the side for the game to come. Noting else to do.
        :param side: The side this player will be playing
        """
        if self.side != side:
            self.side = side
            self.cache = {}

    def final_result(self, result: GameResult):
        """
        Does nothing.
        :param result: The result of the game that just finished
        :return:
        """
        pass
      
    def can_play(self, pos: int) -> (bool):
        """
        """
        if self.state[pos + 7 * 5] != EMPTY:
          if self.state[pos + 7 * 4] != EMPTY:
            if self.state[pos + 7 * 3] != EMPTY:
              if self.state[pos + 7 * 2] != EMPTY:
                if self.state[pos + 7 * 1] != EMPTY:
                  if self.state[pos] ! = EMPTY:
                    return False
      return True
    
    def check_win_in_dir(self, pos: int, direction: (int, int)) -> bool:
        p1 = int(self.apply_dir(pos, direction))
        p2 = int(self.apply_dir(p1, direction))
        p3 = int(self.apply_dir(p2, direction))

        if p1 == -1 or p2 == -1 or p3 == -1:
            return False

        if c == self.state[p1] and c == self.state[p2] and c == self.state[p3]:
            return True

        return False
    
    def is_winning_move(self, position: int) -> (bool):
        """
        
        """
        if can_play(position) != True:
          return false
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
        return BOARD_SIZE - num_empty()
   

    
    def _negamax(self, board: Board) -> (float, int):
        """
        Evaluate the board position `board` from the Minimizing player's point of view.
        :param board: The board position to evaluate
        :return: Tuple of (Best Result, Best Move in this situation). Returns -1 for best move if the game has already
        finished
        """

        #
        # First we check if we have seen this board position before, and if yes just return the cached value
        #
        board_hash = board.hash_value()
        if board_hash in self.cache:
            return self.cache[board_hash]
        
        #
        # Init the min value as well as action. Min value is set to DRAW as this value will pass through in case
        # of a draw
        #
        bestscore = self.DRAW_VALUE
        action = -1
        

        if number_of_moves() == BOARD_SIZE:
            bestscore = self.DRAW_VALUE
            action = -1
            return bestscore, action
        
        for start_COL in COL:
            if can_play() & is_winning_move():
                bestscore = (BOARD_SIZE + 1 - number_of_moves())/2
                action = start_COL
                return bestscore, action
            
        bestscore = -BOARD_SIZE
        
        for start_COL in COL:
            if can_play():
                if self.state[start_COL + 7 * 5] == EMPTY:
                    index = start_COL + 7 * 5
                elif self.state[start_COL + 7 * 4] == EMPTY:
                    index = start_COL + 7 * 4
                elif self.state[start_COL + 7 * 3] == EMPTY:
                    index = start_COL + 7 * 3
                elif self.state[start_COL + 7 * 2] == EMPTY:
                    index = start_COL + 7 * 2
                elif self.state[start_COL + 7 * 1] == EMPTY:
                    index = start_COL + 7 * 1
                else:
                    index = start_COL
                    
                b = Board(board.state)
                b.move(index, self.side)
                side = other.side()
                
                
                score, _ = NegaMax(b)
                score, _ = -score, _
                
                if score > bestscore:
                    bestscore = score
                
        return bestscore, action        
                
                
        
                

        #
        # If the game has already finished we return. Otherwise we look at possible continuations
        #
        winner = board.who_won()
        if winner == self.side:
            min_value = self.WIN_VALUE
            action = -1
        elif winner == board.other_side(self.side):
            min_value = self.LOSS_VALUE
            action = -1
        else:
            for index in [i for i, e in enumerate(board.state) if board.state[i] == EMPTY]:
                b = Board(board.state)
                b.move(index, board.other_side(self.side))

                res, _ = self._max(b)
                if res < min_value or action == -1:
                    min_value = res
                    action = index

                    # Shortcut: Can't get better than that, so abort here and return this move
                    if min_value == self.LOSS_VALUE:
                        self.cache[board_hash] = (min_value, action)
                        return min_value, action

                self.cache[board_hash] = (min_value, action)
        return min_value, action
    

    def _max(self, board: Board) -> (float, int):
        """
        Evaluate the board position `board` from the Maximizing player's point of view.
        :param board: The board position to evaluate
        :return: Tuple of (Best Result, Best Move in this situation). Returns -1 for best move if the game has already
        finished
        """

        #
        # First we check if we have seen this board position before, and if yes just return the cached value
        #
        board_hash = board.hash_value()
        if board_hash in self.cache:
            return self.cache[board_hash]

        #
        # Init the min value as well as action. Min value is set to DRAW as this value will pass through in case
        # of a draw
        #
        max_value = self.DRAW_VALUE
        action = -1

        #
        # If the game has already finished we return. Otherwise we look at possible continuations
        #
        winner = board.who_won()
        if winner == self.side:
            max_value = self.WIN_VALUE
            action = -1
        elif winner == board.other_side(self.side):
            max_value = self.LOSS_VALUE
            action = -1
        else:
            for index in [i for i, e in enumerate(board.state) if board.state[i] == EMPTY]:
                b = Board(board.state)
                b.move(index, self.side)

                res, _ = self._min(b)
                if res > max_value or action == -1:
                    max_value = res
                    action = index

                    # Shortcut: Can't get better than that, so abort here and return this move
                    if max_value == self.WIN_VALUE:
                        self.cache[board_hash] = (max_value, action)
                        return max_value, action

                self.cache[board_hash] = (max_value, action)
        return max_value, action

    def move(self, board: Board) -> (GameResult, bool):
        """
        Making a move according to the MinMax algorithm
        :param board: The board to make a move on
        :return: The result of the move
        """
        score, action = self._max(board)
        _, res, finished = board.move(action, self.side)
        return res, finished
