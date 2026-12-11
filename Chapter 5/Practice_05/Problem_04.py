s=set()
s.add(20)
s.add(20.0)
s.add('20')

print((s))

# here 20.0==20 in python so ,in output we get unique values, because the values are numerically equal then datatype doen't matter for comparison operator