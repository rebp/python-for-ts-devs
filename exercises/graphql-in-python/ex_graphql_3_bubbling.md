# Exercise 10.6-3: Predict a partial result

A blog schema has these types:

```graphql
type User {
  name: String!
  email: String!
}

type Post {
  title: String!
  author: User
}

type Query {
  post(id: ID!): Post
}
```

The resolver for `User.email` raises `Exception("profile service is down")`.
Every other resolver works. A client sends:

```graphql
{
  post(id: "1") {
    title
    author {
      name
      email
    }
  }
}
```

1. Write the response JSON, with `data` and `errors`. The post title is
   "Hello". Which HTTP status does the server usually send?
2. Explain why `author` (and not just `email`) ends up `null`.
3. What changes if `author` is declared as `User!`? And if `post` is also
   non-null?
4. What does the `path` in the error point at?

Hint: a non-null field can’t hold `null`, so the `null` has to go somewhere.

This one is checked by you, not by a test. When you're done, run:

```bash
uv run course.py --done
```

The reference answer is in `solutions/graphql-in-python/ex_graphql_3_bubbling.md`.
