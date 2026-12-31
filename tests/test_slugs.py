import pytest

from sandbox.slugs import slugify


@pytest.mark.parametrize(
    ("text", "slug"),
    [
        ("Hello, World!", "hello-world"),
        ("  many   spaces ", "many-spaces"),
        ("a--b__c", "a-b-c"),
        ("Route 66", "route-66"),
        ("", ""),
        ("!!!", ""),
    ],
)
def test_slugify(text, slug):
    assert slugify(text) == slug
