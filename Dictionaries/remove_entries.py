#05 Remove entries
sub = {'Python': 95, 'Java': 70, 'DSA': 98, 'Machine Learning': 90}
result  = sub.pop('Java')
del sub['Machine Learning']
print(result)
print(sub)
