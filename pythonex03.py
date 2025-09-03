# 1. Sum all items
lst = [1, 2, 3, 4]
print("1. Sum:", sum(lst))

# 2. Multiply all items
from functools import reduce
import operator
lst = [1, 2, 3, 4]
print("2. Multiply:", reduce(operator.mul, lst, 1))

# 3. Largest number
lst = [4, 7, 2, 9]
print("3. Largest:", max(lst))

# 4. Smallest number
lst = [4, 7, 2, 9]
print("4. Smallest:", min(lst))

# 5. Count strings with len>=2 and same first/last char
lst = ['abc', 'xyz', 'aba', '1221']
count = sum(1 for s in lst if len(s)>=2 and s[0]==s[-1])
print("5. Count strings:", count)

# 6. Sort tuples by last element
lst = [(2,5),(1,2),(4,4),(2,3),(2,1)]
lst_sorted = sorted(lst, key=lambda x: x[-1])
print("6. Sorted tuples:", lst_sorted)

# 7. Remove duplicates
lst = [1,2,2,3,4,4]
lst_unique = list(set(lst))
print("7. Unique:", lst_unique)

# 8. Check empty list
lst = []
print("8. Is empty:", not lst)

# 9. Clone list
lst = [1,2,3]
lst_copy = lst.copy()
print("9. Cloned list:", lst_copy)

# 10. Words longer than n
words = ["apple","is","good","to","eat"]
n = 3
long_words = [w for w in words if len(w) > n]
print("10. Long words:", long_words)

# 11. Common member
def common_member(lst1,lst2):
    return bool(set(lst1) & set(lst2))
print("11. Common member:", common_member([1,2,3],[3,4,5]))

# 12. Remove 0th,4th,5th
lst = ['Red','Green','White','Black','Pink','Yellow']
result = [lst[i] for i in range(len(lst)) if i not in (0,4,5)]
print("12. Remove elements:", result)

# 13. 3*4*6 3D array
array = [[['*' for _ in range(6)] for _ in range(4)] for _ in range(3)]
print("13. 3D array:", array)

# 14. Remove even numbers
lst = [1,2,3,4,5,6]
lst_odd = [x for x in lst if x%2!=0]
print("14. Odds:", lst_odd)

# 15. Shuffle list
import random
lst = [1,2,3,4,5]
random.shuffle(lst)
print("15. Shuffled:", lst)

# 16. First and last 5 square numbers
squares = [x**2 for x in range(1,31)]
print("16. First/last 5 squares:", squares[:5]+squares[-5:])

# 17. Check all prime
def is_prime(n):
    if n<2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0: return False
    return True
def all_primes(lst):
    return all(is_prime(x) for x in lst)
print("17. All primes:", all_primes([3,5,7,13]))

# 18. All permutations
from itertools import permutations
lst = [1,2,3]
print("18. Permutations:", list(permutations(lst)))

# 19. Difference between lists
lst1=[1,2,3,4]; lst2=[2,4]
print("19. Difference:", list(set(lst1)-set(lst2)))

# 20. Access index
lst = ['a','b','c']
print("20. Indexes:")
for i,v in enumerate(lst):
    print(i,v)

# 21. List to string
chars=['P','y','t','h','o','n']
print("21. String:", ''.join(chars))

# 22. Index of item
lst=['a','b','c']
print("22. Index of b:", lst.index('b'))

# 23. Flatten list
lst=[[1,2],[3,4],[5]]
flat=[i for sub in lst for i in sub]
print("23. Flattened:", flat)

# 24. Append list
lst1=[1,2]; lst2=[3,4]
lst2.extend(lst1)
print("24. Appended:", lst2)

# 25. Random item
lst=[1,2,3,4]
print("25. Random choice:", random.choice(lst))

# 26. Circularly identical
def circular_identical(lst1,lst2):
    if len(lst1)!=len(lst2): return False
    return any(lst1==lst2[i:]+lst2[:i] for i in range(len(lst2)))
print("26. Circular identical:", circular_identical([1,2,3],[2,3,1]))

# 27. Second smallest
lst=[4,1,2,3]
sorted_lst=sorted(set(lst))
print("27. Second smallest:", sorted_lst[1])

# 28. Second largest
sorted_lst=sorted(set(lst),reverse=True)
print("28. Second largest:", sorted_lst[1])

# 29. Unique values
lst=[1,2,2,3]
print("29. Unique values:", list(set(lst)))

# 30. Frequency of elements
from collections import Counter
lst=[1,2,2,3,3,3]
print("30. Frequency:", Counter(lst))

# 31. Count elements within range
lst=[1,2,3,4,5]
print("31. Count in 2-4:", sum(1 for x in lst if 2<=x<=4))

# 32. Contains sublist
def contains_sublist(lst,sub):
    n=len(sub)
    return any(lst[i:i+n]==sub for i in range(len(lst)-n+1))
print("32. Contains sublist:", contains_sublist([1,2,3,4],[2,3]))

# 33. All sublists
from itertools import combinations
lst=[1,2,3]
sublists=[list(c) for i in range(len(lst)+1) for c in combinations(lst,i)]
print("33. All sublists:", sublists)

# 34. Sieve of Eratosthenes
def sieve(n):
    prime=[True]*(n+1)
    prime[0]=prime[1]=False
    for i in range(2,int(n**0.5)+1):
        if prime[i]:
            for j in range(i*i,n+1,i):
                prime[j]=False
    return [i for i,val in enumerate(prime) if val]
print("34. Primes up to 30:", sieve(30))

# 35. Concatenate list with range
lst=['p','q']; n=5
result=[f"{x}{i}" for i in range(1,n+1) for x in lst]
print("35. Concatenate:", result)

# 36. Variable ID
a=10
print("36. Variable ID:", id(a))

# 37. Common items in two lists
lst1=[1,2,3]; lst2=[2,3,4]
print("37. Common items:", list(set(lst1)&set(lst2)))

# 38. Swap every n-th element with next
lst=[0,1,2,3,4,5]
for i in range(0,len(lst)-1,2):
    lst[i],lst[i+1]=lst[i+1],lst[i]
print("38. Swapped list:", lst)

# 39. Convert list of integers into single integer
lst=[11,33,50]
print("39. Single integer:", int(''.join(map(str,lst))))

# 40. Split list by first character
lst=['apple','banana','apricot','blueberry']
from collections import defaultdict
d=defaultdict(list)
for w in lst: d[w[0]].append(w)
print("40. Split by first char:", dict(d))

# 41. Create multiple lists
lists=[[i for i in range(5)] for _ in range(3)]
print("41. Multiple lists:", lists)

# 42. Missing and additional values
lst1=['a','b','c']; lst2=['b','a','c','g','h']
print("42. Missing:", list(set(lst1)-set(lst2)), "Additional:", list(set(lst2)-set(lst1)))

# 43. Split list into variables
lst=[1,2,3]; a,b,c=lst
print("43. Split variables:", a,b,c)

# 44. Groups of five consecutive numbers
lst=list(range(1,21))
groups=[lst[i:i+5] for i in range(0,len(lst),5)]
print("44. Groups of 5:", groups)

# 45. Pair into sorted unique array
pair=[3,1,3,2]
print("45. Sorted unique:", sorted(set(pair)))

# 46. Select odd items
lst=[1,2,3,4,5]
print("46. Odd items:", [x for x in lst if x%2!=0])

# 47. Insert element before each element
lst=[1,2,3]
print("47. Inserted element:", [y for x in lst for y in ['X',x]])

# 48. Print nested lists line by line
lst=[[1,2],[3,4]]
print("48. Nested lists:")
for sub in lst: print(sub)

# 49. Convert lists to list of dicts
names=["Black","Red","Maroon","Yellow"]
codes=["#000000","#FF0000","#800000","#FFFF00"]
print("49. List of dicts:", [{'color_name':n,'color_code':c} for n,c in zip(names,codes)])

# 50. Sort nested dictionaries
lst=[{'name':'Alice','age':25},{'name':'Bob','age':20},{'name':'Charlie','age':30}]
lst_sorted=sorted(lst,key=lambda x:x['age'])
print("50. Sorted dicts:", lst_sorted)