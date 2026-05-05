from django.urls import path
from calorie_app.views import *

urlpatterns = [
  path('', user_register, name='registration_page'),
  path('login/', user_login, name='login_page'),
  path('logout/', user_logout, name='logout_page'),
  path('dashboard/', user_dashboard, name='dashboard_page'),
  path('profile/', user_profile, name='profile_page'),
  path('edit-profile/', edit_user_profile, name='edit_user_profile_page'),
  path('calorie/', consume_calorie_list, name='consume_calorie_page'),
  path('add-calorie/', add_calorie, name='add_calorie_page'),
  path('update-calorie/<int:id>/', update_calorie, name='update_calorie_page'),
  path('delete-calorie/<int:id>/', delete_calorie, name='delete_calorie_page'),
]