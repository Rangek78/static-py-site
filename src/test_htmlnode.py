import unittest
from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    # HTMLNode
    def test_values(self):
        node = HTMLNode(
            "div",
            "I wish I could read",
        )
        self.assertEqual(
            node.tag,
            "div",
        )
        self.assertEqual(
            node.value,
            "I wish I could read",
        )
        self.assertEqual(
            node.children,
            None,
        )
        self.assertEqual(
            node.props,
            None,
        )
    
    def test_props_to_html_no_props(self):
        node = HTMLNode()
        self.assertEqual("", node.props_to_html())

    def test_props_to_html_full(self):
        node = HTMLNode(props={"href":"https://www.google.com","target": "_blank",})
        self.assertEqual(' href="https://www.google.com" target="_blank"', node.props_to_html())

    def test_repr_empty(self):
        node = HTMLNode()
        self.assertEqual("HTMLNode(None, None, None, None)", repr(node))

    def test_repr_full(self):
        node = HTMLNode("a", "enabled", [], {"href":"https://www.google.com","target": "_blank",})
        self.assertEqual("HTMLNode(a, enabled, [], {'href': 'https://www.google.com', 'target': '_blank'})", repr(node))

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Hello, world!", {"href":"https://www.google.com","target": "_blank",})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com" target="_blank">Hello, world!</a>')

    def test_leaf_to_html_empty(self):
        node = LeafNode("", "")
        self.assertEqual(node.to_html(), "")

    def test_repr_empty(self):
        node = LeafNode("", None)
        self.assertEqual("LeafNode(, None, None)", repr(node))

    def test_repr_full(self):
        node = LeafNode("a", "enabled", {"href":"https://www.google.com","target": "_blank",})
        self.assertEqual("LeafNode(a, enabled, {'href': 'https://www.google.com', 'target': '_blank'})", repr(node))

if __name__ == "__main__":
    unittest.main()
