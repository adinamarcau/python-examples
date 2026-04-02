#List 

#The list data type is an ordered sequence of elements that can be 
# comprised of strings, numbers, or even other lists. 
# Lists are mutable and use zero-based indexing, 
# meaning that the first element of the list is at index zero.

cities = ['Los Angeles', 'London', 'Tokyo']
cities[0] # 'Los Angeles'
cities[-1] # 'Tokyo'

#List are mutables, you can change the value of an element 
# in a list by assigning a new value to it using its index.
developer = ['Jane Doe', 23, 'Python Developer']
del developer[1]
print(developer) # ['Jane Doe', 'Python Developer']

# Also we can have nested lists

developer = ['Alice', 25, ['Python', 'Rust', 'C++']]

#Common Methods for Lists
# append() - Adds an element to the end of the list.
# extend() - Extends the list by appending elements from another iterable.
# insert() - Inserts an element at a specified position.
# remove() - Removes the first occurrence of a specified value.
# pop() - Removes and returns an element at a specified index.
# clear() - Removes all elements from the list.
# index() - Returns the index of the first occurrence of a specified value.
# count() - Returns the number of occurrences of a specified value.
# sort() - Sorts the list in ascending order.
# reverse() - Reverses the order of the list.     

def list_methods():
    my_list = [1, 2, 3]
    print(f'Original List: {my_list}')
    # append() - Adds an element to the end of the list.
    my_list.append(4) # [1, 2, 3, 4]
    print(f'my_list after append: {my_list}')
    # extend() - Extends the list by appending elements from another iterable.
    my_list.extend([5, 6])
    print(f'my_list after extend: {my_list}') 

#Tuples are similar to lists, but while lists are a mutable data type, tuples are immutable. This means that the elements in a tuple cannot be changed once it's created.

def tuple_methods():
    my_tuple = (1, 2, 3)
    print(f'Original Tuple: {my_tuple}')
    # count() - Returns the number of occurrences of a specified value.
    count_2 = my_tuple.count(2) # 1
    print(f'Count of 2 in my_tuple: {count_2}')
    # index() - Returns the index of the first occurrence of a specified value.
    index_3 = my_tuple.index(3) # 2
    print(f'Index of 3 in my_tuple: {index_3}')


if __name__ == "__main__":
    list_methods()