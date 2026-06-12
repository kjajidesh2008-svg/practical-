import matplotlib.pyplot as plt
students=["ram","ravi","sita","jhon"]
marks=[80,90,70,85]
age=[20,22,19,21]
plt.figure()
plt.bar(students,marks)
plt.title("bar chart-students mark")
plt.xlabel("students")
plt.ylabel("marks")
plt.show()
plt.figure()
plt.hist(marks)
plt.title("histogram-marks distribution")
plt.xlabel("marks")
plt.ylabel("frequency")
plt.show()