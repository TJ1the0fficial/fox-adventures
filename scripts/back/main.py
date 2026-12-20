import webview

def logic():
    print("Hello World!")

if __name__ == "__main__":
    window = webview.create_window(title="Fox Adventures : Welcome",url="../front/index.html")
    webview.start(func=logic())
