maths = float(input('Enter Mathematics marks: '))
python = float(input('Enter Python marks: '))
chemistry = float(input('Enter Chemistry marks: '))
total = maths + python + chemistry
average = total / 3
grade = 'A' if average >= 80 else 'B' if average >= 60 else 'C'
print(f'\nTotal Marks: {total:.2f}\nAverage Marks: {average:.2f}\nGrade: {grade}')
