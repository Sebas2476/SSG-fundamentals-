import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
            node = TextNode("This is a text node", TextType.BOLD)
            node2 = TextNode("This is not a text node", TextType.LINK, "https://github.com/")
            self.assertNotEqual(node, node2)
        

    def test_eq_URL(self):
        node = TextNode("This is a URL link", TextType.LINK, "https://www.boot.dev/dashboard")
        node2 = TextNode("This is a URL link", TextType.LINK, "https://www.boot.dev/dashboard")
        self.assertEqual(node, node2)

    def test_not_eq_URL(self):
        node = TextNode("This is a URL link", TextType.LINK, "https://www.boot.dev/dashboard")
        node2 = TextNode("This is a URL link", TextType.LINK, "https://github.com/")
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
