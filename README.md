# 🐍 CrudPy

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey?logo=windows&logoColor=white)

**CrudPy** is a command-line CRUD application written in Python for managing natural-person records. It uses SQLite for data persistence and separates the application into models, validation and data-access services, controllers, and a command-line interface.

The project is also a practical example of object-oriented programming concepts such as abstraction, inheritance, encapsulation, properties, and the Singleton pattern.

## Features

- **Create records:** register a natural person with name, email, status, CPF, salary, birth date, and gender.
- **Find by CPF:** retrieve an individual record using its CPF.
- **Search by name:** search records by the beginning of a person's name.
- **Update records:** update the supported personal and employment fields of an existing record.
- **Delete records:** remove a record after confirmation.
- **Input validation:** validate required values, field lengths, email format, CPF format and uniqueness, salary range, birth date, and gender.
- **SQLite persistence:** store data in a local SQLite database.
- **Transactional operations:** use commit and rollback handling in database write operations.

## Technologies

- **Python** — application logic and command-line interface.
- **SQLite 3** — relational database, accessed through Python's built-in `sqlite3` module.
- **Python standard library** — no third-party packages are required by the current source code.

## Project structure

```text
crud_python/
├── controllers/
│   └── controller.py       # Coordinates SQL operations and database access
├── database/
│   ├── database.db         # SQLite database used by the application
│   └── database.sql        # Database schema definition
├── models/
│   └── models.py           # Person, NaturalPerson, and LegalPerson models
├── services/
│   ├── connection.py       # Singleton SQLite connection factory
│   ├── crud.py             # CRUD operations and validation orchestration
│   └── validations.py      # Business and database-backed validations
├── utils/
│   └── validations.py      # Additional validation utilities
├── main.py                 # Command-line application entry point
├── __init__.py
└── README.md
```

## Requirements

- Python **3.12 or later**.
- No external Python packages are currently required.

> The connection code uses the `autocommit` argument of `sqlite3.connect`, which is available in Python 3.12 and later.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/ander1code/crud-py.git
cd crud-py
```

### 2. Run the application

Run the following command from the project root (the directory containing `main.py`):

```bash
python main.py
```

On systems where the Python 3 executable is exposed separately, you can use:

```bash
python3 main.py
```

The application uses the SQLite database at `database/database.db`. The database file is included in the repository archive.

## Command-line menu

When the application starts, it displays the following options:

| Option | Action |
|:---:|---|
| `1` | Register a natural person |
| `2` | Find a person by CPF |
| `3` | Update a natural person |
| `4` | Search people by name prefix |
| `5` | Delete a natural person |
| `0` | Exit the application |

### Natural-person fields

| Field | Description |
|---|---|
| Name | Person's name (5–50 characters) |
| Email | Email address (6–50 characters; must be unique) |
| Active | Record status (`Y` or `N` in the CLI) |
| CPF | 11 numeric digits; must be unique |
| Salary | Numeric value within the application's configured range |
| Birth date | Entered as `DD/MM/YYYY`; validation accepts ages from 18 to 130 years |
| Gender | `M`, `F`, or `O` |

## Design notes

- `Person` is an abstract base class containing common person attributes.
- `NaturalPerson` inherits from `Person` and adds CPF, salary, birthday, and gender.
- `LegalPerson` is also defined as a model and includes a CNPJ property.
- `Crud` and `ConnectionFactory` implement Singleton-style instance reuse.
- The controller uses parameterized SQL statements for database operations.
- The database schema separates common person data (`PERSON`) from natural-person data (`NATURAL_PERSON`) using a foreign key.

## Current scope and limitations

The working command-line CRUD flow is for **natural persons**. Although a `LegalPerson` model and CNPJ validation method are present, a complete legal-person persistence workflow and corresponding database table are not implemented in the current project.

The update flow currently updates the person's name and status, along with salary, birth date, and gender. Email and CPF are not updated by that operation.

## Database schema

The schema is provided in `database/database.sql`. It defines:

- `PERSON`: common fields (`ID`, `NAME`, `EMAIL`, and `STATUS`), including a unique constraint on email.
- `NATURAL_PERSON`: natural-person fields (`PERSON_ID`, `CPF`, `SALARY`, `BIRTHDAY`, and `GENDER`), including a foreign key to `PERSON` and a unique constraint on CPF.

## Contributing

Contributions, suggestions, and bug reports are welcome. Feel free to open an issue or submit a pull request.

## License

No license file is currently included in this repository. Add a `LICENSE` file if you intend to specify how others may use, modify, and distribute this project.
