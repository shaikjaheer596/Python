class animal:
    def  make_sound(self):
        print("some genneric animal sound")
class DOg(animal):
    def make_sound(self):
        print("Jerry is a dog")
class cat(animal):
    def make_sound(self):
        print("meow!")
animal =[DOg(),cat()]
for animal in animal:
    animal.make_sound()