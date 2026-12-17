import math
import random
import time
import numpy as np

from connect4.Connect4_Board import Board, EMPTY, GameResult
from connect4.Player import Player

EMPTY = 0  # type: int
NAUGHT = 1  # type: int
CROSS = 2  # type: int

BOARD_ROW = 6
BOARD_COL = 7  # type: int
BOARD_SIZE = BOARD_ROW * BOARD_COL  # type: int

class MCTS(Player):
    
    
    BOARD_ROW = 6
    BOARD_COL = 7  # type: int
    BOARD_SIZE = BOARD_ROW * BOARD_COL
    
    def __init__(self):
        
    
    
        """
        Getting ready for playing tic tac toe.
        """
        self.side = None

        self.final_action = None
        
        self.root_node = (0,)
        self.tunable_constant = 1.0
        
        self.tree = {self.root_node:{'state': None, 'side': None, 
                                     'child':[], 'parent': None, 'total_node_visits':0, 'total_node_wins':0}}
        self.total_parent_node_visits = 0
        
        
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
    
        
    def get_ucb(self, node_no):
        if self.tree[node_no]['total_node_visits'] == 0:
            return math.inf
        else:
            value_estimate = self.tree[node_no]['total_node_wins'] / (self.tree[node_no]['total_node_visits'] + 1)
            exploration = math.sqrt(2*math.log(self.total_parent_node_visits) / (self.tree[node_no]['total_node_visits'] + 1))
            ucb_score =  value_estimate + self.tunable_constant * exploration
            return ucb_score
    
    def selection(self):
        is_terminal_state = False
        leaf_node_id = (0,)
        while not is_terminal_state:
            node_id = leaf_node_id
            number_of_child = len(self.tree[node_id]['child'])
            if not number_of_child:
                leaf_node_id = node_id
                is_terminal_state = True
            else:
                max_ucb_score = -math.inf
                best_action = 0
                for i in range(number_of_child):
                    action = self.tree[node_id]['child'][i]
                    child_id = leaf_node_id + (action,)
                    current_ucb = self.get_ucb(child_id)
                    #print(action, current_ucb)
                    if current_ucb > max_ucb_score:
                        max_ucb_score = current_ucb
                        best_action = action
                leaf_node_id = leaf_node_id + (best_action,)
        
        return leaf_node_id
    


    
    
  
    def expansion(self, board: Board, leaf_node_id):
        player_side = self.tree[leaf_node_id]['side']
        actions_available = []
        for start_COL in range(self.BOARD_COL):
            if board.can_play(start_COL):
                actions_available.append(start_COL)
        #self.actions_available = [c for c in range(self.BOARD_COL) if board.can_play(c)]
        done = board.check_win() or board.num_empty() == 0
        child_node_id = leaf_node_id
        is_availaible = False

        if len(actions_available) and not done:
            childs = []
            for action in actions_available:
                if board.state[action + 7 * 5] == EMPTY:
                    action = action + 7 * 5
                elif board.state[action + 7 * 4] == EMPTY:
                    action = action + 7 * 4
                elif board.state[action + 7 * 3] == EMPTY:
                    action = action + 7 * 3
                elif board.state[action + 7 * 2] == EMPTY:
                    action = action + 7 * 2
                elif board.state[action + 7 * 1] == EMPTY:
                    action = action + 7 * 1
                else:
                    action = action
                    
                child_id = leaf_node_id + (action,)
                childs.append(action)
                b = Board(board.state)
                b.state[action] = player_side
                
                new_side = 0
                if player_side == NAUGHT:
                    new_side = CROSS
                else:
                    new_side = NAUGHT
                    
                self.tree[child_id] = {'state': b, 'side': new_side, 
                                       'child': [], 'parent': leaf_node_id, 'total_node_visits':0, 'total_node_wins':0}
                if board.check_win():
                    best_action = action
                    is_availaible = True
                    
            self.tree[leaf_node_id]['child'] = childs
            
            
            if is_availaible:
                child_node_id = best_action
            else:
                child_node_id = random.choice(childs)
            
            #print(self.tree[leaf_node_id]['child'], child_node_id)

        return leaf_node_id
 

    def simulation(self, board: Board, child_node_id):
        player1 = self.tree[child_node_id]['side']
        #print("player 1 is ", player1)
        player2 = board.other_side(player1)
        #print("player 2 is ", player2)
        finished = False
        while not finished:
            _, result, finished = board.move(board.random_empty_spot(), player1)
            #print(board)
            if finished:
                if result == GameResult.DRAW:
                    winner = EMPTY
                else:
                    winner = player1
            
                return winner
            else:
                _, result, finished = board.move(board.random_empty_spot(), player2)
                #print(board)
                if finished:
                    if result == GameResult.DRAW:
                        winner = EMPTY
                    else:
                        winner = player2
                        
                    return winner
                    
            
    
    def backpropagation(self, child_node_id, winner):
        #print("backprop")
        
        player = self.tree[(0,)]['side']
        
        if winner == None:
            reward = 0
        elif winner == player:
            reward = 1
        else:
            reward = -10
            
        node_id = child_node_id
        
        self.total_parent_node_visits += 1
        
        while self.tree[node_id]['parent'] != None:
            #print("node_id is", node_id)
            self.tree[node_id]['total_node_visits'] += 1
            #print("total_node_visits is ", self.tree[node_id]['total_node_visits'])
            self.tree[node_id]['total_node_wins'] += reward
            #print("total_node_wins is ", self.tree[node_id]['total_node_wins'])
            node_id = self.tree[node_id]['parent']
        
        
           
            
    def _MCTS(self, board: Board):
        
        self.tree = {self.root_node:{'state':board, 'side':self.side, 
                                     'child':[], 'parent': None, 'total_node_visits':0, 'total_node_wins':0}}
        
        #print(board)
        number_of_iteration = 100
        count = 0
        
        while number_of_iteration:
            node_id = self.selection()
            #print("Selected is ", node_id)
            if (self.tree[node_id]['total_node_wins'] >= 100):
                break

            if len(self.tree[node_id]['child']) == 0:
                node_id = self.expansion(self.tree[node_id]['state'], node_id)
            #print("After is ", node_id)
           
            
            
            b = self.tree[node_id]['state']
            
            if (b.check_win()) and self.tree[node_id]['side'] == self.tree[(0,)]['side']:
                self.total_parent_node_visits += 1
                #print("winning?", b.check_win())
                self.tree[node_id]['total_node_visits'] += 1
                #print(self.tree[node_id]['side'])
                self.tree[node_id]['total_node_wins'] -= 100
                temp = node_id
                while self.tree[temp]['parent'] != None:
                    self.tree[temp]['total_node_wins'] -= 100
                    temp = self.tree[temp]['parent']
                    #print("temp is ", temp)
            elif (b.check_win()) and self.tree[node_id]['side'] != self.tree[(0,)]['side'] and number_of_iteration >= 93:
                self.total_parent_node_visits += 1
                #print("this side is winning", self.tree[node_id]['side'])
                self.tree[node_id]['total_node_visits'] += 100
                self.tree[node_id]['total_node_wins'] += 100000
                #print("total node wins is ", self.tree[node_id]['total_node_wins'])
                #print("original node is ", self.tree[node_id])
                temp = node_id
                if (count > 0):
                    break
                while self.tree[temp]['parent'] != None:
                    self.tree[temp]['total_node_wins'] += 100
                    temp = self.tree[temp]['parent']
                    #print("temp is ", temp)
                    break
                
                
            elif (b.num_empty() == 0):
                break
            elif node_id != (0,):
                winner = self.simulation(b, node_id)
                #print("winner is", winner)
                self.backpropagation(node_id, winner)
            number_of_iteration -= 1
            
            
        current_state_node_id = (0,)
        new_board = self.tree[current_state_node_id]['state']
        action_candidates = self.tree[current_state_node_id]['child']
        total_visits = -math.inf
        best_action = None
        for action in action_candidates:
            action_tuple = current_state_node_id + (action,)
            visit = self.tree[action_tuple]['total_node_visits']
            if visit > total_visits:
                total_visits = visit
                best_action = action
        
        #print(new_board)

                
        return best_action #, new_board
    
    
    def move(self, board: Board) -> (GameResult, bool):
        """
        Making a move according to the MinMax algorithm
        :param board: The board to make a move on
        :return: The result of the move
        """
        action = self._MCTS(board)
        #print(action)
        #print(board)
        _, res, finished = board.move(action, self.side)
        return res, finished
            
            
            
            
            
            
            
            
