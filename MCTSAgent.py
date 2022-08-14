import math
import random
import time
import numpy as np

class MCTS():
  def __init__(self):
        """
        Getting ready for playing tic tac toe.
        """
        self.side = None
        
        self.final_action = None
        
        self.root_node = (0,)
        self.tunable_constant = 1.0
        
        self.tree = {self.root_node:{'state':self.state, 'player':self.player, 'child':[], 'parent': None, 'total_node_visits':0, 'total_node_wins':0}}
        self.total_parent_node_visits = 0
        
        
        """
        Cache to store the evaluation of board positions that we have already looked at. This avoids repeating a lot
        of work as we do not look at all the possible continuation from this position again.
        """
        self.cache = {}
        super().__init__()
        
  def get_ucb(self, node_no):
    if not self.total_parent_node_visits:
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
        best_action = leaf_node_id
        for i in range(number_of_child):
          action = self.tree[node_id]['child'][i]
          child_id = leaf_node_id + (action,)
          current_ucb = self.get_ucb(child_id)
          if current_ucb > max_ucb_score:
            max_ucb_score = current_ucb
            best_action = action
        leaf_node_id = leaf_node_id + (best_action,)
    return leaf_node_id
  
  def expansion(self, leaf_node_id):
    
    current_state = self.tree[leaf_node_id]['state']
    player_mark = self.tree[leaf_node_id]['player']
    current_board = np.asarray(current_state).reshape(config.rows*config.columns)
    self.actions_available = [c for c in range(self.config.columns) if not current_board[c]]
    done = check_result(current_state, player_mark, self.config)
    child_node_id = leaf_node_id
    is_availaible = False

    if len(self.actions_available) and not done:
