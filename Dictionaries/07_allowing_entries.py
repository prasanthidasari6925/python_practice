#07 giving access to users to provide entries
sub = {}
n = int(input('How many subjects you want to enter:'))
for i in range(n):
    subject = input('Enter the subject name:')
    score = int(input('Enter the marks:'))
    sub[subject] = score
print(sub.items())
print(sub)
