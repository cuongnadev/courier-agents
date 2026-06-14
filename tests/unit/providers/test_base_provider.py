import unittest

from app.providers.base import (
    BaseLLMProvider,
)


class BaseProviderTests(
    unittest.TestCase
):
    def test_base_provider_is_abstract(
        self,
    ):
        with self.assertRaises(
            TypeError
        ):
            BaseLLMProvider()