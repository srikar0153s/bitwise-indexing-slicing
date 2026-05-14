Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #binary operators:-&,|,~,^,<<,>>
>>> # & operator:-It converts numbers into binary values(0,1), selects only 1's in the same column and convert binary it into number
>>> a=7
>>> b=3
>>> bin(a)
'0b111'
>>> #consider b as zero
>>> bin(b)#bin converts number into binary value
'0b11'
>>> a&b
3
>>> #7=0111
>>> #3=0011
>>> #a&b=0011(now it converts 0011(binary value) into number that is 3) so the answer is 3
>>> a=11
>>> bin(a)
'0b1011'
>>> b=12
>>> bin(b)
'0b1100'
>>> a&b
8
>>> a=56
>>> b=33
bin(a)
'0b111000'
bin(b)
'0b100001'
a&b#ans=32
32
a=154
b=789
bin(a)
'0b10011010'
bin(b)
'0b1100010101'
a&b#ans=16
16
a=2278
b=7754
bin(a)
'0b100011100110'
bin(b)
'0b1111001001010'
a&b#ans=2114
2114
# | operator(It converts into zero only if there are two zero in same column the remaining are 1's )
a=5
b=7
bin(a)
'0b101'
bin(b)
'0b111'
#5 = 0101
#7 = 0111
#a|b=0111
#8 binray value is 0111
a|b
7
#7 binary value is 0111
a=23
b=99
bin(a)
'0b10111'
bin(b)
'0b1100011'
a|b#ans=127
119
a=59
b=70
bin(a)
'0b111011'
bin(b)
'0b1000110'
a|b#ans=143
127
a=77
b=43
bin(a)
'0b1001101'
bin(b)
'0b101011'
a|b#ans=111
111
#~ operator(for positive values it add one and put minus symbol,for negative values it subtracts one and put remove negative symbol)
a=15
~a
-16
a=-23
~a
22
#XOR operator(^):-converts it into binary values, converts it into one if two column valuse are different and same values are converted into zero
a=17
b=13
bin(a)
'0b10001'
bin(b)
'0b1101'
a^b#ans=28
28
a=7
b=8
bin(a)
'0b111'
bin(b)
'0b1000'
a^b
15
#left shift(<<):-It converts a number into binary and add the no. of zeros after the symbol << in the right side of the binary value and convert the binary value into number
a=7
a<<2#ans=28
28
a=23
bin(23)
'0b10111'
a<<2#ans=92
92
a<<5#ans=736
736
#right shift(>>):- It converts a number into binary value and add the number of zeros in the left and remove the value after <<symbol
a=9
bin(a)
'0b1001'
9>>2#ans=2
2
a>>3#ans=1
1
#Indexing:-Accessing a value in a particular position.there are two types they are positive ,negative
#positive:- It assign values from 0 to end of the string
a="This is for practice"
a[12]+a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]
'practice'
a[5]+a[6]
'is'
a[0]+a[1]+a[2]+a[3]
'This'
a[8]+a[9]+a[10]
'for'
a="today is thursday"
a[6]+a[7]
'is'
a[9]+a[10]+a[11]+a[12]+a[13]+a[14]+a[15]+a[16]
'thursday'
a[0]+a[1]+a[2]+a[3]+a[4]
'today'
#negative
a[-1]+a[-2]+a[-3]+a[-4]+a[-5]+a[-6]+a[-7]+a[-8]
'yadsruht'
a[-8]+a[-7]+a[-6]+a[-5}+a[-3]+a[-2]+a[-1]
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'thursday'
a[-17]+a[-16]+a[-15]+a[-14]+a[-13]
'today'
a[-14]+a[-13]
'ay'
a[-11]+a[-10]
'is'
#Slicing:- cutting into two parts
a="python"
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'python'
a[0:]
'python'
a[0:2]
'py'
a[3:]
'hon'
a[3:6]
'hon'
a[0:6]
'python'
a="The quick brown fox jumps over the lazy dog"
a[16:18]
'fo'
a[16:19]
'fox'
a[38:]
'y dog'
a[40:]
'dog'
a[4:9]
'quick'
a[10:19]
'brown fox'
a[35:]
'lazy dog'
