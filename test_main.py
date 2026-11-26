
import pytest

from datetime import date
from main import RegistrationApp


@pytest.fixture
def app():
    return RegistrationApp()


def test_read_float(monkeypatch, app):
    monkeypatch.setattr('builtins.input', lambda _: '1234,56')

    result = app.read_float('Salary: ')

    assert result == 1234.56


def test_read_date(monkeypatch, app):
    monkeypatch.setattr('builtins.input', lambda _: '12/11/1981')

    result = app.read_date('Birthday: ')

    assert result == date(1981, 11, 12)


def test_read_float_invalid(monkeypatch, app, capsys):
    values = iter(['abc', '123.45'])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    result = app.read_float('Salary: ')

    assert result == 123.45
    assert 'Please enter a valid numeric value!' in capsys.readouterr().out


def test_read_date_invalid(monkeypatch, app, capsys):
    values = iter(['invalid', '12/11/1981'])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    result = app.read_date('Birthday: ')

    assert result == date(1981, 11, 12)
    assert 'Invalid date!' in capsys.readouterr().out


def test_register_natural_person(monkeypatch, app, capsys):
    values = iter([
        'Anderson',
        'anderson@test.com',
        '11122233345',
        '1234.56',
        '12/11/1981'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    app.register_natural_person()

    result = app.crud.get_natural_person_by_cpf('11122233345')

    assert result is not None
    assert result.person.name == 'Anderson'
    assert result.person.email == 'anderson@test.com'
    assert result.cpf == '11122233345'
    assert result.salary == 1234.56
    assert result.birthday == date(1981, 11, 12)


def test_register_without_name(monkeypatch, app, capsys):
    values = iter([
        '',
        'anderson@test.com',
        '11122233345',
        '1234.56',
        '12/11/1981'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    app.register_natural_person()

    assert 'Name, email and CPF are required!' in capsys.readouterr().out


def test_search_natural_person_by_cpf(monkeypatch, app, capsys):
    values = iter(['11122233345'])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    app.search_natural_person_by_cpf()

    output = capsys.readouterr().out

    assert 'SEARCH NATURAL PERSON BY CPF' in output


def test_search_natural_person_by_name(monkeypatch, app, capsys):
    values = iter(['Anderson'])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    app.search_natural_person_by_name()

    output = capsys.readouterr().out

    assert 'SEARCH NATURAL PERSON BY NAME' in output


def test_update_natural_person(monkeypatch, app):
    values = iter([
        '11122233345',
        'Anderson Updated',
        'anderson_updated@test.com',
        '2000.00',
        '12/11/1981'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    app.update_natural_person()

    result = app.crud.get_natural_person_by_cpf('11122233345')

    assert result.person.name == 'Anderson Updated'
    assert result.person.email == 'anderson_updated@test.com'
    assert result.salary == 2000.00


def test_delete_natural_person(monkeypatch, app):
    values = iter([
        '11122233345',
        'Y'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    app.delete_natural_person()

    result = app.crud.get_natural_person_by_cpf('11122233345')

    assert result is None


def test_delete_cancelled(monkeypatch, app, capsys):
    values = iter([
        '11122233345',
        'N'
    ])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(values)
    )

    app.delete_natural_person()

    assert 'Operation cancelled!' in capsys.readouterr().out


def test_display_natural_person(app, capsys):
    class Person:
        name = 'Anderson'
        email = 'anderson@test.com'

    class NaturalPerson:
        id = 1
        cpf = '11122233345'
        person = Person()
        salary = 1234.56
        birthday = date(1981, 11, 12)

    app.display_natural_person(NaturalPerson())

    output = capsys.readouterr().out

    assert 'Anderson' in output
    assert 'anderson@test.com' in output
    assert '11122233345' in output
    assert '1234.56' in output
