def find_s_algorithm(training_data):
    hypothesis = ['∅'] * (len(training_data[0]) - 1)
    for example in training_data:
        if example[-1] == "Yes":  # Only positive examples
            for i in range(len(hypothesis)):
                if hypothesis[i] == '∅':
                    hypothesis[i] = example[i]
                elif hypothesis[i] != example[i]:
                    hypothesis[i] = '?'
    return hypothesis
data = [
    ['Sunny','Warm','Normal','Strong','Warm','Same','Yes'],
    ['Sunny','Warm','High','Strong','Warm','Same','Yes'],
    ['Rainy','Cold','High','Strong','Warm','Change','No'],
    ['Sunny','Warm','High','Strong','Cool','Change','Yes']
]
h = find_s_algorithm(data)
print("Final Hypothesis:", h)
