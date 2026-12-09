class Person:
    def __init__(self, name, born=None, died=None, mom=None, dad=None):
        self.name = name
        self.born = born
        self.died = died
        self.mom = mom
        self.dad = dad
    def __str__(self):
        return f"A person named {self.name}"

julie = Person("Julienne Montreuil", born="1796", died="1833")
agenor = Person("Agenor Ramos", born="1803", died="1846")
marie = Person("Marie Ramos", born="1826", died="1904", mom=julie, dad=agenor)