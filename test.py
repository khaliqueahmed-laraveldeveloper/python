# create list and print it 

my_list=[1, 2, 2, 4, 5 ]
print(my_list)
#ok now find the the length of the list
print(len(my_list))
#find max number in the list 
large=my_list[0]
for i in range(1,len(my_list)):
    if(large<my_list[i]):
        large=my_list[i]
    else:
        continue
#here we will use fstring  format and simple way to display the result :
print(f"the largest number in the list is :{large}")
print("the largest number in the list is :" , (large))
print("this is string value of large number is {}".format((large)))
#for each value in the list do just check if occurs how many times in the list 
prevCount=0
prevMax=my_list[0]
for i in range(len(my_list)):
    currentCount = my_list.count(my_list[i])
    print(currentCount)
    if(prevCount<currentCount):
        
        prevMax=my_list[i]
        prevCount=currentCount
print(f"the number {prevMax} appears {prevCount} times in the list")
   
