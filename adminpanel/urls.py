from django.urls import path
from django.views.generic import RedirectView

from . import views


urlpatterns = [
    path('', RedirectView.as_view(url='/adminpanel/users', permanent=False)),
    path('users', views.users, name='users'),
    path('deposits', views.deposits, name='deposits'),
    path('withdrawals', views.withdrawals, name='withdrawals'),
    path('transactions', views.transactions, name='transactions'),
    path('settings', views.settings_view, name='settings'),
    path('payments', views.payments, name='payments'),
    path('logs', views.logs, name='logs'),
]