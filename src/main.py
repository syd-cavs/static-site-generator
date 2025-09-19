from textnode import TextNode, TextType

def main():
    text = "random text"
    text_type = TextType.TEXT
    url = None
    node = TextNode(text, text_type, url)
    print(node)
    
main()