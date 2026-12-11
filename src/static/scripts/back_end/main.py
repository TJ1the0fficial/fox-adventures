# web app
import webview

# other
from pathlib import Path

# custom
import logger
import database_handler as dh
import data_driver as dd

SRC = Path(__file__).resolve().parents[3]

# Ends the program and leaves a log. Anything else in the future should be written here.
def end_program(window : webview.Window):
    logger.log("Ending program. Thank you for playing!")
    window.destroy()

def logic(window : webview.Window):
    logger.log("Game booted...")
    # wait for front-end
    logger.log("Have fun!")
    window.evaluate_js("console.log(\"Js works\")")
    dummy_data = dd.dummy_data()
    window._js_api()
    end_program(window=window)
    
if __name__ == "__main__":
    window = webview.create_window("Fox Adventures","./../front_end/main_menu.html")
    # to connect events to webview, type : window.events.event += on_event <- this is a function
    webview.start(logic, window, debug=True) # type: ignore #TODO : remove debug or set to false if not debugging
