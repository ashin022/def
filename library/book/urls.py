from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import BookViewSet, UserViewSet, PermissionDemoViewSet
router = DefaultRouter()

router.register('books', BookViewSet) # http://127.0.0.1:8000/api/books/
router.register('accounts', UserViewSet, basename='accounts') # http://127.0.0.1:8000/api/accounts/
router.register('demo', PermissionDemoViewSet, basename='demo') # 
urlpatterns=[
    path('', include(router.urls)) # http://127.0.0.1:8000/api/
]


# http://127.0.0.1:8000/api/books        GET    - Retreive all books                    200
# http://127.0.0.1:8000/api/books/1/     GET    - Retreive the book with id 1         200
# http://127.0.0.1:8000/api/books/       POST   - Add a book to the database           201
# http://127.0.0.1:8000/api/books/1/     PUT    - Updates the book with id 1          200
# http://127.0.0.1:8000/api/books/1/     PATCH  - Updates the book partially with id 1  200
# http://127.0.0.1:8000/api/books/1/     DELETE - Removes the book with id 1          204

# http://127.0.0.1:8000/api/accounts/register/  POST  data (username, password, email)
# http://127.0.0.1:8000/api/accounts/login/     POST  data (username, password) --> refresh, access
# http://127.0.0.1:8000/api/accounts/me/        GET   Authorization - Bearer access_token --> user data
# http://127.0.0.1:8000/api/accounts/logout/    POST  Authorization - Bearer access_token data (refresh)