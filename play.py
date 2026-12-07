import pickle
from agent import Agent
from random import randint
from board import Board

with open("brain.pkl","rb") as f:
    brain=pickle.load(f)
    agent=Agent()
    agent.totals=brain["totals"]
    agent.counts=brain["counts"]
    board=Board()
    player="X"
    while True:
         board.show()
         if player=="O":
             try:
                 position=int(input(f"Player{player} enter ur position between 0 and 8 :"))
            
             except ValueError:
                 print("enter a number bratuha!")
                 continue
         else:
             position=agent.choose_move(0.00,board)
             print(f"Computer plays {position}")
    
         move=board.play(position,player)
         if move==False:
            print("invalide move")
            continue
        
         final_decision=board.winner()
         if final_decision=="X" or final_decision=="O":
            board.show()
            print(f"the winner is {final_decision}")
            break
         elif board.is_full():
            print("tie")
            break
         if player=="X":
            player="O"
         else:
            player="X"
    