#Lambda functions  are small , anonymous functions defined with the lambda keyword
#can not reusable

#without lambda

# def power(x:int):
#     return x ** 2
# squire = map(power, [2,3,4])
# print(list(squire))

#with lambda

squire = map(lambda x:x ** 2 , [2,3,4])
print(list(squire))


words = ['apple', 'banana', 'pear', 'kiwi']
#words.sort(key=params: expression)
words.sort(key=lambda word: len(word))
print(words)