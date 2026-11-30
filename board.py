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





b = Board()
b.play(0, "X"); b.play(4, "X"); b.play(8, "X")
print(b.winner())        # X (diagonal)

b2 = Board()
b2.play(2, "O"); b2.play(5, "O"); b2.play(8, "O")
print(b2.winner())       # O (column)

b3 = Board()
b3.play(0, "X"); b3.play(1, "O")
print(b3.winner())       # None (nobody yet)