# Write a program to remove duplicate from list

Heroes=["thor","spiderman","ironman","captain america","spiderman"]
dulplicates=[]
for item in Heroes:
    if item not in dulplicates:
        dulplicates.append(item)
print(dulplicates)