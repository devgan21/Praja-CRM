from django.shortcuts import render
from contacts.models import Contact


def home(request):

    total_contacts = Contact.objects.count()

    total_cities = Contact.objects.values("city").distinct().count()

    total_parties = Contact.objects.values("political_party").distinct().count()

    total_praja_members = Contact.objects.filter(
        praja_member__iexact="Yes"
    ).count()

    return render(request, "dashboard.html", {
        "total_contacts": total_contacts,
        "total_cities": total_cities,
        "total_parties": total_parties,
        "total_praja_members": total_praja_members,
    })