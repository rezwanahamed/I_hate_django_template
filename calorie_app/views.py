from datetime import date
from django.db.models import Sum
from django.shortcuts import render, redirect
from calorie_app.forms import *
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def user_register(req):
  if req.method == 'POST':
    form_data = RegistrationFrom(req.POST)
    if form_data.is_valid():
      form_data.save()
      messages.success(req, 'User registration successfully')
      return redirect('login_page')
  
  form_data = RegistrationFrom()
  context = {
    'form_data' : form_data,
    'form_title' : 'User Registration',
    'form_button' : 'Register'
  }
  return render(req, 'master/base_form.html', context)


def user_login(req):
  if req.method == 'POST':
    login_form = LoginForm(req,req.POST)
    if login_form.is_valid():
      user = login_form.get_user()
      login(req, user)
      messages.success(req, 'Login successful.')
      return redirect('dashboard_page')
    
  form_data = LoginForm()
  context = {
    'form_data' : form_data,
    'form_title' : 'User Login',
    'form_button' : 'Login'
  }
  return render(req, 'master/base_form.html', context)

def user_logout(req):
  logout(req)
  return redirect('login_page')

@login_required()
def user_dashboard(req):
  context = {}
  try:
    user_info = req.user.user_info
    bmr = round(user_info.bmr, 2)
    today_consumed_calorie_sum = ConsumedCalories.objects.filter(consumed_by=req.user,
                                                             created_at=date.today()
                                                             ).aggregate(
      total_calorie = Sum('calorie')
    )
    today_consumed_calories = ConsumedCalories.objects.filter(consumed_by=req.user, created_at=date.today())
    context = {
      'user_profile' : user_info,
      'bmr' : bmr,
      'today_consumed_calorie_sum' : today_consumed_calorie_sum['total_calorie'] or 0,
      'today_consumed_calories' : today_consumed_calories
    }
  except BasicInfoModel.DoesNotExist:
    pass
  return render(req, 'dashboard.html', context)

def user_profile(req):
  return render(req, 'profile.html')

def edit_user_profile(req):
  try:
    user_profile = BasicInfoModel.objects.get(user = req.user)
  except BasicInfoModel.DoesNotExist:
    user_profile = BasicInfoModel(user = req.user)
  
    # update user data
  if req.method == 'POST':
    form_data = EditUserProfileForm(req.POST, instance=user_profile)
    if form_data.is_valid():
      committed_data = form_data.save(commit=False)
      
      if committed_data.gender == 'Male':
        committed_data.bmr = 88.362 + (13.397 * committed_data.weight) + (4.799 * committed_data.height) - (5.677 * committed_data.age)
      else:
        committed_data.bmr = 447.593 + (9.247 * committed_data.weight) + (3.098 * committed_data.height) - (4.330 * committed_data.age)
      
      committed_data.user = req.user
      committed_data.save()
      messages.success(req,'Profile updated')
      return redirect('profile_page')
  
  form_data = EditUserProfileForm(instance=user_profile)
  context = {
    'form_data' : form_data,
    'form_title' : 'Edit User Profile',
    'form_button' : 'Update Profile'
  }

  return render(req, 'master/base_form.html', context)

def consume_calorie_list(req):
  consumed_calorie = ConsumedCalories.objects.filter(consumed_by=req.user)
  print(consumed_calorie)
  context = {
    'consumed_calorie' : consumed_calorie
  }
  return render(req, 'consume_calorie.html', context)

def add_calorie(req):
  if req.method == 'POST':
    form_data = CalorieIntakeForm(req.POST)
    if form_data.is_valid():
      committed_data = form_data.save(commit=False)
      committed_data.consumed_by = req.user
      committed_data.save()
      messages.success(req, 'Calorie intake added successfully')
      return redirect('consume_calorie_page')
  
  form_data = CalorieIntakeForm()
  context = {
    'form_data' : form_data,
    'form_title' : 'Add Calorie Intake',
    'form_button' : 'Add Calorie Intake'
  }
  return render(req, 'master/base_form.html', context)

def update_calorie(req, id):
  try:
    calorie_instance = ConsumedCalories.objects.get(id=id)
  except ConsumedCalories.DoesNotExist:
    messages.error(req, 'Calorie intake not found')
    return redirect('consume_calorie_page')
  
  if req.method == 'POST':
    form_data = CalorieIntakeForm(req.POST, instance=calorie_instance)
    if form_data.is_valid():
      form_data.save()
      messages.success(req, 'Calorie intake updated successfully')
      return redirect('consume_calorie_page')
  
  form_data = CalorieIntakeForm(instance=calorie_instance)
  context = {
    'form_data' : form_data,
    'form_title' : 'Update Calorie Intake',
    'form_button' : 'Update Calorie Intake'
  }
  return render(req, 'master/base_form.html', context)

def delete_calorie(req, id):
  try:
    ConsumedCalories.objects.get(id=id).delete()
    messages.success(req, 'Calorie intake deleted successfully')
  except ConsumedCalories.DoesNotExist:
    messages.error(req, 'Calorie intake not found')
  
  return redirect('consume_calorie_page')


