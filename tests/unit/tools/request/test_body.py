import unittest

from app.tools.request.body import (
    describe_request_body,
    parse_request_body,
)


class RequestBodyToolTests(unittest.TestCase):
    def test_parse_json_body(self):
        body = parse_request_body(
            '{"email":"user@example.com"}'
        )

        self.assertEqual(
            body,
            {
                "email": "user@example.com"
            },
        )

    def test_parse_javascript_like_body(self):
        body = parse_request_body(
            "{email:'user@example.com'}"
        )

        self.assertEqual(
            body,
            {
                "email": "user@example.com"
            },
        )

    def test_parse_empty_body(self):
        self.assertEqual(
            parse_request_body(""),
            {},
        )

    def test_describe_request_body(self):
        description = describe_request_body(
            '{"email":"","age":30}'
        )

        self.assertEqual(
            description["body"]["age"],
            30,
        )

        self.assertIn(
            {
                "name": "email",
                "type": "str",
                "empty": True,
            },
            description["fields"],
        )


if __name__ == "__main__":
    unittest.main()