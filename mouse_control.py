import pyautogui
import time

# 开启故障保护机制（移动鼠标至屏幕左上角可强制中止）
pyautogui.FAILSAFE = True

def locate_and_click(image_path, confidence=0.8):
    """
    在桌面上寻找指定图像并点击
    """
    try:
        # locateOnScreen 需要 opencv-python
        location = pyautogui.locateOnScreen(image_path, confidence=confidence)
        if location:
            x, y = pyautogui.center(location)
            pyautogui.click(x, y)
            print(f"Clicked at {x}, {y}")
            return True
        else:
            print("Target image not found on screen.")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

# 示例：大圣可以先截取某个图标，存为 icon.png
# 然后通过此脚本进行定位
if __name__ == "__main__":
    # 示例调用
    # locate_and_click('path_to_icon.png')
    print("Mouse control module initialized. Ready for target images.")
