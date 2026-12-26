# CamelCase to snake_case

Run `python snake_case.py` with Python 3.8 or later. It prints:

```text
HelloWorld -> hello_world
parseHTTPResponse -> parse_http_response
```

`to_snake_case(s)` inserts boundaries before a capital following a lowercase letter or digit and before the final capital in a run when it starts a word. For example, `parseHTTPResponse` splits into `parse`, `HTTP`, and `Response`.

The input is an ASCII identifier. Existing underscores remain intact. Digits stay with the preceding word. This function does not infer boundaries between adjacent all-capital acronyms.

Run `python -B test_snake_case.py -v` from this directory. The two tests cover 13 input/output pairs, idempotence, and the exact two-line program output. No external packages are required.
