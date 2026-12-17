#
# Copyright 2018 Carsten Friedrich (Carsten.Friedrich@gmail.com). All rights reserved
#

from connect4.Connect4_Board import Board, EMPTY, GameResult
from connect4.Player import Player

EMPTY = 0  # type: int
NAUGHT = 1  # type: int
CROSS = 2  # type: int




class NegaMaxAgentMiddle4(Player):
    """
    A computer player implementing the Min Max algorithm.
    This player behaves deterministically. That is, for a given board position the player will always make the same
    move, even if other moves with the same evaluation exist.
    Already evaluated board positions are cached for efficiency.
    """

    WIN_VALUE = 1
    DRAW_VALUE = 0
    LOSS_VALUE = -1

    
    BOARD_ROW = 6
    BOARD_COL = 7  # type: int
    BOARD_SIZE = BOARD_ROW * BOARD_COL
    
    def __init__(self, max_depth = 4):
        """
        Getting ready for playing tic tac toe.
        """
        self.side = None
        self.max_depth = max_depth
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
    
    
      
   

    
    def _negamax(self, board: Board, depth = 0, temp = 0) -> (float, int):
        """
        Evaluate the board position `board` from the Minimizing player's point of view.
        :param board: The board position to evaluate
        :return: Tuple of (Best Result, Best Move in this situation). Returns -1 for best move if the game has already
        finished
        """

        #
        # First we check if we have seen this board position before, and if yes just return the cached value
        #
        
        if depth == 0:
            temp = self.side
        """
        board_hash = board.hash_value()
        if board_hash in self.cache:
            return self.cache[board_hash]
        """
        number_of_moves = board.number_of_moves()

        if depth == self.max_depth:
            score = (self.BOARD_SIZE + 1 - number_of_moves)/2
            "self.cache[board_hash] = score, -1"
            return score, -1
       
        
        #
        # Init the min value as well as action. Min value is set to DRAW as this value will pass through in case
        # of a draw
        #
        bestscore = self.DRAW_VALUE
        action = -1
        
        if number_of_moves == self.BOARD_SIZE:
            bestscore = self.DRAW_VALUE
            action = -1
            return bestscore, action
        
        for start_COL in range(self.BOARD_COL):
            if board.can_play(start_COL) & board.is_winning_move(start_COL, temp):
                bestscore = (self.BOARD_SIZE + 1 - number_of_moves)/2.0
                if board.state[start_COL + 7 * 5] == EMPTY:
                    index = start_COL + 7 * 5
                elif board.state[start_COL + 7 * 4] == EMPTY:
                    index = start_COL + 7 * 4
                elif board.state[start_COL + 7 * 3] == EMPTY:
                    index = start_COL + 7 * 3
                elif board.state[start_COL + 7 * 2] == EMPTY:
                    index = start_COL + 7 * 2
                elif board.state[start_COL + 7 * 1] == EMPTY:
                    index = start_COL + 7 * 1
                else:
                    index = start_COL
                
                action = index
                return bestscore, action 
            
        bestscore = -self.BOARD_SIZE
        
        for start_COL in range(self.BOARD_COL):
            index = -1
            if board.can_play(start_COL):
                if board.state[start_COL + 7 * 5] == EMPTY:
                    index = start_COL + 7 * 5
                elif board.state[start_COL + 7 * 4] == EMPTY:
                    index = start_COL + 7 * 4
                elif board.state[start_COL + 7 * 3] == EMPTY:
                    index = start_COL + 7 * 3
                elif board.state[start_COL + 7 * 2] == EMPTY:
                    index = start_COL + 7 * 2
                elif board.state[start_COL + 7 * 1] == EMPTY:
                    index = start_COL + 7 * 1
                else:
                    index = start_COL
                    
                b = Board(board.state)
                b.state[index] = temp
                """                
                if temp == NAUGHT:
                    temp = CROSS
                else:
                    temp = NAUGHT
                """
                """
                b.move(index, self.side)
                
                if b.side = self.side:
                    
                b.side = board.other_side(self.side)
                """
                
                score, _ = self._negamax(b, depth + 1, board.other_side(temp))
                score = -score
                
                if score > bestscore:
                    bestscore = score
                    action = index
                
                if score == bestscore:
                    if (index % self.BOARD_COL == 3):
                        bestscore = score
                        action = index

                
        return bestscore, action        
                
                
        

    def move(self, board: Board) -> (GameResult, bool):
        """
        Making a move according to the MinMax algorithm
        :param board: The board to make a move on
        :return: The result of the move
        """
        score, action = self._negamax(board)
        _, res, finished = board.move(action, self.side)
        print(score, "and", action)
        return res, finished
