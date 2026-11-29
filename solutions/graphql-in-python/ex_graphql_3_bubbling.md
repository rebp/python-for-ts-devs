# Exercise 10.6-3: Predict a partial result (answer)

```json
{
  "data": {
    "post": {
      "title": "Hello",
      "author": null
    }
  },
  "errors": [
    {
      "message": "profile service is down",
      "locations": [{ "line": 5, "column": 7 }],
      "path": ["post", "author", "email"]
    }
  ]
}
```

1. The status is usually 200. The request itself was valid and ran, so the
   server returns a result. The failure is reported inside the body.
2. `email` is `String!`, so it can’t be `null`. The error moves up to the
   nearest field that may be `null`. `author` is nullable, so it becomes
   `null`, and `name` is lost with it. `post` and `title` are untouched.
3. If `author` were `User!`, the error would move up again, to `post`. If
   `post` were also non-null, `data` itself would be `null`.
4. `path` points at the field that failed, not at the field that became
   `null`, so you can find the broken resolver.

`graphql_sync` returns this as an `ExecutionResult` with `data` and
`errors`. It never raises the resolver’s exception, so check
`result.errors` in tests.
