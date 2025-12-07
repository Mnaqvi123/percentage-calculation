#take marks as input from user
print("Enter Marks obtained in 4 subjects:")
math=int(input("maths:"))
english=int(input("english:"))
science=int(input("science:"))
Hindi=int(input("hindi:"))

#Lets calculate the percentace of marks
sum=math+english+science+Hindi
print("sum of maths,english,science and Hindi")

perc=(sum/400)*100
print("percentage marks=",perc)