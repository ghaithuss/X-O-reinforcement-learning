from random import randint
class Board:
    def __init__(self):
       self.cells=9*[""]
    def play(self,position,symbol):
        if (symbol!="X" and symbol!="O"):
            return False
        elif  position>8 or position<0 or self.cells[position]!="":
            return False
        else :
            self.cells[position]=symbol
            return True
    def show(self):
        j=0
        ch=""
        for i in self.cells:
            ch+=str(i)+"|"
            j=j+1
            if j==3 or j==6 or j==9:
                print(ch[:-1])
                ch=""
    def winner(self):
        lines=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b,c in lines:
           if (self.cells[a]==self.cells[b]==self.cells[c] and self.cells[a]!="") :
                return self.cells[a]
        return None
    def is_full(self):
        for i in self.cells:
            if i!="X" and i!="O":
                return False
        return True
    def empty_cells(self):
        empty=[i for i in range(9) if self.cells[i]==""]
        return empty


            

if __name__=="__main__":

 board=Board()
 player="X"
 while True:
     board.show()
     if player=="X":
         try:
             position=int(input(f"Player{player} enter ur position between 0 and 8 :"))
        
         except ValueError:
             print("enter a number bratuha!")
             continue
     else:
         position = randint(0, 8)
         while board.cells[position] != "":     
             position = randint(0, 8)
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
