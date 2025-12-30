# # 클로저에 대해 설명
# # 은행 비밀번호를 넣으면
# # 비밀번호가 은행 비밀번호와 같을 때 
# # 잔고 출력


# craete_bank(원본 패스워드를 저장)
def create_bank(password):
  # 잔고
  money = 1000000000 
  # 데이터베이스에서 
  # 비밀번호 가져오기
  # check_password(비밀번호 점검)
  def check_password(check_password):
    if password == check_password:
      return money
    else:
      print("잔고가 다릅니다.")
      return
  # money사용 함수
  def money_spent():
    nonlocal money
    money -= 100000
  # return check_password
  return check_password, money_spent

    
# # 1234라는 비밀번호의 은행 생성
# bank = create_bank(1234)
# # 비밀번호 값
# input_password = int(input("비밀번호 입력하세요"))
# # 돈 사용하기
# bank()
# # 비밀번호가 같은지 확인
# check_bank = bank(input_password)
# # 같으면 반환
# print(check_bank)



# 2개 이상의 클로저일 때

# 함수로 사용시
check,spent = create_bank(1234)
# 비밀번호 값
input_password = int(input("비밀번호 입력하세요"))
# 돈 사용
spent()
# 값 적용
value = check(input_password)
# 출력(비밀번호 대입)
print(value)