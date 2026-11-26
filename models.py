from sqlalchemy import (
    String,
    Integer,
    Date,
    DateTime,
    Numeric,
    ForeignKey,
    UniqueConstraint,
    CheckConstraint,
    create_engine,
    select,
)

from sqlalchemy.orm import (
    DeclarativeBase,
    Session,
    Mapped,
    relationship,
    mapped_column,
    validates,
    object_session,
)

from datetime import date, datetime
import re

engine = create_engine("sqlite:///database.db", echo=True)

def get_birthday_default():
    today = date.today()
    return date((today.year - 18), today.month, today.day)

class Base(DeclarativeBase):
    pass

class Person(Base):
    id:Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement='auto')
    name:Mapped[str] = mapped_column(String(50), nullable=False)
    email:Mapped[int] = mapped_column(String(50), nullable=False)
    created_at:Mapped[date] = mapped_column(DateTime, default=datetime.now, nullable=False)
    updated_at:Mapped[date] = mapped_column(DateTime, onupdate=datetime.now, nullable=True)
    natural_person:Mapped['NaturalPerson'] = relationship(back_populates='person')
    
    @validates('email')
    def validate_email(self, key, value):
        email = value
        if not re.fullmatch(pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', string=email):
            raise ValueError('Invalid e-mail.')
        
        session = object_session(self)
        query = select(Person).filter_by(email=email)
        
        if self.id:
            query = query.where(Person.id != self.id)
        
        if session:
            person = session.scalars(query).first()
        else:
            with Session(engine) as session:
                person = session.scalars(query).first()
        
        if person:
            raise ValueError('E-mail already is registered.')
        
        return email
    

    __tablename__ = 'PERSON'
    
    __table_args__ = (
        UniqueConstraint('email', name='unq_person_email'),
        CheckConstraint('updated_at >= created_at', name='chk_person_updated_at')
    )
    
class NaturalPerson(Base):
    id:Mapped[int] = mapped_column(ForeignKey('PERSON.id'), primary_key=True)
    cpf:Mapped[str] = mapped_column(String(11), nullable=False)
    birthday:Mapped[date] = mapped_column(Date, default=get_birthday_default, nullable=False)
    salary:Mapped[float] = mapped_column(Numeric(12,2), nullable=False)
    person:Mapped['Person'] = relationship(back_populates='natural_person')
    
    @validates('cpf')
    def validate_cpf(self, key, value):
        cpf = value
        if not cpf.isdigit():
            raise ValueError('Invalid CPF.')
        session = object_session(self)
        query = select(NaturalPerson).filter_by(cpf=cpf)
        
        if self.id:
            query = query.where(NaturalPerson.id != self.id)
        
        if session:
            person = session.scalars(query).first()
        else:
            with Session(engine) as session:
                person = session.scalars(query).first()
        
        if person:
            raise ValueError('CPF already is registered.')
        
        return cpf
    
    __tablename__ = 'NATURAL_PERSON'
    
    __table_args__ = (
        UniqueConstraint("cpf", name='unq_natural_person_cpf'),
        CheckConstraint("salary >= 0.00 and salary <= 9999999999.99", name='chk_naturaperson_salary'),
    )
    

Base.metadata.create_all(engine)