from django.urls import path
from . import views

urlpatterns = [
    path("", views.contacts, name="contacts"),
    path("add/", views.add_contact, name="add_contact"),
    path("edit/<int:id>/", views.edit_contact, name="edit_contact"),
    path("delete/<int:id>/", views.delete_contact, name="delete_contact"),
    path("view/<int:id>/", views.view_contact, name="view_contact"),
    path("import/", views.import_excel, name="import_excel"),
    path("export/", views.export_excel, name="export_excel"),
]