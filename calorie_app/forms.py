from django import forms
from calorie_app.models import *
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

class RegistrationFrom(UserCreationForm):
   class Meta:
     model =  User
     fields = ['username', 'email']
     
class LoginForm(AuthenticationForm):
    pass
  
class EditUserProfileForm(forms.ModelForm):
  class Meta:
    model = BasicInfoModel
    fields = '__all__'
    exclude = ['user', 'bmr']
    
class CalorieIntakeForm(forms.ModelForm):
  class Meta:
    model = ConsumedCalories
    fields = '__all__'
    exclude = ['consumed_by', 'created_at']