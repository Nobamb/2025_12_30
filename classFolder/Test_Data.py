import tkinter as tk


# Test_Data 클래스 지정
# label, pady값을 받음, root값도 받음
# 그리고 method로 받음

class Test_Data:
  def __init__(self, label_text, pady_value, root):
    self.label_text = label_text
    self.pady_value = pady_value
    self.root = root
    
  # 메서드 생성(create_label)
  # 메서드를 통해 값을 tkinter로 생성한 창에 적용
  def create_label(self):
    # label생성 
    label = tk.Label(self.root, text = self.label_text)
    # 생성된 label 붙이기
    label.pack(pady = self.pady_value)
    
  