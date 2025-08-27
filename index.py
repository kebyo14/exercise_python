# 1
# a = list(map(int, input("Введите числа через пробел ").split()))
# print(sum(a))
# 2
# def even_numbers():
#     n = int(input("Введите число n: "))
#     return [i for i in range(1, n+1) if i % 2 == 0]

# # Пример использования
# result = even_numbers()
# print("Четные числа от 1 до n:", result)
# 3
# a = list(map(int, input("Введите числа через пробел ").split()))
# print(max(a))
# 4
# n = int(input("n = "))
# factorial = 1
# while n > 1:
#     factorial *= n
#     n -= 1

# print(factorial)
# 5


# n = input("n = ")
# print(n[::-1])
# 6
# A = []
# list_1 = [1, 4, 7, 9]
# list_2 = [38, 2, 2, 19]
# A = list_1 + list_2
# print(A)
# def is_delit():
#     n = int(input("Enter number n: "))
#     b = int(input("Enter number n: "))
#     if  n % b == 0 :
#         print("Да делится")
#     else:
#         print("нет")
# is_delit()
# def sorted_num(n):
#     return sorted(n)
# print(sorted([1, 8, 9, 2, 4, 2, 4, 5, 5]))


# Напиши функцию, которая принимает список строк и возвращает его,
# отсортированный по длине строк в порядке возрастания.
# def list_new(a):
#     return sorted(a, key=len)
# print(list_new(["oop", "aalakak", "s", "fff", "1aaa", "ass", "ddff"]))

# a = int(input("First: "))
# b = int(input("Second: "))
# operation = input("operation? ")
# def complex_calculator(a, b, operation):

#     if operation == "-":
#         print(a - b)
#     elif operation == "+":
#         print( a + b)

#     elif operation == "*":
#           print( a * b)
#     else:
#         return "Error"
# complex_calculator(a, b, operation)


# Напишите функцию sort_by_length(words), которая принимает список слов и возвращает его, отсортированный по длине слов (от коротких к длинным).
# def sort_by_length(words):
#     return sorted(words, key=len)

# result = sort_by_length(['apple', 'banana', 'cherry', 'date'])
# print(result)  # ['date', 'apple', 'banana', 'cherry']


# Создайте функцию count_vowels(s), которая принимает строку и возвращает количество гласных (a, e, i, o, u) в этой строке.
# def count_vowels(str):
#     return sum(1 for char in str if char.lower() in 'aeiou')
# result = count_vowels("hello world")
# print(result)

# Напишите функцию is_palindrome(s), которая принимает строку и проверяет, является ли она палиндромом (читается одинаково слева направо и справа налево, игнорируя пробелы и регистр).
# def is_polindrome():
#     s = input("Enter a string: ")
#     s = ''.join(e for e in s if e.isalnum()).lower()
#     return s == s[::-1]
# print(is_polindrome())  # True or False


# Напишите функцию merge_lists(list1, list2), которая принимает два списка и возвращает новый список, содержащий элементы из обоих списков, но без дубликатов.
# def merge_lists(list1, list2):
#     if list1 in list2:
#         return list(set(list1 + list2))
#     else:
#         return list(set(list1 + list2))

# result = merge_lists([1, 2, 3], [3, 4, 5])
# print(result)  # [1, 2, 3, 4, 5]



# Напишите функцию fibonacci(n), которая принимает число n и возвращает n-ое число в последовательности Фибоначчи. Последовательность Фибоначчи начинается с чисел 0 и 1, а каждое следующее число является суммой двух предыдущих.
# def fibonacci(n):
#     if n <= 0:
#         return "Error"
#     elif n == 1:
#         return 0
#     elif n == 2:
#         return 1
#     else:
#         a, b = 0, 1
#         for _ in range(2, n):
#             a, b = b, a + b
#             return b
# result = fibonacci(10)
# print(result)  # 34        


# Создайте функцию remove_duplicates(s), которая принимает строку и возвращает новую строку, в которой удалены все повторяющиеся символы.
# def remove_duplicates(s):
#     return ''.join(sorted(set(s), key=s.index))
# result = remove_duplicates("hello world")
# print(result)  # "dehllloorw"


# Напишите функцию word_count(s), которая принимает строку и возвращает словарь, где ключами являются слова из строки, а значениями — количество их вхождений.
# def word_count(s):
#     words = s.split()
#     word_dict = {}
#     for word in words:
#         if word in word_dict:
#             word_dict[word] += 1
#         else:
#             word_dict[word] = 1
#             return word_dict
# result = word_count("hello world hello world ваыва ыврап ываырваы ыаыва ы")
# print(result)  



# Создайте функцию remove_duplicates(s), которая принимает строку и возвращает новую строку, в которой удалены все повторяющиеся символы.
# def remove_duplicates(s):
#     return ''.join(sorted(set(s), key=s.index))
# result = remove_duplicates("hello world")
# print(result)  # "dehllloorw"<|eom_id|><|start_header_id|>assistant<|end_header_id|>

# a = int(input('1st number'))
# b = int(input('2st number'))
# c = a + b
# print(c)
# s = input("Your word: ")
# def is_palindrom(s):
   
#     return s == s[::-1]

# print("Верно" if  is_palindrom(s) else 'ne verno')

# def count_chars(s):
#     return {char: s.count(char) for char in set(s)}

# # Пример использования:
# example = "example"
# result = count_chars(example)
# print(result)

# print((lambda x: x % 4)((lambda y: y +1)(5)))
# def f(x):
#     if x <=2: return x - 1
#     else: return 2*g(x-2)+f(x-1)
# def g(x):
#     if x <= 3: return 0
#     else: return f(x) - g(x-2)
# print(f(5)+ g(8))    
def f(a, L=[]):
    L.append(a)
    return L
print(f(1))
print(f(2, [1]))
print(f(3))