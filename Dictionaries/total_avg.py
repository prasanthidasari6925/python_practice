#08 Total and Avg
sub = {'Python': 96, 'DSA': 98, 'Machine Learning': 97, 'Java': 70}
total = 0
for i in sub.values():
    total += i
print('Total score:',total)
avg = total/len(sub)
print('Average score:',avg)
