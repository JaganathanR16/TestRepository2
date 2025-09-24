# test_popup_window.py
import time
import tkinter as tk
from tkinter import messagebox
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def test_show_popup():
    """
    Shows a Yes/No popup.
    Returns True if Yes is clicked, False if No is clicked.
    """
    root = tk.Tk()
    root.withdraw()
    result = messagebox.askyesno("Confirmation", "Do you want to stay on this page?")
    root.destroy()
    return result

def test_display_timer(driver, seconds=10):
    """
    Injects a draggable countdown timer into the web page using JavaScript.
    """
    js_code = f"""
    function makeDraggable(el) {{
        var pos1 = 0, pos2 = 0, pos3 = 0, pos4 = 0;
        el.onmousedown = dragMouseDown;
        function dragMouseDown(e) {{
            e = e || window.event;
            e.preventDefault();
            pos3 = e.clientX;
            pos4 = e.clientY;
            document.onmouseup = closeDragElement;
            document.onmousemove = elementDrag;
        }}
        function elementDrag(e) {{
            e = e || window.event;
            e.preventDefault();
            pos1 = pos3 - e.clientX;
            pos2 = pos4 - e.clientY;
            pos3 = e.clientX;
            pos4 = e.clientY;
            el.style.top = (el.offsetTop - pos2) + "px";
            el.style.left = (el.offsetLeft - pos1) + "px";
        }}
        function closeDragElement() {{
            document.onmouseup = null;
            document.onmousemove = null;
        }}
    }}

    if (!document.getElementById('selenium_timer')) {{
        var timerDiv = document.createElement('div');
        timerDiv.id = 'selenium_timer';
        timerDiv.style.position = 'fixed';
        timerDiv.style.top = '10px';
        timerDiv.style.left = '10px';
        timerDiv.style.backgroundColor = 'yellow';
        timerDiv.style.color = 'black';
        timerDiv.style.fontSize = '20px';
        timerDiv.style.padding = '10px';
        timerDiv.style.border = '2px solid black';
        timerDiv.style.cursor = 'move';
        document.body.appendChild(timerDiv);
        makeDraggable(timerDiv);
    }}

    var countdown = {seconds};
    var timerInterval = setInterval(function() {{
        document.getElementById('selenium_timer').innerText = 'Time left: ' + countdown + 's';
        countdown--;
        if (countdown < 0) {{
            clearInterval(timerInterval);
            document.getElementById('selenium_timer').innerText = 'Time is up!';
        }}
    }}, 1000);
    """
    driver.execute_script(js_code)

def test_display_message(driver, message="Please stay on this page"):
    """
    Displays a draggable message under the timer on the page.
    """
    js_message = f"""
    function makeDraggable(el) {{
        var pos1 = 0, pos2 = 0, pos3 = 0, pos4 = 0;
        el.onmousedown = dragMouseDown;
        function dragMouseDown(e) {{
            e = e || window.event;
            e.preventDefault();
            pos3 = e.clientX;
            pos4 = e.clientY;
            document.onmouseup = closeDragElement;
            document.onmousemove = elementDrag;
        }}
        function elementDrag(e) {{
            e = e || window.event;
            e.preventDefault();
            pos1 = pos3 - e.clientX;
            pos2 = pos4 - e.clientY;
            pos3 = e.clientX;
            pos4 = e.clientY;
            el.style.top = (el.offsetTop - pos2) + "px";
            el.style.left = (el.offsetLeft - pos1) + "px";
        }}
        function closeDragElement() {{
            document.onmouseup = null;
            document.onmousemove = null;
        }}
    }}

    if (!document.getElementById('selenium_message')) {{
        var messageDiv = document.createElement('div');
        messageDiv.id = 'selenium_message';
        messageDiv.style.position = 'fixed';
        messageDiv.style.top = '60px';
        messageDiv.style.left = '10px';
        messageDiv.style.backgroundColor = 'lightblue';
        messageDiv.style.color = 'black';
        messageDiv.style.fontSize = '16px';
        messageDiv.style.padding = '5px';
        messageDiv.style.border = '1px solid black';
        messageDiv.style.cursor = 'move';
        document.body.appendChild(messageDiv);
        makeDraggable(messageDiv);
    }}
    document.getElementById('selenium_message').innerText = "{message}";
    """
    driver.execute_script(js_message)

def remove_timer_message(driver, delay_ms=2000):
    """
    Removes the timer and message elements from the page after a specified delay (in milliseconds).
    """
    js_code = f"""
    setTimeout(function() {{
        var t = document.getElementById('selenium_timer');
        var m = document.getElementById('selenium_message');
        if(t) t.remove();
        if(m) m.remove();
    }}, {delay_ms});
    """
    driver.execute_script(js_code)

def test_url():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get("https://www.google.com")
    driver.maximize_window()
    print(driver.title)
    time.sleep(2)

    stay_on_page = test_show_popup()

    if stay_on_page:
        print("YES : User chose to stay on the page.")
        test_display_message(driver, message="Please stay on this page for 10 seconds")
        test_display_timer(driver, seconds=10)
        # Call the separate function to remove them after 2 seconds
        remove_timer_message(driver, delay_ms=10000)  # Funcetion called to remove TIMER and Message in the Screen 2000 is 2 second


        time.sleep(12)  # allow time for timer to finish
        driver.quit()
    else:
        print("NO : User chose to exit.")
        driver.quit()

if __name__ == "__main__":
    test_url()

