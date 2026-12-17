from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_router_view, name='dashboard'),
    
    # Employee Routes
    path('employee/dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('ticket/new/', views.create_ticket, name='create_ticket'),
    path('ticket/<int:ticket_id>/', views.ticket_detail, name='ticket_detail'),
    
    # Staff / IT Technician Routes
    path('staff/queue/', views.staff_queue, name='staff_queue'),
    path('staff/ticket/<int:ticket_id>/edit/', views.edit_ticket_staff, name='edit_ticket_staff'),
]