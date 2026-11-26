import datetime as d

now = d.datetime.now()
ex = d.datetime(1970 , 1, 1)

sec = now.timestamp()

print(sec)
print(f"Seconds since January 1 1970 : {sec}" )
""" ex01"""
import datetime as d

now = d.datetime.now()
ex = d.datetime(1970 , 1, 1)
mtn =d.date.today()
sec = now.timestamp()

print(sec)
print(f"Seconds since January 1 1970 : {sec} or {sec:.2e} in scientific annotation \n {mtn}" )