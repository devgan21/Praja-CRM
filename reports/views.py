from django.shortcuts import render
from contacts.models import Contact
from django.db.models import Count


def reports(request):

    total_contacts = Contact.objects.count()

    total_cities = (
        Contact.objects.exclude(city="")
        .values("city")
        .distinct()
        .count()
    )

    total_parties = (
        Contact.objects.exclude(political_party="")
        .values("political_party")
        .distinct()
        .count()
    )

    total_praja = Contact.objects.filter(
        praja_member__iexact="Yes"
    ).count()

    total_meetings = Contact.objects.exclude(
        meeting_date=None
    ).count()

    party_report = (
        Contact.objects
        .exclude(political_party="")
        .values("political_party")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    city_report = (
        Contact.objects
        .exclude(city="")
        .values("city")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    context = {

        "total_contacts": total_contacts,
        "total_cities": total_cities,
        "total_parties": total_parties,
        "total_praja": total_praja,
        "total_meetings": total_meetings,

        "party_report": party_report,
        "city_report": city_report,

    }

    return render(request, "reports.html", context)