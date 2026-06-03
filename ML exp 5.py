import math
data = [
    [150, 50, "A"],
    [160, 60, "A"],
    [170, 70, "B"],
    [180, 80, "B"]
]
test = [165, 65]
distances = []
for row in data:
    d = math.sqrt((row[0]-test[0])**2 + (row[1]-test[1])**2)
    distances.append((d, row[2]))
distances.sort()
k = 3
neighbors = [distances[i][1] for i in range(k)]
prediction = max(set(neighbors), key=neighbors.count)
print("Test Sample:", test)
print("Predicted Class:", prediction)
