# Exercise 4.6-3: Predict the matches

Predict what each line prints, then explain why.

```python
import re

print(re.match(r"\d+", "order 42"))
print(re.search(r"\d+", "order 42").group())
print(re.findall(r"<.+>", "<a><b>"))
print(re.findall(r"<.+?>", "<a><b>"))
print(re.split(r"\s*,\s*", "a , b,c"))
```

Hint: think about where `match` anchors and how much `+` takes.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/regular-expressions/ex_regex_3_predict.md`.
