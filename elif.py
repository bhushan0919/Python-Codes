sub1=int(input("Enter the Sub1 Marks: "))
sub2=int(input("Enter the Sub2 Marks: "))
sub3=int(input("Enter the Sub3 Marks: "))
sub4=int(input("Enter the Sub4 Marks: "))
sub5=int(input("Enter the Sub5 Marks: "))
avg=(sub1+sub2+sub3+sub4+sub5)/5
print("Average of The Student in 5 Subject is :",avg)
if avg<=100 and avg>=90:
    print("Grade A")
elif avg<=89 and  avg>=70:
    print("Grade B")
elif avg<=69 and avg>=50:
    print("Grade C")
elif avg<=49 and avg>=35:
    print("Grade D")
else:
    print("Fail")