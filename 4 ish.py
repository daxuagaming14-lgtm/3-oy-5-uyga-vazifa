def student_grades(**kwargs):
    return sum(kwargs.values())

print("4:", student_grades(Ali=5, Vali=4, Hasan=3))
