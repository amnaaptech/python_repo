#create tuples
#tupes are read only, can't modify, and  used for , data safety, fixed data
#faster then list
#
colors = ("Yellow","Red","Brown","Pink","Blue","Greeen")

#pint
print(colors)

for abc in colors:
    print(f" Color Names is: {abc}")
    
    #lenth : 0 se count nh kriti
    #index 0 se count krty
print(len(colors))

#tuples unpacking
m,n,o = colors
# print(m,n,o)

#last me add kry ga

#colors.append("black")  #eror : Instance of 'tuple' has no 'append' member, also we can't add, / update
#print(colors)

