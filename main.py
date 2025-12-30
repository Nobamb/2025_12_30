# import tkinter as tk
# # 왜 tk라는 메서드를 호출했을까?
# root = tk.Tk()


# # 왜 매개변수 자리에 할당 연산자(text =)가 있는거지?
# hello_world = tk.Label(root, text="hello world")  
# # hello_world를 적용시켜봄
# hello_world.pack(pady=20)

# # 왜 메서드 이름이 loop가 담겨있을까?
# root.mainloop()



# 같은 코드(하지만 코어한 코드를 적용시킴)
# 라이브러리를 쓰는 것보다는 그것을 활용하여
# 내가 아는 대로 어떻게 적용시킬수 있는지가 더 중요

import tkinter as tk
# ? 왜 굳이 Tk라는 메서드를 호출했을까?
root = tk.Tk()
# ? 왜 매개변수자리에 = 할당연산자가 있는거지?



class Test_Data:
    def __init__(self, label_text, pady_value):
        self.label_text = label_text
        self.pady_value = pady_value

test_date = Test_Data("Hello, Tkinter!", 10)

label = tk.Label(root)


def create_label(text, pady):
    label = tk.Label(root, text=text)
    label.pack(pady=pady)

for _ in range(10):
    create_label(test_data["label_text"], test_data["pady_value"])



label.pack(pady=test_data["pady_value"])
# ? 왜 메서드 이름이 loop 라는 뜻 이 담겨있을까?
root.mainloop()