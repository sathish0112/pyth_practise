class vehicle :
    #constructor
    def __init__(self,speed):
        self.__speed = speed
    
    #methods
    def increase_speed(self,inc):
        self.__speed = self.__speed + inc
        print(self.__speed)

    def decrease_speed(self,dec):
        self.__speed = self.__speed - dec
        print(self.__speed)

ferrai = vehicle(200)
ferrai.increase_speed(90)
ferrai.decrease_speed(80)
ferrai.increase_speed(100)
ferrai.decrease_speed(50)