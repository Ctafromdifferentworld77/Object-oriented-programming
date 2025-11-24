class Piano:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    def play_note(self,note):
        return f"Playing {note} on the {self.brand} "
    def show_info(self):
        return f"This Piano is a {self.color} {self.brand}"
p1=Piano("Yamaha","Black")
p2=Piano("Casio","White")
print(p1.show_info())
print(p1.play_note("C"))
print(p2.show_info())
print(p2.play_note("G"))