#sets : are unorders and mutable , and dublicate are not allow 
#union, intersecention, difference, syermatic methond
# A = {30,43,23,52,12,50,10,18,20,21,21}
# B = {1,53,9,31,58,45,84,21,65,90,29}

# print(A)

# #Add element
# B.add(91)
# print(B)

# #deleete number
# A.remove(10)
# print(A)

#mathematic set operator
#union
A = {1,2,3,4,5,6}
B = {2,6,23,40,4}

#union >>>range wise aiga
print(A|B)

#intersection >> jo values common honge wo show honge
print(A & B)

#difference >> me a - b horha hai tu, a me se wo valuie removew hogi jo b me hai then 
print(A - B )

#symetric difference >>>> jo values sames honge wo remove hojaingi
print(A ^ B )