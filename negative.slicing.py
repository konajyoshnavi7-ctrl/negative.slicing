Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #negative slicing
>>> a="work hard until you succeed"
>>> a[-1:-7]
''
>>> a[-1:-8]
''
>>> a[-1]
'd'
>>> a[-1:8]
''
>>> a[-1:-8:-1][::-1]
'succeed'
>>> a[-8:-1]
' succee'
>>> a[-9:-1}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
>>> a[-9:-1]
'u succee'
>>> a[-9:-0]
''
>>> a[-7]
's'
>>> a[-7:]
'succeed'
