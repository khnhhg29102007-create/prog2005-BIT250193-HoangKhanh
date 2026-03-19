class Person:
    count = 0

    def __init__(self, name, age):
        if age < 0:
            raise ValueError("Tuổi phải >= 0")

        self._name = name
        self._age = age
        Person.count += 1

    def get_age(self):
        return self._age

    def set_age(self, age):
        if age < 0:
            raise ValueError("Tuổi không hợp lệ")
        self._age = age

    age = property(get_age, set_age)

    def __str__(self):
        return f"Tên: {self._name}, Tuổi: {self._age}"

    def say_hello(self):
        print("Xin chào")

    @classmethod
    def dem(cls):
        return cls.count

    @staticmethod
    def info():
        print("Đây là class Person")

    def __eq__(self, other):
        return self._age == other._age


class Student(Person):
    def __init__(self, name, age, diem):
        super().__init__(name, age)
        self.diem = diem

    def __str__(self):
        return super().__str__() + f", Điểm: {self.diem}"



p1 = Person("Nam", 20)
p2 = Person("An", 20)

print(p1)
p1.say_hello()
print("So sánh:", p1 == p2)
print("Số lượng:", Person.dem())
Person.info()

s1 = Student("Lan", 19, 9)
print(s1)