class Mobile:
    def __init__(self):
        pass
    def calllings(self):
        print("invoking Calling functions")

    def sms(self):
        print("Invoking SMs Method")

    def games(self):
        print("Invoking games")

class SamsungZfold(Mobile):
    def camera(self):
        print("capturing")

    def music(self):
        print("Invoking the music method")

    def video_call(self):
        print("Invoking video call method")

Samsung=SamsungZfold()
Samsung.music()
