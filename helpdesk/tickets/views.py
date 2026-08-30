from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import RegisterForm, TicketForm, TechnicianTicketUpdateForm, CommentForm
from .models import Ticket, TicketComment
from django.core.mail import send_mail

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'tickets/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'tickets/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_router_view(request):
    """Routes users based on their role."""
    if request.user.is_staff or request.user.groups.filter(name='IT Technicians').exists():
        return redirect('staff_queue')
    return redirect('employee_dashboard')



@login_required
def employee_dashboard(request):
    """Displays tickets submitted by the currently logged-in user."""
    user_tickets = Ticket.objects.filter(created_by=request.user).order_by('-created_at')
    return render(request, 'tickets/employee_dashboard.html', {'tickets': user_tickets})

@login_required
def create_ticket(request):
    """Handles ticket creation for employees."""
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            return redirect('employee_dashboard')
    else:
        form = TicketForm()

    return render(request, 'tickets/create_ticket.html', {'form': form})

@login_required
def ticket_detail(request, ticket_id):
    """View ticket details and conversation for standard employees."""
    ticket = get_object_or_404(Ticket, id=ticket_id)

    # Prevent employees from viewing other users' tickets
    if not request.user.is_staff and ticket.created_by != request.user:
        return redirect('employee_dashboard')

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.ticket = ticket
            comment.author = request.user
            # Standard employees cannot post internal notes
            if not request.user.is_staff:
                comment.is_internal = False
            comment.save()
            return redirect('ticket_detail', ticket_id=ticket.id)
    else:
        comment_form = CommentForm()

    # Filter out internal notes for standard employees
    if request.user.is_staff:
        comments = ticket.comments.all()
    else:
        comments = ticket.comments.filter(is_internal=False)

    return render(request, 'tickets/ticket_detail.html', {
        'ticket': ticket,
        'comments': comments,
        'comment_form': comment_form,
    })




def is_technician(user):
    """Check if user is staff or belongs to IT Technicians group."""
    return user.is_authenticated and (user.is_staff or user.groups.filter(name='IT Technicians').exists())

@user_passes_test(is_technician, login_url='login')
def staff_queue(request):
    """Staff dashboard showing all tickets with filtering options and key metrics."""
    # Base queryset for metrics (unfiltered to show overall counts)
    all_tickets = Ticket.objects.all()

    # Calculate real-time dashboard counts
    metrics = {
        'total': all_tickets.count(),
        'open': all_tickets.filter(status='Open').count(),
        'in_progress': all_tickets.filter(status='In Progress').count(),
        'critical': all_tickets.filter(urgency='Critical').exclude(status='Resolved').count(),
    }

    # Queryset for the table (filtered based on search criteria)
    tickets = all_tickets.order_by('-created_at')

    # Filtering logic
    status_filter = request.GET.get('status')
    urgency_filter = request.GET.get('urgency')
    category_filter = request.GET.get('category')

    if status_filter:
        tickets = tickets.filter(status=status_filter)
    if urgency_filter:
        tickets = tickets.filter(urgency=urgency_filter)
    if category_filter:
        tickets = tickets.filter(category=category_filter)

    context = {
        'tickets': tickets,
        'metrics': metrics,  # <-- Added metrics dictionary here
        'status_choices': Ticket.STATUS_CHOICES,
        'urgency_choices': Ticket.URGENCY_CHOICES,
        'category_choices': Ticket.CATEGORY_CHOICES,
        'selected_status': status_filter,
        'selected_urgency': urgency_filter,
        'selected_category': category_filter,
    }
    return render(request, 'tickets/staff_queue.html', context)

@user_passes_test(is_technician, login_url='login')
def edit_ticket_staff(request, ticket_id):
    """Technician management view including status updates and internal notes."""
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == 'POST':
        # Handle status/assignment update
        if 'update_ticket' in request.POST:
            form = TechnicianTicketUpdateForm(request.POST, instance=ticket)
            if form.is_valid():
                form.save()
                return redirect('staff_queue')
            comment_form = CommentForm()

        # Handle comment post
        elif 'add_comment' in request.POST:
            comment_form = CommentForm(request.POST)
            if comment_form.is_valid():
                comment = comment_form.save(commit=False)
                comment.ticket = ticket
                comment.author = request.user
                comment.save()
                return redirect('edit_ticket_staff', ticket_id=ticket.id)
            form = TechnicianTicketUpdateForm(instance=ticket)
    else:
        form = TechnicianTicketUpdateForm(instance=ticket)
        comment_form = CommentForm()

    comments = ticket.comments.all()

    return render(request, 'tickets/staff_edit_ticket.html', {
        'ticket': ticket,
        'form': form,
        'comments': comments,
        'comment_form': comment_form,
    })