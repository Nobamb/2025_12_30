# # 클로저에 대해 설명
# # 은행 비밀번호를 넣으면
# # 비밀번호가 은행 비밀번호와 같을 때 
# # 잔고 출력

# # craete_bank(원본 패스워드를 저장)
# def create_bank(password):
#   # 잔고
#   money = 1000000000 
#   # check_password(비밀번호 점검)
#   def check_password(check_password):
#     if password == check_password:
#       return money
#     else:
#       print("잔고가 다릅니다.")
#       return
#   return check_password

    
# # 1234라는 비밀번호의 은행 생성
# bank = create_bank(1234)
# # 비밀번호 값
# input_password = int(input("비밀번호 입력하세요"))
# # 비밀번호가 같은지 확인
# check_bank = bank(input_password)
# # 같으면 반환
# print(check_bank)


# 이것을 클래스로 바꾼다면 어떻게 될까?

class Create_Bank:
  def __init__(self, password):
    # password 지정
    self.password = password
  # password에 대해 체크
  def check_bank(self, check_password):
    money = 10000000
    if(self.password == check_password):
      return money
    else:
      return
    
    
# 은행 생성
bank = Create_Bank(1234)
# 비밀번호 입력하기
input_password = int(input("비밀번호 입력하세요"))
# 비밀번호가 같은지 확인
check_bank = bank.check_bank(input_password)
# 같으면 반환
print(check_bank)