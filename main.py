
from crud import Crud
from datetime import datetime


class RegistrationApp:

    def __init__(self):
        self.crud = Crud()

    @staticmethod
    def print_line():
        print('=' * 50)

    def menu(self):
        while True:
            self.print_line()
            print('           REGISTRATION SYSTEM')
            self.print_line()
            print('1 - Register a natural person')
            print('2 - Search natural person by CPF')
            print('3 - Search natural person by name')
            print('4 - Update registration')
            print('5 - Delete registration')
            print('0 - Exit')
            self.print_line()

            option = input('Choose an option: ').strip()

            if option == '1':
                self.register_natural_person()

            elif option == '2':
                self.search_natural_person_by_cpf()

            elif option == '3':
                self.search_natural_person_by_name()

            elif option == '4':
                self.update_natural_person()

            elif option == '5':
                self.delete_natural_person()

            elif option == '0':
                print('\nClosing the application...')
                break

            else:
                print('\nInvalid option!')

            input('\nPress ENTER to continue...')

    def register_natural_person(self):
        print('\n--- NATURAL PERSON REGISTRATION ---')

        name = input('Name: ').strip()
        email = input('Email: ').strip()
        cpf = input('CPF: ').strip()
        salary = self.read_float('Salary: ')
        birthday = self.read_date('Date of birth (DD/MM/YYYY): ')

        if not name or not email or not cpf:
            print('Name, email and CPF are required!')
            return

        self.crud.insert(name, email, cpf, salary, birthday)

    def search_natural_person_by_cpf(self):
        print('\n--- SEARCH NATURAL PERSON BY CPF ---')

        cpf = input('Enter CPF: ').strip()

        if not cpf:
            print('Please enter a valid CPF!')
            return

        natural_person = self.crud.get_natural_person_by_cpf(cpf)

        if natural_person:
            self.display_natural_person(natural_person)

    def search_natural_person_by_name(self):
        print('\n--- SEARCH NATURAL PERSON BY NAME ---')

        name = input('Enter name: ').strip()

        if not name:
            print('Please enter a valid name!')
            return

        natural_people = self.crud.get_natural_person_by_name(name)

        if isinstance(natural_people, list):
            for natural_person in natural_people:
                self.display_natural_person(natural_person)
        else:
            print(natural_people)

    def update_natural_person(self):
        print('\n--- UPDATE REGISTRATION ---')

        cpf = input('Enter CPF: ').strip()

        if not cpf:
            print('Please enter a valid CPF!')
            return

        print('\nEnter the new information:')

        name = input('Name: ').strip()
        email = input('Email: ').strip()
        salary = self.read_float('Salary: ')
        birthday = self.read_date('Date of birth (DD/MM/YYYY): ')

        if not name or not email:
            print('Name and email are required!')
            return

        self.crud.update(
            cpf,
            name,
            email,
            salary,
            birthday
        )

    def delete_natural_person(self):
        print('\n--- DELETE NATURAL PERSON ---')

        cpf = input('Enter CPF: ').strip()

        if not cpf:
            print('Please enter a valid CPF!')
            return

        confirmation = input(
            f'Are you sure you want to delete registration {cpf}? (Y/N): '
        ).strip().upper()

        if confirmation == 'Y':
            self.crud.delete(cpf)
        else:
            print('Operation cancelled!')

    @staticmethod
    def display_natural_person(natural_person):
        print('\n' + '-' * 40)
        print(f'ID: {natural_person.id}')
        print(f'CPF: {natural_person.cpf}')
        print(f'Name: {natural_person.person.name}')
        print(f'Email: {natural_person.person.email}')
        print(f'Salary: $ {natural_person.salary:.2f}')
        print(f'Birthday: {natural_person.birthday}')
        print('-' * 40)

    @staticmethod
    def read_int(message):
        while True:
            try:
                return int(input(message))
            except ValueError:
                print('Please enter a valid integer!')

    @staticmethod
    def read_float(message):
        while True:
            try:
                value = input(message).strip().replace(',', '.')
                return float(value)
            except ValueError:
                print('Please enter a valid numeric value!')

    @staticmethod
    def read_date(message):
        while True:
            try:
                value = input(message).strip()
                return datetime.strptime(value, '%d/%m/%Y').date()
            except ValueError:
                print('Invalid date! Use DD/MM/YYYY.')


if __name__ == '__main__':
    app = RegistrationApp()
    app.menu()
