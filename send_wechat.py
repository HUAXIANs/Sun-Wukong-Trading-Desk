from pywinauto.application import Application
import time

def send_wechat_message(target_name, message):
    try:
        # Connect to the running WeChat instance
        # Ensure WeChat is already running and logged in
        app = Application(backend="uia").connect(path="C:\\Program Files\\Tencent\\Weixin\\Weixin.exe")
        window = app.window(title="微信")
        window.set_focus()
        
        # Search for contact
        search_box = window.child_window(title="搜索", control_type="Edit")
        search_box.click_input()
        search_box.type_keys(target_name, with_spaces=True)
        time.sleep(1)
        search_box.type_keys("{ENTER}")
        
        # Send message
        input_box = window.child_window(title="输入", control_type="Edit")
        input_box.type_keys(message, with_spaces=True)
        input_box.type_keys("{ENTER}")
        print(f"Message sent to {target_name}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    send_wechat_message("Nexaura", "测试信息：系统指令已送达。")
