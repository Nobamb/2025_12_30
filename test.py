# tkinter 가져오기
import tkinter as tk

# Test_Data 가져오기
from classFolder.Test_Data import Test_Data

# 창 불러오기(root)
root = tk.Tk()

# 불러온 창 설정


root.title("테스트")
root.geometry("800x500")


# Test_Data 적용
test_data = Test_Data("텍스트", 20, root)

# create_label 적용
test_data.create_label()

# 실행
root.mainloop()
