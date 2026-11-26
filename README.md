# 🐍 CRUD SQLAlchemy

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-D71F00?logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Alembic](https://img.shields.io/badge/Migrations-Alembic-6BA81E)
![Pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)

**CRUD SQLAlchemy** is a Python command-line application for managing natural-person records using SQLAlchemy ORM and SQLite. It demonstrates object-relational mapping, declarative models, entity relationships, database sessions, data validation, and transactional CRUD operations.

## ✨ Features

- **Create records:** register natural persons with name, email, CPF, salary, and date of birth.
- **Search by CPF:** retrieve an individual record using its unique CPF.
- **Search by name:** find records using a name-prefix search.
- **Update records:** modify personal and employment information.
- **Delete records:** remove registrations with confirmation.
- **Data validation:** validate email format, email uniqueness, CPF format, CPF uniqueness, and salary constraints.
- **Automatic timestamps:** track record creation and updates.
- **Relational mapping:** establish relationships between `Person` and `NaturalPerson`.
- **SQLite persistence:** store application data in a local relational database.
- **Automated tests:** test application operations and input-handling methods with Pytest.

## 🛠️ Technologies

- **Python 3** — application logic and object-oriented programming.
- **SQLAlchemy ORM 2.x** — declarative mapping, relationships, database sessions, and SQL queries.
- **SQLite 3** — relational database for persistent storage.
- **Alembic** — database migration infrastructure.
- **Pytest** — automated testing framework.

## 📁 Project structure

```text
crud_sqlalchemy/
├── migrations/
│   ├── versions/
│   │   └── 0e9a184156da_create_table.py
│   ├── env.py
│   └── script.py.mako
├── alembic.ini
├── crud.py              # Database operations and CRUD services
├── database.db          # SQLite database
├── main.py              # Command-line application
├── models.py            # SQLAlchemy ORM models and validations
├── requirements.txt     # Project dependencies
├── test_main.py         # Automated application tests
└── README.md
```

## 🚀 Getting started

### 1. Clone the repository

```bash
git clone https://github.com/ander1code/crud_sqlalchemy.git
cd crud_sqlalchemy
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

The application uses SQLite for persistence. SQLAlchemy creates the database tables through `Base.metadata.create_all(engine)` when the models module is initialized.

## 📋 Command-line menu

The application provides the following operations:

| Option | Action |
|:---:|---|
| `1` | Register a natural person |
| `2` | Search a natural person by CPF |
| `3` | Search natural persons by name |
| `4` | Update a registration |
| `5` | Delete a registration |
| `0` | Exit the application |

### Natural-person fields

| Field | Description |
|---|---|
| ID | Primary key associated with the person record |
| Name | Person's name |
| Email | Unique email address |
| CPF | Unique 11-digit numeric identifier |
| Salary | Numeric value with two decimal places |
| Birthday | Date of birth in `DD/MM/YYYY` format |

## 🧩 SQLAlchemy ORM implementation

The project uses SQLAlchemy's declarative mapping system to represent relational database tables as Python classes.

### Declarative models

The `models.py` module defines:

- **Base:** inherits from `DeclarativeBase` and provides the foundation for ORM models.
- **Person:** represents common personal information, including name, email, and timestamps.
- **NaturalPerson:** represents natural-person-specific information, including CPF, salary, and birthday.

### Entity relationships

The models establish a bidirectional one-to-one relationship between `Person` and `NaturalPerson`, using SQLAlchemy's `relationship()` and `back_populates`.

The `NaturalPerson.id` column also acts as a foreign key referencing `Person.id`, implementing a shared-primary-key relationship.

### Data mapping

The project uses SQLAlchemy 2.x typed declarative mapping:

- `Mapped` for Python type annotations.
- `mapped_column()` for database column definitions.
- `DeclarativeBase` for model inheritance.
- `relationship()` for entity associations.

### Database sessions and queries

The `crud.py` module implements database operations using:

- `Session` for database session management.
- `select()` for SQLAlchemy-style queries.
- `joinedload()` for eager loading of related entities.
- `session.add()` for inserting records.
- `session.flush()` for synchronizing pending changes.
- `session.commit()` for transaction persistence.
- `session.delete()` for record removal.

Database sessions are managed using Python's context manager syntax.

### Validation and constraints

The ORM models implement application-level and database-level validation.

**Email validation**
- Regular-expression validation for email format.
- Database-backed uniqueness verification.
- `UniqueConstraint` on the email column.

**CPF validation**
- Numeric-only validation.
- Database-backed uniqueness verification.
- `UniqueConstraint` on the CPF column.

**Salary validation**
- `CheckConstraint` restricting salary to the configured numeric range.

Additional model features include automatic creation timestamps, update timestamps, and a default birthday corresponding to an age of 18 years.

## 🧪 Automated testing

The project uses Pytest to validate application behavior.

Run the test suite:

```bash
pytest -v
```

The tests cover:

- Numeric and date input conversion.
- Invalid input handling.
- Natural-person registration.
- CPF and name search operations.
- Registration updates.
- Registration deletion.
- Deletion cancellation.
- Record display.

The tests also use Pytest fixtures, `monkeypatch` for input simulation, and `capsys` for capturing console output.

## 🗃️ Database migrations

Alembic configuration and migration infrastructure are included in the project.

The repository contains an initial migration revision, but its `upgrade()` and `downgrade()` functions are currently empty. Table creation is therefore handled by SQLAlchemy's `Base.metadata.create_all(engine)` rather than by an implemented Alembic migration.

## 🎯 Learning objectives

This project provides practical experience with:

- Python object-oriented programming.
- SQLAlchemy ORM and declarative mapping.
- Relational database modeling.
- One-to-one entity relationships.
- Database sessions and transaction management.
- SQL query construction using `select()`.
- Eager loading with `joinedload()`.
- Model validation and database constraints.
- SQLite integration.
- Automated testing with Pytest.
- Database migration concepts with Alembic.

## 🤝 Contributing

Suggestions, improvements, and contributions are welcome. Feel free to open an issue or submit a pull request.

## 📄 License

No license file is currently included in this repository. A `LICENSE` file should be added to define the terms under which the project may be used, modified, and distributed.
