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

The project implements three types of relational database connections:

1. One-to-many:
   - One Manufacturer can have many Robots.
   - Implemented by ForeignKey from Robot to Manufacturer.

2. One-to-one:
   - One Robot has one RobotProfile.
   - Implemented by OneToOneField from RobotProfile to Robot.

3. Many-to-many:
   - One Robot can belong to many Categories.
   - One Category can contain many Robots.
   - Implemented by ManyToManyField between Robot and Category.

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
- Server-side validation
- Error handling for invalid form input
- Custom CSS design
- Admin panel for database management

## Form validation

The add robot form validates:

- unique slug
- price greater than zero
- release date not in the future
- at least one category selected

After a robot is added, it is saved to the database and immediately appears in the catalog without restarting the server.

## How to run

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver