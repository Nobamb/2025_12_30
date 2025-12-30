# 클로저에 대해 설명
# 은행 비밀번호를 넣으면
# 비밀번호가 은행 비밀번호와 같을 때 
# 잔고 출력

# craete_bank(원본 패스워드를 저장)
def create_bank(password):
  # 잔고
  money = 1000000000
  # check_password(비밀번호 점검)
  def check_password(check_password):
    if password == check_password:
      return money
    else:
      print("잔고가 다릅니다.")
      return