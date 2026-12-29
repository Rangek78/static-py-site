import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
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

if __name__ == "__main__":
    unittest.main()
