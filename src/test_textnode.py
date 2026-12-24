import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):

    def test_eq(self):                                              #Testcase #1 - comapring between two nodes (text Types Bold)
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):                                          #Testcase #2 - Comparing between two nodes (text type (bold) Link type (link) )
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is not a text node", TextType.LINK, "https://github.com/")
        self.assertNotEqual(node, node2)
        

    def test_eq_URL(self):                                         #Testcase #3 - comparing two links (same links) 
        node = TextNode("This is a URL link", TextType.LINK, "https://www.boot.dev/dashboard")
        node2 = TextNode("This is a URL link", TextType.LINK, "https://www.boot.dev/dashboard")
        self.assertEqual(node, node2)

    def test_not_eq_URL(self):                                     #Testcase #4 - comparing two (that are not same)
        node = TextNode("This is a URL link", TextType.LINK, "https://www.boot.dev/dashboard")
        node2 = TextNode("This is a URL link", TextType.LINK, "https://github.com/")
        self.assertNotEqual(node, node2)


if __name__ == "__main__":
    unittest.main()
