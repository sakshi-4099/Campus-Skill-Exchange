
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q

from .models import Skill, ExchangeRequest


def home(request):
    search = request.GET.get('search', '')

    skills = Skill.objects.all().order_by('-id')

    if search:
        skills = skills.filter(
            Q(skill_name__icontains=search) |
            Q(student_name__icontains=search) |
            Q(category__icontains=search)
        )

    return render(request, 'skills/home.html', {
        'skills': skills,
        'search': search
    })


@login_required
def add_skill(request):
    if request.method == 'POST':
        skill_name = request.POST.get('skill_name', '').strip()
        category = request.POST.get('category', '').strip()
        description = request.POST.get('description', '').strip()
        level = request.POST.get('level', '').strip()
        skill_type = request.POST.get('skill_type', 'Teaching').strip()

        if not skill_name or not category or not description:
            messages.error(request, 'Please fill in all required fields.')
            return redirect('add_skill')

        Skill.objects.create(
            student_name=request.user.username,
            skill_name=skill_name,
            category=category,
            description=description,
            level=level,
            skill_type=skill_type
        )

        messages.success(request, 'Skill added successfully!')
        return redirect('home')

    return render(request, 'skills/add_skill.html')


@login_required
def request_skill(request, skill_id):
    skill = get_object_or_404(Skill, id=skill_id)

    if request.method == 'POST':
        message = request.POST.get('message', '').strip()

        if skill.student_name == request.user.username:
            messages.error(request, 'You cannot request your own skill.')

        elif not message:
            messages.error(request, 'Please enter a message.')

        else:
            ExchangeRequest.objects.create(
                skill=skill,
                requester_name=request.user.username,
                message=message
            )

            messages.success(request, 'Request sent successfully!')

    return redirect('home')


@login_required
def dashboard(request):
    my_skills = Skill.objects.filter(
        student_name=request.user.username
    )

    my_requests = ExchangeRequest.objects.filter(
        requester_name=request.user.username
    ).select_related('skill')

    received_requests = ExchangeRequest.objects.filter(
        skill__student_name=request.user.username
    ).select_related('skill')

    return render(request, 'skills/dashboard.html', {
        'my_skills': my_skills,
        'my_requests': my_requests,
        'received_requests': received_requests
    })


@login_required
def update_request(request, request_id, action):
    if request.method == 'POST':

        exchange_request = get_object_or_404(
            ExchangeRequest,
            id=request_id,
            skill__student_name=request.user.username
        )

        if action == 'accept':
            exchange_request.status = 'Accepted'

        elif action == 'reject':
            exchange_request.status = 'Rejected'

        else:
            messages.error(request, 'Invalid action.')
            return redirect('dashboard')

        exchange_request.save()

        messages.success(request, 'Request updated successfully!')

    return redirect('dashboard')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'skills/register.html', {
        'form': form
    })


@login_required
def user_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

    return redirect('dashboard')
