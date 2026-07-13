#data structure!!
#list,  >>> orderd, mutable, 
#accesing list elements
#last value ko acces krngai -1 se
#frist value ko access krngai , 0 se, 
#used append(), to add element in list
# use remove() element to remove elements ke liye ,element likhaingai
# use pop() element to remove elements ke liye ,element  ka index likhaingai
# use len() element ke lengths chek krne ke liye




fruits = ["Mango","Banana","strawberry","guava","Apple","Cheeko","Cherry","Papaya","melon"]
#accesing list elements
print(fruits[0])
print(fruits[1])
print(fruits[2])

#for
print(fruits[0:9])  #8 likha hai means, 7 thk print honge

# for loop
for abc in fruits:
    print(abc)

#index wise print using loop
print(fruits[3])
print(f"print fruit name index wise {fruits[7]}" )


#remove method
#deleete using element value using remove method
fruits.remove("Papaya")
print(f"delete fruit name of papaya {fruits}")
#delete element through element index, suing (pop method)
fruits.pop(5)
print(f"delete index 5 fruit name {fruits}")

#add  element , in last of the list , using append methods 
fruits.append("Watermelon")
print(fruits)

#add new name in specific position, (index number , value)
fruits.insert(8,"avacado")
print(fruits)



#tuples
