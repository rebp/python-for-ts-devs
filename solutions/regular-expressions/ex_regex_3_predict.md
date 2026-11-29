# Exercise 4.6-3: Predict the matches (answer)

```text
None
42
['<a><b>']
['<a>', '<b>']
['a', 'b', 'c']
```

`re.match` only tries at the start of the string, and "order 42" starts with a
letter, so it returns `None`. `re.search` scans the whole string and finds
`42`. `.+` is greedy, so it runs to the last `>`; `.+?` is lazy and stops at
the first `>`. `re.split` cuts at each comma and the spaces around it.
