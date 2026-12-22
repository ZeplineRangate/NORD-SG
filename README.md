# Norvinsk District Survival Guide (NORD-SG)

A Django-based equipment database and comparison platform for Escape from Tarkov.

Norvinsk District Survival Guide helps players explore equipment specifications,
compare ammunition performance, and maintain personal collections of
weapons, ammunition, and armor.

Originally developed as an academic term project, NORD-SG combines
relational database design, server-side rendering, user authentication,
and permission-based equipment management.

## Preview

Switch between the HK 416A5, Mosin and M4A1 point clouds on the homepage.

[![NORD-SG homepage with the HK 416A5 point cloud](docs/screenshots/home.png)](docs/screenshots/home.png)

### Equipment and Favorites

Weapons and ammunition are sorted by caliber. Choose 5, 10 or 20 items per page in any catalog.

Select a screenshot to view it at full size.

| Weapons | Ammunition |
|:---:|:---:|
| [![Weapon list sorted by caliber](docs/screenshots/weapons.png)](docs/screenshots/weapons.png) | [![Ammunition statistics and comparison selectors](docs/screenshots/ammunition.png)](docs/screenshots/ammunition.png) |
| **Armor** | **Profile and Favorites** |
| [![Armor cards with class and durability](docs/screenshots/armor.png)](docs/screenshots/armor.png) | [![Demo profile with saved equipment](docs/screenshots/profile.png)](docs/screenshots/profile.png) |

### Ammunition Comparison

[![M995 and M855 compared side by side](docs/screenshots/comparison.png)](docs/screenshots/comparison.png)

### Adding Equipment

Users with permission to add equipment can expand the form below each catalog. The active field turns light blue, just like the search box in the weapons preview.

<details>
<summary>View the Add Armor form</summary>

[![Add Armor form with the Name field focused](docs/screenshots/add-armor.png)](docs/screenshots/add-armor.png)

</details>

## Features

### Equipment Database

Browse and search three categories of equipment.

| Category | Specifications |
|---|---|
| Weapons | Caliber, fire rate, ergonomics, vertical and horizontal recoil |
| Ammunition | Caliber, penetration, damage, armor damage, muzzle velocity |
| Armor | Armor class, durability, plate support, protection areas |

Each equipment entry has a dedicated detail page containing its
specifications and description.

### Search and Filtering

- Search weapons and armor by name.
- Filter weapons and armor by category.
- Search ammunition by name or caliber.
- Perform case-insensitive partial keyword searches.

### Ammunition Comparison

Compare two ammunition types side by side to evaluate differences
in damage, penetration, armor damage, and muzzle velocity.

### User Accounts and Personalization

- User registration and authentication
- Editable user profiles and nicknames
- Persistent equipment favorites
- Dedicated profile page with categorized collections
- User role display

### Equipment Management

- Equipment creation and deletion
- Django model-level permissions
- Server-side form validation
- Django administration interface

## Technology Stack

| Layer | Technology |
|---|---|
| Language | Python |
| Backend | Django 6.1 |
| Frontend | HTML5, CSS3, Django Templates |
| Database | SQLite |
| Data Access | Django ORM |
| Authentication | Django Authentication System |
| Configuration | django-environ |
| Version Control | Git |

## Architecture and Design

NORD-SG follows Django's Model-Template-View (MTV) architecture.

- **Models** define equipment entities, user profiles, and relationships.
- **Templates** render equipment listings, detail pages, and user interfaces.
- **Views** handle HTTP requests, form validation, database queries,
  and application logic.

### Database Design

The application contains seven custom database models.

| Model | Responsibility |
|---|---|
| UserProfile | Extends the authentication user with an optional nickname |
| Armor | Stores armor specifications and protection information |
| Ammunition | Stores ammunition and ballistic statistics |
| Weapon | Stores weapon specifications |
| ArmorFavorite | Associates users with saved armor |
| AmmunitionFavorite | Associates users with saved ammunition |
| WeaponFavorite | Associates users with saved weapons |

User profiles use a one-to-one relationship with Django's configured
user model.

Favorites are implemented through dedicated association models,
allowing each relationship to store its creation timestamp.

Database-level unique constraints prevent users from saving the same
equipment entry more than once.

### Query Optimization

The profile view uses Django's `select_related()` to retrieve favorite
records and their associated equipment in a single query per category.

This reduces additional database queries when rendering collections
and avoids the N+1 query problem for these relationships.

### Authentication and Authorization

The application uses Django's built-in authentication framework
for account registration, login, and access control.

Authenticated users can manage their profiles and personal favorites.

Equipment management uses Django's model-level permission system.
State-changing operations such as deleting equipment and toggling
favorites are restricted to POST requests.

## Getting Started

### Prerequisites

- Python 3.12 or 3.13 recommended
- Git
- pip

SQLite is included with standard Python installations.
No separate database server is required.

### 1. Clone the Repository

```bash
git clone https://github.com/ZeplineRangate/NORD-SG.git
cd NORD-SG
```

### 2. Create a Virtual Environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file from the provided example.

**Windows (PowerShell)**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

Generate a local secret key.

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Replace the placeholder in `.env` with the generated value.

```dotenv
SECRET_KEY=your-generated-secret-key
```

Keep the `.env` file private and exclude it from version control.

### 5. Initialize the Database

Apply database migrations.

```bash
python manage.py migrate
```

Load the included demonstration dataset.

```bash
python manage.py loaddata equipment
```

The initial dataset contains 13 equipment entries.

| Category | Records |
|---|---:|
| Weapons | 5 |
| Ammunition | 4 |
| Armor | 4 |

The fixture contains equipment records only.
User accounts and personal favorites are excluded.

### 6. Create an Administrator Account (Optional)

```bash
python manage.py createsuperuser
```

Follow the prompts to configure an administrator account.

### 7. Start the Development Server

```bash
python manage.py runserver
```

Open the application in your browser.

- [Application](http://127.0.0.1:8000/)
- [Administration](http://127.0.0.1:8000/admin/)

## Project Structure

| Path | Purpose |
|---|---|
| `armor/models.py` | Database models and constraints |
| `armor/views.py` | Request handling and application logic |
| `armor/forms.py` | Form definitions and validation |
| `armor/urls.py` | Application URL routing |
| `armor/admin.py` | Administration configuration |
| `armor/templates/` | Server-rendered HTML templates |
| `armor/static/` | Stylesheets and static assets |
| `armor/fixtures/` | Demonstration dataset |
| `armor/migrations/` | Database schema migrations |
| `termproject/` | Django project configuration |
| `.env.example` | Environment configuration template |
| `requirements.txt` | Python dependencies |

## Potential Improvements

- Expand the equipment database.
- Implement weapon and armor comparison.
- Add automated tests for authentication and permissions.
- Improve responsive layouts and mobile accessibility.
- Introduce pagination for larger equipment collections.

## Disclaimer

NORD-SG is an unofficial educational project.

Escape from Tarkov and related game content belong to their
respective owners. This project is not affiliated with or endorsed
by Battlestate Games.

The application is currently intended for local development
and demonstration purposes.
