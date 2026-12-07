import pickle
from agent import Agent ,training_game,learn
agent=Agent()
eps=1
for i in range(500000):
    winner,list_x,list_o=training_game(agent,eps)

    learn(agent,winner,list_x,list_o)
    eps=eps*0.99999
brain={"totals":(agent.totals),"counts":(agent.counts)}
with open("brain.pkl","wb") as f:
    pickle.dump(brain,f)

