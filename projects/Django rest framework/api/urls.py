from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter


# ViewSet Configuration
router = DefaultRouter()
router.register('employees', views.EmployeeViewSet, basename='employee')

urlpatterns = [
	path("students/", views.studentsView),
	path("student/<int:pk>/", views.studentDetailView),

	# path("employees/", views.Employees.as_view()),
	# path("employees/<int:pk>/",views.EmployeeDetail.as_view()),

	# ViewSet Configuration
	path('', include(router.urls))
]


