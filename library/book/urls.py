from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import BookViewSet 
router = DefaultRouter()

router.register(r'books', BookViewSet, basename='book')
urlpatterns = [
    path('', include(router.urls)),
]

...
#http://127.0.0.1:8000/api/books/    GET    - Retrieve all books                            200
#http://127.0.0.1:8000/api/books/1/  GET    - Retrieve a specific book by ID 1              2000
#http://127.0.0.1:8000/api/books/    POST   - Create a new book                             201
#http://127.0.0.1:8000/api/books/1/  PUT    - Update a specific book by ID 1              200
#http://127.0.0.1:8000/api/books/1/  DELETE - Delete a specific book by ID 1              204
#http://127.0.0.1:8000/api/books/1/  PATCH  - Partially update a specific book by ID 1      200

#http://127.0.0.1:8000/api/accounts/register/   POST   data (username, password, email)
#http://127.0.0.1:8000/api/accounts/login/      POST   data (username, password) --> refresh, access
#http://127.0.0.1:8000/api/accounts/me/         GET   Authorization - Bearer access_token  --> user data
#http://127.0.0.1:8000/api/accounts/logout/     POST   Authorization - Bearer access_token data (refresh)
# ...

