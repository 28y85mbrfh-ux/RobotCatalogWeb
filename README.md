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

# Robot Catalog Web Application

Это веб-приложение на Django, разработанное для учебного задания.

## Тема проекта

Веб-каталог роботов.

## Основные сущности

В проекте реализованы четыре основные модели данных:

- Manufacturer — производитель роботов
- Category — категория роботов
- Robot — робот
- RobotProfile — технический профиль робота

## Связи между моделями

В проекте реализованы три типа реляционных связей.

### Связь один-ко-многим

Один Manufacturer может иметь много Robot.

Реализация:

- `Robot.manufacturer`
- `ForeignKey` от модели `Robot` к модели `Manufacturer`

### Связь один-к-одному

Один Robot имеет один RobotProfile.

Реализация:

- `RobotProfile.robot`
- `OneToOneField` от модели `RobotProfile` к модели `Robot`

### Связь многие-ко-многим

Один Robot может относиться к нескольким Category, и одна Category может содержать несколько Robot.

Реализация:

- `Robot.categories`
- `ManyToManyField` между моделями `Robot` и `Category`

## Страницы

- `/` - главная страница
- `/robots/` - список роботов
- `/robots/<slug>/` - детальная страница одного робота
- `/robots/add/` - форма добавления нового робота
- `/admin/` - административная панель Django

## Функциональность

- Структурированные модели базы данных
- Связи один-к-одному, один-ко-многим и многие-ко-многим
- Публичные страницы каталога
- Детальная страница для каждого робота
- Веб-форма для добавления нового робота
- Серверная валидация формы
- Обработка ошибок ввода
- Пользовательский CSS-дизайн
- Административная панель Django для управления базой данных

## Валидация формы

Форма добавления робота проверяет:

- имя робота не должно быть пустым
- slug должен быть уникальным
- цена должна быть больше 0
- дата выпуска не может быть в будущем
- должна быть выбрана хотя бы одна категория

После добавления робот сохраняется в базу данных и сразу отображается в каталоге без перезапуска сервера.

## Как запустить проект

Клонировать репозиторий:

```bash
git clone https://github.com/28y85mbrfh-ux/RobotCatalogWeb.git
cd RobotCatalogWeb
```

Создать и активировать виртуальное окружение.

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

Выполнить миграции базы данных:

```bash
python manage.py migrate
```

Запустить сервер разработки:

```bash
python manage.py runserver
```

Открыть в браузере:

```text
http://127.0.0.1:8000/
```

## Административная панель

Адрес административной панели:

```text
http://127.0.0.1:8000/admin/
```

Если нужен пользователь администратора, его можно создать командой:

```bash
python manage.py createsuperuser
```

После этого можно войти через страницу администратора.

## Страницы для проверки

После запуска сервера можно проверить следующие страницы:

```text
http://127.0.0.1:8000/
http://127.0.0.1:8000/robots/
http://127.0.0.1:8000/robots/spot/
http://127.0.0.1:8000/robots/pepper/
http://127.0.0.1:8000/robots/add/
http://127.0.0.1:8000/admin/
```

## Структура проекта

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

# Robot Catalog Web Application

这是一个用于课程作业的 Django 网页应用程序。

## 项目主题

机器人目录网站。

## 主要数据实体

本项目包含四个主要数据模型：

- Manufacturer：机器人制造商
- Category：机器人分类
- Robot：机器人
- RobotProfile：机器人技术档案

## 数据关系

本项目实现了三种数据库关系。

### 一对多关系

一个 Manufacturer 可以拥有多个 Robot。

实现方式：

- `Robot.manufacturer`
- 从 `Robot` 到 `Manufacturer` 的 `ForeignKey`

### 一对一关系

一个 Robot 拥有一个 RobotProfile。

实现方式：

- `RobotProfile.robot`
- 从 `RobotProfile` 到 `Robot` 的 `OneToOneField`

### 多对多关系

一个 Robot 可以属于多个 Category，一个 Category 也可以包含多个 Robot。

实现方式：

- `Robot.categories`
- `Robot` 和 `Category` 之间的 `ManyToManyField`

## 页面

- `/` - 首页
- `/robots/` - 机器人目录列表页
- `/robots/<slug>/` - 单个机器人详情页
- `/robots/add/` - 添加新机器人表单页
- `/admin/` - Django 后台管理页面

## 功能

- 结构化数据库模型
- 一对一、一对多、多对多关系
- 公开的目录浏览页面
- 单个机器人详情页面
- 添加新机器人的网页表单
- 后端表单验证
- 输入错误提示
- 自定义 CSS 页面设计
- Django 后台数据库管理

## 表单验证

添加机器人表单会验证：

- 机器人名称不能为空
- slug 必须唯一
- 价格必须大于 0
- 发布日期不能是未来日期
- 至少选择一个分类

添加成功后，新机器人会保存到数据库，并且无需重启服务器就能立即显示在目录中。

## 运行方法

克隆项目：

```bash
git clone https://github.com/28y85mbrfh-ux/RobotCatalogWeb.git
cd RobotCatalogWeb
```

创建并激活虚拟环境。

Windows PowerShell：

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

安装依赖：

```bash
pip install -r requirements.txt
```

执行数据库迁移：

```bash
python manage.py migrate
```

启动开发服务器：

```bash
python manage.py runserver
```

在浏览器中打开：

```text
http://127.0.0.1:8000/
```

## 后台管理

后台地址：

```text
http://127.0.0.1:8000/admin/
```

如果需要创建管理员账号，执行：

```bash
python manage.py createsuperuser
```

然后通过后台页面登录。

## 测试页面

运行服务器后，可以检查以下页面：

```text
http://127.0.0.1:8000/
http://127.0.0.1:8000/robots/
http://127.0.0.1:8000/robots/spot/
http://127.0.0.1:8000/robots/pepper/
http://127.0.0.1:8000/robots/add/
http://127.0.0.1:8000/admin/
```

## 项目结构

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
