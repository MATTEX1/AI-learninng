class Personality:
    def __init__(self, name, age, city):
        print(f'Object {name} created!')
        self.name = name
        self.age = age
        self.city = city

    def introduce(self):
        print(f'hi I am {self.name} . I am {self.age} years old and I am from {self.city} ')

    def say_hello(self):
        print("hi")
        self.smile()

    def say_good_bye(self):
        print('good bye')

    def smile(self):
        print(':)')


# person1 = Personality('ali ', 13, 'tehran')
# person1.say_hello()
# person1.introduce()
# person1.say_good_bye()

