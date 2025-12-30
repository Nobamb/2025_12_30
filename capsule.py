# # Food 클래스 생성
# class Food:
#   # 생성자
#     def __init__(self, name):
#         # 이름 지정
#         self.__name = name
#     # get을 통해 값을 가져옴
#     def get():
#       return 

# # Food 클래스를 통해 음식 지정
# hotdog = Food("핫도그")

# print(hotdog.__name)

class Example:
  def __init__(self, value):
    self.__value = value
    
  def example_method(self):
    return self.__value
    
    
example = Example(10)
example_value = example.example_method()
print(example_value)