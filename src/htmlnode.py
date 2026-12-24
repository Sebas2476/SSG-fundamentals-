class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        # Placeholder. Child classes like LeafNode write their own version.
        raise NotImplementedError()

    def props_to_html(self):
        # Turns {"href": "x"} into ' href="x"', ready to go inside a tag
        if not self.props:
            return ""

        result = ""

        # .items() gives each key and value pair, one per loop
        for k, v in self.props.items():
            # Leading space keeps attributes apart from the tag name
            result += f' {k}="{v}"'
        return result

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    # A single tag with text and no children.
    # tag and value are required, but tag can be None.

    def __init__(self, tag, value, props=None):
        # None fills the children slot, since a leaf never has children
        super().__init__(tag, value, None, props)

    def to_html(self):
        # Every leaf needs text
        if not self.value:
            raise ValueError()

        # No tag means plain text with nothing around it
        if self.tag is None:
            return self.value

        # Opening tag with props, then the text, then the closing tag
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"