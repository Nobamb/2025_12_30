class Rainbow:
# 생성자를 받아냄
    def __init__(self, color1, color2, color3, color4, color5, color6, color7):
        self.color1 = color1
        self.color2 = color2
        self.color3 = color3
        self.color4 = color4
        self.color5 = color5
        self.color6 = color6
        self.color7 = color7
# 값들을 각각 출력
    def getColor1(self):
        return self.color1

    def getColor2(self):
        return self.color2

    def getColor3(self):
        return self.color3

    def getColor4(self):
        return self.color4

    def getColor5(self):
        return self.color5

    def getColor6(self):
        return self.color6

    def getColor7(self):
        return self.color7

# 생성자를 받음
rainbow = Rainbow("빨", "주", "노", "초", "파", "남", "보")


print(rainbow.getColor5())
