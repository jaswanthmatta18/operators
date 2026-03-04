Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=4
b=6
a
4
print(a+b)
10
print(a-b)
-2
print(a*b)
24
print(a//b)
0
print(a/b)
0.6666666666666666
print(a**b)
4096
print(a%b)
4
#asiignment
a=3
b=6
a
3
b
6
a=+b
a
6
a+=b
a
12
b+=a
b
18
a-=b
a
-6
a*=b
a
-108
a//=b
a
-6
a/=b
a
-0.3333333333333333
a**=b
a
2.5811747917131946e-09
a%=b
a
2.5811747917131946e-09
b%=a
b
1.8160938433756586e-14
#comparision
a=8
b=12
a<b
True
b>a
True
a>b
False
b<a
False
a!=b
True
a==b
False
a<=b
True
>>> b>=a
True
>>> #logical
>>> a=5
>>> b=10
>>> a<b and b>a
True
>>> a<=b and b>=a
True
>>> a!=b and a==b
False
>>> a<b or b>a
True
>>> a<=b or b>=a
True
>>> a!=b or a==b
True
>>> not True
False
>>> not False
True
>>> #identify a=3
>>> #identify
>>> a=3
>>> if type(a) is int:
...     print("it is int")
... 
...     
it is int
>>> if type(a) is float:
    print("it is int")

    

if type(a) is not float:
    print("it is int")

    
it is int

#comparision


#membership
a=2,3,4,5,6,7,8
if 8 in a:
    print(8)

    
8
if 10 in a:
    print(10)

    

if 10 not in a:
    print(10)

    
10
if 2,3 in a:
    
SyntaxError: invalid syntax


#bitwise
a=2
b=3
a&b
2
bin(2)
'0b10'
bin(3)
'0b11'
a=4
b=7
a&b
4
bin(a)
'0b100'
bin(b)
'0b111'
a=5
b=7
a|b
7
a=2
b=3
a|b
3
a=3
b=4
~a
-4
~b
-5
a=5
b=6
a^b
3
b^a
3
