#09 count passing and failing subjects
sub = {}
pass_list = {}
fail_list = {}
n = int(input('How many subjects you want to enter:'))
for i in range(n):
    subject = input('Enter the subject:')
    marks = int(input('Enter the marks:'))
    sub[subject] = marks
for key, value in sub.items():
    if value<40:
        fail_list.update({key: value})
    else:
        pass_list.update({key: value})
print("Subjects passed:",pass_list)
print("Subjects failed:",fail_list)
