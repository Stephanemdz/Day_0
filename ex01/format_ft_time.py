"""ex01"""
import datetime as d

now = d.datetime.now()
sec = now.timestamp()

print(
    f"Seconds since January 1, 1970: {sec:,.4f} or {sec:.2e} "
    "in scientific notation"
)
print(now.strftime("%b %d %Y"))

