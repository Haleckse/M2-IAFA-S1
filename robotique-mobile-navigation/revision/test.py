currentParent = nearestNode
currentCost = cost(q0, currentParent) + cost(currentParent, qNew)
for neighbor in range neighborhood :
  cost = cost(q0, neighbor) + cost(neighbor, qNew)
  if colisionFree(neighbor, qNew) and cost < currentCost:
    currentParent = neighbor
    currentCost = cost

addEdge(G, currentParent, qNew)


