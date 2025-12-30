# 이것을 클래스로 바꾼다면 어떻게 될까?
class Create_Bank:
  def __init__(self, password):
    # password 지정
    self.password = password
    # money 지정
    self.__money = 10000000
  # password에 대해 체크
  def check_bank(self, check_password):
    if(self.password == check_password):
      return self.__money
    else:
      return
  def spent_money(self):
    self.__money -= 100000
    
# 은행 생성
bank = Create_Bank(1234)
# 비밀번호 입력하기
input_password = int(input("비밀번호 입력하세요"))
# 돈을 사용
bank.spent_money()
# 비밀번호가 같은지 확인
check_bank = bank.check_bank(input_password)
# 같으면 반환
print(check_bank)