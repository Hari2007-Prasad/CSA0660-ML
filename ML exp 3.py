import math
data = [
    ['Sunny', 'Hot', 'No'],
    ['Sunny', 'Hot', 'No'],
    ['Overcast', 'Hot', 'Yes'],
    ['Rain', 'Mild', 'Yes'],
    ['Rain', 'Cool', 'Yes'],
    ['Rain', 'Cool', 'No']
]
def entropy(data):
    yes = sum(1 for row in data if row[-1] == 'Yes')
    no = len(data) - yes
    if yes == 0 or no == 0:
        return 0
    p_yes = yes / len(data)
    p_no = no / len(data)
    return -(p_yes * math.log2(p_yes) + p_no * math.log2(p_no))
def info_gain(data):
    total_entropy = entropy(data)
    values = set(row[0] for row in data)
    weighted_entropy = 0
    for value in values:
        subset = [row for row in data if row[0] == value]
        weighted_entropy += (len(subset) / len(data)) * entropy(subset)
    return total_entropy - weighted_entropy
gain = info_gain(data)
print("Information Gain:", round(gain, 3))
print("\nDecision Tree:")
print("Outlook")
print("|-- Overcast : Yes")
print("|-- Sunny    : No")
print("|-- Rain     : Yes")
sample = "Sunny"
if sample == "Sunny":
    result = "No"
elif sample == "Overcast":
    result = "Yes"
else:
    result = "Yes"
print("\nTest Sample:", sample)
print("Prediction:", result)
