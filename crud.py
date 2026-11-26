
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import create_engine, select
from sqlalchemy.exc import SQLAlchemyError


class Crud:
    __instance = None
    __engine = create_engine("sqlite:///database.db")

    def __new__(cls):
        if cls.__instance is None:
            cls.__instance = super(Crud, cls).__new__(cls)
        return cls.__instance

    def insert(self, name, email, cpf, salary, birthday):
        from models import Person, NaturalPerson

        try:
            with Session(Crud.__engine) as session:
                person = Person(name=name, email=email)
                session.add(person)
                session.flush()

                natural_person = NaturalPerson(
                    person=person,
                    cpf=cpf,
                    salary=salary,
                    birthday=birthday
                )

                session.add(natural_person)
                session.commit()

            print('Successfully inserted.')

        except SQLAlchemyError as e:
            print(f'Error inserting: {e}')

        except Exception as e:
            print(f'Unexpected error: {e}')

    def get_natural_person_by_cpf(self, cpf):
        from models import NaturalPerson

        try:
            with Session(Crud.__engine) as session:
                query = (
                    select(NaturalPerson)
                    .options(joinedload(NaturalPerson.person))
                    .where(NaturalPerson.cpf == cpf)
                )

                natural_person = session.scalars(query).first()

                if natural_person:
                    return natural_person

                print('Not found!')
                return None

        except SQLAlchemyError as e:
            print(f'Error getting by CPF: {e}')
            return None

        except Exception as e:
            print(f'Unexpected error: {e}')
            return None

    def get_natural_person_by_name(self, name):
        from models import Person, NaturalPerson

        try:
            with Session(Crud.__engine) as session:
                query = (
                    select(NaturalPerson)
                    .join(NaturalPerson.person)
                    .options(joinedload(NaturalPerson.person))
                    .where(Person.name.startswith(name))
                )

                natural_people = session.scalars(query).all()

                if natural_people:
                    return natural_people

                return 'Not found!'

        except SQLAlchemyError as e:
            print(f'Error getting by name: {e}')
            return []

        except Exception as e:
            print(f'Unexpected error: {e}')
            return []

    def update(self, cpf, name, email, salary, birthday):
        from models import NaturalPerson

        try:
            with Session(Crud.__engine) as session:
                natural_person = session.scalars(
                    select(NaturalPerson)
                    .options(joinedload(NaturalPerson.person))
                    .where(NaturalPerson.cpf == cpf)
                ).first()

                if not natural_person:
                    print('Not found!')
                    return

                natural_person.person.name = name
                natural_person.person.email = email
                natural_person.salary = salary
                natural_person.birthday = birthday

                session.commit()

                print('Successfully updated.')

        except SQLAlchemyError as e:
            print(f'Error updating: {e}')

        except Exception as e:
            print(f'Unexpected error: {e}')

    def delete(self, cpf):
        from models import NaturalPerson

        try:
            with Session(Crud.__engine) as session:
                natural_person = session.scalars(
                    select(NaturalPerson)
                    .options(joinedload(NaturalPerson.person))
                    .where(NaturalPerson.cpf == cpf)
                ).first()

                if not natural_person:
                    print('Not found!')
                    return

                person = natural_person.person

                session.delete(natural_person)
                session.delete(person)

                session.commit()

                print('Successfully deleted.')

        except SQLAlchemyError as e:
            print(f'Error deleting: {e}')

        except Exception as e:
            print(f'Unexpected error: {e}')
