def rainbow_closure(color1, color2, color3, color4, color5, color6, color7):
    # 값을 하나씩 출력
    def getColor1():
        return color1

    def getColor2():
        return color2

    def getColor3():
        return color3

    def getColor4():
        return color4

    def getColor5():
        return color5

    def getColor6():
        return color6

    def getColor7():
        return color7

    return getColor1, getColor2, getColor3, getColor4, getColor5, getColor6, getColor7

    # 값을 출력하는 함수들을 모두 지정

# 함수에 파라미터를 모두 지정
color1, color2, color3, color4, color5, color6, color7 = rainbow_closure(
    "빨", "주", "노", "초", "파", "남", "보"
)

print(color5())
