import random
from board import Board
class Agent:
    def __init__(self):
        self.totals={}
        self.counts={}

    def get_q(self,state,move):
        try:
            return self.totals[(state,move)]/self.counts[(state,move)]
        except KeyError:
            return 0.0
    def choose_move(self,eps,board):
        moves=board.empty_cells()
        if random.random()<eps:
            return random.choice(moves)
        state=tuple(board.cells)
        best=moves[0]
        for move in moves:
            if self.get_q(state,move)> self.get_q(state,best):
                best=move
        return best
def training_game(agent,eps):
        board=Board()
        player="X"
        list_x=[]
        list_o=[]
        while True:
            state=tuple(board.cells)
            move=agent.choose_move(eps,board)
            if player=="X":
                list_x.append((state,move))
            else:
                list_o.append((state,move))
            board.play(move,player)
            if board.winner():
                return player,list_x,list_o
            if board.is_full():
                return None,list_x,list_o
            if player=="X":
                player="O"
            else:
                player="X"

def learn(agent,winner,list_x,list_o):
    reward_x=0
    reward_o=0
    if winner=="X":
        reward_x+=1
        reward_o+=-1  
    elif winner=="O":
        reward_o+=1
        reward_x+=-1
    else:
        reward_x+=0.5
        reward_o+=0.5 
    for i in list_x:
        agent.totals[i]=agent.totals.get(i,0)+reward_x
        agent.counts[i]=agent.counts.get(i,0)+1
    for i in list_o:
        agent.totals[i]=agent.totals.get(i,0)+reward_o
        agent.counts[i]=agent.counts.get(i,0)+1
              











if __name__ == "__main__":
     from board import Board

     agent = Agent()
     board = Board()
     board.play(0, "X")
     board.play(4, "O")
     state = tuple(board.cells)

    # teach it by hand: move 8 is great, move 1 is bad
     agent.totals[(state, 8)] = 3
     agent.counts[(state, 8)] = 3
     agent.totals[(state, 1)] = -2
     agent.counts[(state, 1)] = 2

     print(agent.get_q(state, 8))           # 1.0
     print(agent.get_q(state, 1))           # -1.0
     print(agent.get_q(state, 5))           # 0.0 (never played)
     print(agent.choose_move(0, board))     # 8 (eps = 0 → always its best move)