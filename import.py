import mymodule as md

x=md.add(10,20)
print(x)

y=md.person1['age']
print(y)

import platform

c=platform.system()
print(c)

d=dir(platform)
print(d)

from mymodule import add

print(add(30,40))