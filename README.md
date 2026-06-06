# Robot Catalog Web Application

This is a Django web application for a university assignment.

## Theme

Robot catalog.

## Main entities

The project contains four main data models:

- Manufacturer
- Category
- Robot
- RobotProfile

## Relationships

The project implements three types of relational database relationships.

### One-to-many

One Manufacturer can have many Robots.

Implemented by:

- `Robot.manufacturer`
- `ForeignKey` from `Robot` to `Manufacturer`

### One-to-one

One Robot has one RobotProfile.

Implemented by:

- `RobotProfile.robot`
- `OneToOneField` from `RobotProfile` to `Robot`

### Many-to-many

One Robot can belong to many Categories, and one Category can contain many Robots.

Implemented by:

- `Robot.categories`
- `ManyToManyField` between `Robot` and `Category`

## Pages

- `/` - home page
- `/robots/` - robot catalog list
- `/robots/<slug>/` - robot detail page
- `/robots/add/` - add new robot form
- `/admin/` - Django admin panel

## Features

- Structured database models
- One-to-one, one-to-many, and many-to-many relationships
- Public catalog pages
- Detail page for each robot
- Web form for adding new robots
- Server-side form validation
- Error handling for invalid form input
- Custom CSS design
- Django admin panel for database management

## Form validation

The add robot form validates:

- robot name is not empty
- slug is unique
- price is greater than zero
- release date is not in the future
- at least one category is selected

After a robot is added, it is saved to the database and immediately appears in the catalog without restarting the server.

## How to run

Clone the repository:

```bash
git clone https://github.com/28y85mbrfh-ux/RobotCatalogWeb.git
cd RobotCatalogWeb
```

Create and activate a virtual environment.

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Run the development server:

```bash
python manage.py runserver
```

Open in browser:

```text
http://127.0.0.1:8000/
```

## Admin panel

Admin panel URL:

```text
http://127.0.0.1:8000/admin/
```

If an admin user is needed, create one with:

```bash
python manage.py createsuperuser
```

Then log in through the admin page.

## Test pages

After running the server, these pages can be checked:

```text
http://127.0.0.1:8000/
http://127.0.0.1:8000/robots/
http://127.0.0.1:8000/robots/spot/
http://127.0.0.1:8000/robots/pepper/
http://127.0.0.1:8000/robots/add/
http://127.0.0.1:8000/admin/
```

## Project structure

```text
RobotCatalogWeb/
├── catalog/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── templates/
│   └── static/
├── config/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```
