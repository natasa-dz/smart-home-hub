class PeopleCounter:
    def __init__(self):
        self.count = 0

    def person_entered(self):
        self.count += 1
        print(f"Person ENTERED. In the object: {self.count}")

    def person_exited(self):
        if self.count > 0:
            self.count -= 1
        print(f"Person EXITED. In the object: {self.count}")

    def get_count(self):
        return self.count
