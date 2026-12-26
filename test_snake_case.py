import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SOURCE = Path(__file__).with_name("snake_case.py")
to_snake_case = runpy.run_path(str(SOURCE))["to_snake_case"]


class TestSnakeCase(unittest.TestCase):
    def test_identifiers(self):
        cases = {
            "HelloWorld": "hello_world",
            "parseHTTPResponse": "parse_http_response",
            "camelCase": "camel_case",
            "HTTPServer": "http_server",
            "getURL": "get_url",
            "XMLHttpRequest": "xml_http_request",
            "HTTP": "http",
            "JSON2XML": "json2_xml",
            "version2Value": "version2_value",
            "already_snake_case": "already_snake_case",
            "lower": "lower",
            "X": "x",
            "": "",
        }
        for name, expected in cases.items():
            with self.subTest(name=name):
                self.assertEqual(to_snake_case(name), expected)
                self.assertEqual(to_snake_case(expected), expected)

    def test_example_output(self):
        output = io.StringIO()
        with redirect_stdout(output):
            runpy.run_path(str(SOURCE), run_name="__main__")
        self.assertEqual(
            output.getvalue(),
            "HelloWorld -> hello_world\nparseHTTPResponse -> parse_http_response\n",
        )


if __name__ == "__main__":
    unittest.main()
