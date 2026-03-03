# List comprehension creates a new list by looping over an iterable, applying an expression to each item, and optionally filtering items with a condition.
#
# The general pattern is:
#
# [expression for item in iterable if condition]
#
# expression — what you want to store in the new list
# item — each element from the iterable
# iterable — list, tuple, string, range, etc.
# condition (optional) — filter items before adding them

#without List comprehension

# list_new = [1,2,3]
# list_squire = []
# for i in list_new:
#     squire = i ** 2
#     list_squire.append(squire)
# print(list_squire)


#with List comprehension

list_new = [1,2,3,4]
list_squire = [squire ** 2 for squire in list_new if squire % 2 ==0]
print(list_squire)
