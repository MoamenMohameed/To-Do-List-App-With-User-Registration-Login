from django.shortcuts import render , HttpResponse ,redirect
from .models import Todo
from django.contrib.auth.models import User
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView , UpdateView , DeleteView , FormView
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth.views import LoginView,LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm




class Register(FormView):
    template_name = 'app/register.html'
    form_class = UserCreationForm
    fields = '__all__'
    redirect_authenticated_user = True
    success_url = reverse_lazy('list')
    
    def form_valid(self, form):
        user = form.save()
        if user is not None:
            login(self.request, user)
        return super(Register,self).form_valid(form)

    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('list')
        return super(Register,self).get(request, *args, **kwargs)
    
    


class CustomLoginView(LoginView):
    model = Todo
    fields = '__all__'
    redirect_authenticated_user = True
    template_name = 'app/login.html'
    def get_success_url(self):
        return reverse_lazy('list')
    

# class CustomLogoutView(LogoutView):
#     def get(self, request, *args, **kwargs):
#         return self.get(request, *args, **kwargs)



class CustomLogoutView(LogoutView):
    next_page = 'login' 
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)


class TodoList(LoginRequiredMixin,ListView):
    model = Todo
    context_object_name = 'tasks'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tasks'] = context['tasks'].filter(user=self.request.user)
        context['count'] = context['tasks'].filter(complete=False).count()
        search = self.request.GET.get('search')
        if search:
            context['tasks'] = context['tasks'].filter(title__icontains=search)  
        search_res = search

        return context    
    
class TodoDetail(LoginRequiredMixin,DetailView):
    model = Todo
    template_name = 'app/detail.html'
    context_object_name = 'task'

class CreateTodo(LoginRequiredMixin,CreateView):
    model = Todo
    fields = ['title', 'description', 'complete']
    template_name = 'app/create_todo.html'
    success_url = reverse_lazy('list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super(CreateTodo).form_valid(form)

class UpdateTodo(LoginRequiredMixin,UpdateView):
    model = Todo
    fields = ['title', 'description', 'complete']
    context_object_name = 'task'
    template_name = 'app/update_todo.html'
    success_url = reverse_lazy('list')
    success_url = reverse_lazy('list')
    
class DeleteTodo(LoginRequiredMixin,DeleteView):
    model = Todo
    template_name = 'app/delete_todo.html'
    context_object_name = 'task'
    success_url = reverse_lazy('list')

    def get_queryset(self):
        owner = self.request.user
        return self.model.objects.filter(user=owner)
