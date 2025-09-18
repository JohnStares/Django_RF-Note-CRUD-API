# Notes API

A simple Django REST Framework API for managing notes with JWT authentication. This is my first Django project exploring the fundamentals of DRF and CRUD operations.

## ✨ Features

   ### 🔐 User Authentication

        User registration

        JWT-based login/logout using DRF Simple JWT

        Token blacklisting on logout

  ###  📝 Note Management

        Create, read, update, and delete notes

        Users can only modify their own notes

        Explore public notes from other users

  ###  🛡️ Security

        Protected endpoints requiring authentication

        Authorization checks to prevent users from modifying others' notes

        Token blacklisting implementation

### 🚀 API Endpoints
Method	Endpoint	Description	Auth Required
POST	/api/register/	Register a new user	No
POST	/api/login/	Login and receive JWT tokens	No
POST	/api/logout/	Logout and blacklist tokens	Yes
GET	/api/notes/	Get all notes for authenticated user	Yes
POST	/api/notes/	Create a new note	Yes
GET	/api/notes/<id>/	Get a specific note	Yes
PUT	/api/notes/<id>/	Update a specific note	Yes
DELETE	/api/notes/<id>/	Delete a specific note	Yes
GET	/api/notes/explore/	Explore notes made by other users	Yes

## 📦 Installation

###    Clone the repository:

bash

git clone https://github.com/JohnStares/Django_RF-Note-CRUD-API
cd notes-api

###    Create and activate a virtual environment:

bash

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

###    Install dependencies:

bash

pip install -r requirements.txt

###    Apply migrations:

bash

python manage.py migrate

###   Create a superuser (optional):

bash

python manage.py createsuperuser

###    Run the development server:

bash

python manage.py runserver

The API will be available at http://localhost:8000/

# 🎯 Usage
## Authentication

 ###   Register a new user:

bash

curl -X POST http://localhost:8000/api/register/ \
  -H "Content-Type: application/json" \
  -d '{"username": "John_Stares", "password": "john123456", "password2": "john123456", "email": "johnstares@gmail.com"}'

###    Login to get JWT tokens:

bash

curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "John_Stares", "password": "john123456"}'

Response will include access and refresh tokens:
json

{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}

## Notes Operations

###    Create a new note (use the access token from login):

bash

curl -X POST http://localhost:8000/api/notes/ \
  -H "Authorization: Bearer <your_access_token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "My First Note", "content": "This is the content of my note."}'

###   Get all notes for the authenticated user:

bash

curl -X GET http://localhost:8000/api/notes/ \
  -H "Authorization: Bearer <your_access_token>"

###    Update a note:

bash

curl -X PUT http://localhost:8000/api/notes/1/ \
  -H "Authorization: Bearer <your_access_token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Title", "content": "Updated content."}'

###    Delete a note:

bash

curl -X DELETE http://localhost:8000/api/notes/1/ \
  -H "Authorization: Bearer <your_access_token>"

###    Explore notes from other users:

bash

curl -X GET http://localhost:8000/api/notes/explore/ \
  -H "Authorization: Bearer <your_access_token>"

###    Logout (blacklist tokens):

bash

curl -X POST http://localhost:8000/api/logout/ \
  -H "Authorization: Bearer <your_access_token>" \
  -H "Content-Type: application/json" \

## 📁 Project Structure


notes-api/
├── main/                           # Main application directory
│   ├── migrations/                # Database migrations
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py                   # Django admin configuration
│   ├── apps.py                    # App configuration
|   ├── auth.py                    # Custom JWTAuthenticator
│   ├── models.py                  # Database models (User, Note, BlacklistedToken)
│   ├── serializers.py             # DRF serializers
│   ├── urls.py                    # Application URL routes
│   ├── utils.py                   # Utility functions
│   └── views.py                   # API views
├── mysite/                        # Project settings directory
│   ├── __init__.py
│   ├── asgi.py                    # ASGI configuration
│   ├── settings.py                # Project settings
│   ├── urls.py                    # Main URL routes
│   └── wsgi.py                    # WSGI configuration
├── requirements.txt               # Project dependencies
├── manage.py                      # Django management script
└── README.md                      # Project documentation
└── LICENSE                        # Project license

## 🛠️ Technologies Used

    Backend Framework: Django 5.x

    API Framework: Django REST Framework

    Authentication: djangorestframework-simplejwt

    Database: SQLite (default, can be configured for others)

    Python Version: 3.13+

## 🔐 Authentication Flow

    User registers with username, email, and password

    User logs in and receives access and refresh JWTs

    Access token is included in the Authorization header for protected requests

    On logout, both tokens are blacklisted to prevent further use

## 🧩 Models
### User Model

    Extended from Django's AbstractUser

    Includes username, email, and password fields

### Note Model

    title: CharField for note title

    content: TextField for note content

    user: ForeignKey to User model

    created_at: DateTimeField for creation timestamp

### ValidTokens Model

    token: JWT token that has been blacklisted

    blacklisted_at: DateTimeField for when token was blacklisted

## 🚧 Development

### Creating Migrations
bash

python manage.py makemigrations

### Admin Interface

Access the Django admin at http://localhost:8000/admin/ to manage users and notes directly.
📝 Example API Responses
Successful Login
json

{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}

### Note Object
json

{
  "id": 1,
  "title": "My First Note",
  "content": "This is the content of my note.",
  "author": 1,
  "created_at": "2023-04-15T10:30:00Z",
  "updated_at": "2023-04-15T10:30:00Z"
}

### 🤝 Contributing

This is my first Django project created to learn about Django REST Framework and CRUD operations. While it's a basic implementation, I welcome feedback and suggestions for improvement!

    Fork the repository

    Create a feature branch (git checkout -b feature/amazing-feature)

    Commit your changes (git commit -m 'Add some amazing feature')

    Push to the branch (git push origin feature/amazing-feature)

    Open a Pull Request

### 📄 License

This project is open source and available under the GNU License.

### 🙏 Acknowledgments

    Django REST Framework team

    Simple JWT package maintainers

    Django community for excellent documentation