import random as rand
from itertools import combinations

#creates a set of 100 agents, where each state is randomly selected from [-1,+1]
# number of states = 2	
def createAgentSet():
	agentSet = {}
	
	for i in range(100):
		agentSet[i] = [2 * rand.random() -1, 2 * rand.random() - 1]	

	return agentSet


#given the list of states of two agents, computes the value of the weight in [-1,+1] or [0,+1]
def compWeight(Agentj, Agenti, mode):
	stateSum = 0
	
	for i in range(len(Agenti)):
		stateSum += abs(Agentj[i] - Agenti[i])

	if mode == 1: return 1 - stateSum / len(Agenti) #[-1,+1]
	if mode == 2: return 1 - stateSum / (2* len(Agenti)) #[0,+1]

#creates a lsit with the edges and weights ([-1,+1] or [0,+1]) of the graph, given the set of agents
#topology of the graph: 20 clusters, each one with 5 agents
def createEdges(agentSet, mode):
	edges = []
	last = 0
	for i in range(20):
		cluster = list(range(last,last+5)) 
		comb = combinations(cluster, 2)
		
		for c in comb:
			agentStates1 = agentSet[c[0]]
			agentStates2 = agentSet[c[1]] 
			weight = None
			if mode == 1: weight = compWeight(agentStates1, agentStates2, 1)
			if mode == 2: weight = compWeight(agentStates1, agentStates2, 2)
			edges.append((c,weight))
		
		last += 5

	return edges 

#create the maude initial graph using the agentSet and the edgeSet
def createInitialState(agentSet, edgeSet):
	agent = ""
	for i in range(len(agentSet)):
		states = "("
		flag = True
		for st in agentSet[i]:
			if flag: 
				states += str(st)
				flag = False
			else: 
				states += " " + str(st)
		states += ")"
		string = f"ag({str(i+1)},{states})"
		print(string)



agentSet = createAgentSet()
edgeSet = createEdges(agentSet, 1)
createInitialState(agentSet,edgeSet)



