from data.data import Person
from faker import Faker


faker_ru = Faker('ru_RU')


# def generated_person():
#     yield Person(
#         full_name=faker_ru.first_name() + " " + faker_ru.last_name() + " " + faker_ru.middle_name(),
#         email=faker_ru.email(),
#         current_address=faker_ru.address(),
#         permanent_address=faker_ru.address(),
#     )

class GenerateData:

    @property
    def full_name(self):
        return faker_ru.name()

    @property
    def email(self):
        return faker_ru.email()

    @property
    def current_address(self):
        return faker_ru.address()

    @property
    def parent_address(self):
        return faker_ru.address()
