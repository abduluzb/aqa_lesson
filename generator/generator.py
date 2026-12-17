from data.data import Person
from faker import Faker


faker_ru = Faker('ru_RU')

class GenerateData:

    @property
    def first_name(self):
        return faker_ru.first_name()
    @property
    def full_name(self):
        return faker_ru.name()
    @property
    def last_name(self):
        return faker_ru.last_name()
    @property
    def age(self):
        return faker_ru.random_int(18,99)
    @property
    def salary_person(self):
        return faker_ru.random_int(1000000,99999999)
    @property
    def email(self):
        return faker_ru.email()
    @property
    def current_address(self):
        return faker_ru.address()

    @property
    def parent_address(self):
        return faker_ru.address()
    @property
    def department(self):
        return faker_ru.job()

