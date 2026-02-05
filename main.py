# from collections import namedtuple
# Student = namedtuple('Student', ['name', 'age', 'score'])

# students = [
#     Student('Ali', 20, 85),
#     Student('Vali', 21, 78),
#     Student('Gulchapchap', 19, 90),
#     Student('Rustam', 22, 60),
#     Student('Nilufar', 20, 82)
# ]
# for s in students:
#     if s.score > 80:
#         print(s)
# # ---------------------------------------------------------------------------------------------------------
# # 2-misol
# Product = namedtuple('Product', ['name', 'price', 'quantity'])
# products = [
#     Product('Olma', 1200, 50),
#     Product('Banan', 800, 30),
#     Product('Anor', 1500, 100),
#     Product('Shaftoli', 2000, 20)
# ]
# for p in products:
#     if p.price * p.quantity > 100_000:
#         print(p)
# # ---------------------------------------------------------------------------------------------------------
# # 3-misol
# class EvenIterator:
#     def __init__(self, start, end):
#         self.current = start
#         self.end = end
    
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         while self.current <= self.end:
#             num = self.current
#             self.current += 1
#             if num % 2 == 0:
#                 return num
#         raise StopIteration
# for i in EvenIterator(1, 20):
#     print(i, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 4-misol
# class ReverseIterator:
#     def __init__(self, data):
#         self.data = data
#         self.index = len(data)
    
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.index == 0:
#             raise StopIteration
#         self.index -= 1
#         return self.data[self.index]
# for x in ReverseIterator([10, 20, 30]):
#     print(x, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 5-misol
# class GreaterThanFive:
#     def __init__(self, data):
#         self.data = data
#         self.index = 0
    
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         while self.index < len(self.data):
#             val = self.data[self.index]
#             self.index += 1
#             if val > 5:
#                 return val
#         raise StopIteration
# for x in GreaterThanFive([1, 3, 6, 8, 2, 10]):
#     print(x, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 6-misol
# class EverySecond:
#     def __init__(self, data):
#         self.data = data
#         self.index = 1
    
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         if self.index >= len(self.data):
#             raise StopIteration
#         val = self.data[self.index]
#         self.index += 2
#         return val
# for x in EverySecond([10, 20, 30, 40, 50]):
#     print(x, end=' ')

# # ---------------------------------------------------------------------------------------------------------
# # 7-misol
# class PositiveIterator:
#     def __init__(self, data):
#         self.data = data
#         self.index = 0
    
#     def __iter__(self):
#         return self
    
#     def __next__(self):
#         while self.index < len(self.data):
#             val = self.data[self.index]
#             self.index += 1
#             if val > 0:
#                 return val
#         raise StopIteration

# for x in PositiveIterator([-2, 5, 0, 7, -1]):
#     print(x, end=' ')

# # ---------------------------------------------------------------------------------------------------------
# # 8-misol
# def numbers():
#     for i in range(1, 11):
#         yield i
# for n in numbers():
#     print(n, end=' ')

# # ---------------------------------------------------------------------------------------------------------
# # 9-misol
# def even_numbers():
#     for i in range(2, 51, 2):
#         yield i
# for n in even_numbers():
#     print(n, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 10-misol
# def my_range(start, end):
#     current = start
#     while current < end:
#         yield current
#         current += 1
# for n in my_range(5, 10):
#     print(n, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 11-misol
# def squares(n):
#     for i in range(1, n+1):
#         yield i**2
# for sq in squares(5):
#     print(sq, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 12-misol
# def divisible_by_3_and_5():
#     for i in range(1, 101):
#         if i % 3 == 0 and i % 5 == 0:
#             yield i
# for n in divisible_by_3_and_5():
#     print(n, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 13-misol
# def vowels(text):
#     for ch in text:
#         if ch.lower() in 'aeiou':
#             yield ch
# for v in vowels("Hello World"):
#     print(v, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 14-misol
# def positive_from_list(lst):
#     for x in lst:
#         if x > 0:
#             yield x
# for x in positive_from_list([-1, 3, -2, 5, 0]):
#     print(x, end=' ')
# # ---------------------------------------------------------------------------------------------------------
# # 15-misol
# def odd_dict():
#     for i in range(1, 16):
#         if i % 2 != 0:
#             yield {i: i}
# for d in odd_dict():
#     print(d)
# # ---------------------------------------------------------------------------------------------------------
# # 16-misol
def divisible_by_3_dict():
    for i in range(1, 51):
        if i % 3 == 0:
            yield {i: i*2}
for d in divisible_by_3_dict():
    print(d)
