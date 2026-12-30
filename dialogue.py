from calculator import add, sub

def say_hello():
    return "你好呀，我是灵枢！"

def handle_text(text, chat):
    if text == "你好":
        print("灵枢：", say_hello())

    elif text.startswith("加"):
        try:
            nums = text.replace("加", "").split()
            a = int(nums[0])
            b = int(nums[1])
            result = add(a, b)
            print(f"灵枢：{a} + {b} = {result}")
        except:
            print("灵枢：格式：加 数字 数字")

    elif text.startswith("减"):
        try:
            nums = text.replace("减", "").split()
            a = int(nums[0])
            b = int(nums[1])
            result = sub(a, b)
            print(f"灵枢：{a} - {b} = {result}")
        except:
            print("灵枢：格式：减 数字 数字")

    elif text == "记录":
        chat.show()

    else:
        print("灵枢：收到：", text)