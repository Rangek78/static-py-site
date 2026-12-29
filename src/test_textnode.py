import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_dif_text(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a DIFFERENT text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_dif_type(self):
        node = TextNode("", TextType.BOLD, "google.com")
        node2 = TextNode("", TextType.TEXT, "google.com")
        self.assertNotEqual(node, node2)

    def test_dif_link(self):
        node = TextNode("", TextType.BOLD, "google.com")
        node2 = TextNode("", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_repr_no_link(self):
        node = TextNode("This is a text node!!!", TextType.ITALIC)
        self.assertEqual(repr(node), "TextNode(This is a text node!!!, italic, None)")

    def test_repr_with_link(self):
        node = TextNode("This is a text node!!!", TextType.ITALIC, "link.to.webpage")
        self.assertEqual(repr(node), "TextNode(This is a text node!!!, italic, link.to.webpage)")


if __name__ == "__main__":
    unittest.main()
