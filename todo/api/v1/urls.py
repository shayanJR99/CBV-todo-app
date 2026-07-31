
from django.urls import include, path
from . import views
from rest_framework.routers import DefaultRouter
# api/v1/urls
app_name = "api-v1"



router = DefaultRouter()
router.register(r'todo', views.TodoModelViewSet , basename='Todo')
urlpatterns = []
urlpatterns += router.urls