import os
from django.http import FileResponse, Http404
from django.urls import path
from api import views as api_views

FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'Frontend')

def serve_frontend(request, filename='index.html'):
    filepath = os.path.join(FRONTEND_DIR, filename)
    if os.path.exists(filepath):
        return FileResponse(open(filepath, 'rb'))
    raise Http404

urlpatterns = [
    path('api/freelancers/', api_views.freelancer_list),
    path('api/freelancers/add/', api_views.freelancer_add),
    path('api/freelancers/update/<str:id>/', api_views.freelancer_update),
    path('api/freelancers/delete/<str:id>/', api_views.freelancer_delete),

    path('api/clients/', api_views.client_list),
    path('api/clients/add/', api_views.client_add),
    path('api/clients/update/<str:id>/', api_views.client_update),
    path('api/clients/delete/<str:id>/', api_views.client_delete),

    path('api/projects/', api_views.project_list),
    path('api/projects/add/', api_views.project_add),
    path('api/projects/update/<str:id>/', api_views.project_update),
    path('api/projects/delete/<str:id>/', api_views.project_delete),

    path('api/bids/', api_views.bid_list),
    path('api/bids/add/', api_views.bid_add),
    path('api/bids/update/<str:id>/', api_views.bid_update),
    path('api/bids/delete/<str:id>/', api_views.bid_delete),

    path('api/contracts/', api_views.contract_list),
    path('api/contracts/add/', api_views.contract_add),
    path('api/contracts/update/<str:id>/', api_views.contract_update),
    path('api/contracts/delete/<str:id>/', api_views.contract_delete),

    path('api/dashboard/stats/', api_views.dashboard_stats),

    path('', lambda r: serve_frontend(r, 'index.html'), name='home'),
    path('<str:filename>', serve_frontend, name='frontend'),
]
