dict1={'ravi':1,'shreyas':2,'vishal':3}
print("\n Original dictionary",dict1)
#adding three student
dict1.update({'sanket':4,'panda':5,'atha':6})
print("\n adding the three students",dict1)
#updating the name of the shreyas of roll no 2

dict1['bhushan']=dict1.pop('shreyas')
print("\n updating the name of shreyas of roll no 2",dict1)

#deleting info of roll no. 1
del dict1['ravi']
print("\n deleting the roll 1",dict1)
