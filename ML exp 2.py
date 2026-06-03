import csv
def load_data(filename):
    with open(filename, 'r') as csvfile:
        data = list(csv.reader(csvfile))
    return data
def candidate_elimination(concepts, target):
    specific_h = concepts[0].copy()
    general_h = [["?" for i in range(len(specific_h))]
                 for i in range(len(specific_h))]
    print("\nInitial Specific Hypothesis:")
    print(specific_h)
    print("\nInitial General Hypothesis:")
    print(general_h)
    for i, h in enumerate(concepts):
        if target[i] == "Yes":
            for x in range(len(specific_h)):
                if h[x] != specific_h[x]:
                    specific_h[x] = "?"
                    general_h[x][x] = "?"
        if target[i] == "No":
            for x in range(len(specific_h)):
                if h[x] != specific_h[x]:
                    general_h[x][x] = specific_h[x]
                else:
                    general_h[x][x] = "?"
        print("\nStep", i + 1)
        print("Specific Hypothesis:", specific_h)
        print("General Hypothesis:", general_h)
    gh = []
    for i in general_h:
        if i != ['?' for x in range(len(specific_h))]:
            gh.append(i)
    return specific_h, gh
data = load_data("trainingdata.csv")
print("\nTraining Data:")
for row in data:
    print(row)
concepts = [row[:-1] for row in data[1:]]
target = [row[-1] for row in data[1:]]
s_final, g_final = candidate_elimination(concepts, target)
print("\nFinal Specific Hypothesis:")
print(s_final)
print("\nFinal General Hypothesis:")
for g in g_final:
    print(g)
