from tools import say_hello, add, sub

chat_history = []

print("灵枢已启动，输入「退出」结束")

while True:
    text = input("你说：")
    chat_history.append(text)

    if text == "你好":
        print("灵枢：", say_hello())
    elif text == "退出":
        print("灵枢：再见！")
        break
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
        print("灵枢：当前聊天记录：")
        for i, msg in enumerate(chat_history):
            print(f"{i + 1}. {msg}")
    else:
        print("灵枢：收到：", text)