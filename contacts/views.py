from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Contact
import pandas as pd
from datetime import date
from django.http import HttpResponse
from openpyxl import Workbook

# ---------------- CONTACT LIST ----------------

def contacts(request):

    search = request.GET.get("search")

    if search:
        all_contacts = Contact.objects.filter(
            Q(name__icontains=search) |
            Q(city__icontains=search) |
            Q(contact_number__icontains=search) |
            Q(political_party__icontains=search)
        )
    else:
        all_contacts = Contact.objects.all()

    return render(request, "contacts.html", {
        "contacts": all_contacts
    })


# ---------------- ADD CONTACT ----------------

def add_contact(request):

    if request.method == "POST":

        Contact.objects.create(
            name=request.POST.get("name"),
            gender=request.POST.get("gender"),
            designation=request.POST.get("designation"),
            state=request.POST.get("state"),
            city=request.POST.get("city"),
            ward_name=request.POST.get("ward_name"),
            ward_number=request.POST.get("ward_number"),
            special_position=request.POST.get("special_position"),
            political_party=request.POST.get("political_party"),
            contact_number=request.POST.get("contact_number"),
            email=request.POST.get("email"),
            praja_member=request.POST.get("praja_member"),
            fellow=request.POST.get("fellow"),
            meeting_mode=request.POST.get("meeting_mode"),
            meeting_date=request.POST.get("meeting_date") or None,
            minutes=request.POST.get("minutes"),
        )

        return redirect("/contacts/")

    return render(request, "add_contact.html")


# ---------------- EDIT CONTACT ----------------

def edit_contact(request, id):

    contact = get_object_or_404(Contact, id=id)

    if request.method == "POST":

        contact.name = request.POST.get("name")
        contact.gender = request.POST.get("gender")
        contact.designation = request.POST.get("designation")
        contact.state = request.POST.get("state")
        contact.city = request.POST.get("city")
        contact.ward_name = request.POST.get("ward_name")
        contact.ward_number = request.POST.get("ward_number")
        contact.special_position = request.POST.get("special_position")
        contact.political_party = request.POST.get("political_party")
        contact.contact_number = request.POST.get("contact_number")
        contact.email = request.POST.get("email")
        contact.praja_member = request.POST.get("praja_member")
        contact.fellow = request.POST.get("fellow")
        contact.meeting_mode = request.POST.get("meeting_mode")
        contact.meeting_date = request.POST.get("meeting_date") or None
        contact.minutes = request.POST.get("minutes")

        contact.save()

        return redirect("/contacts/")

    return render(request, "edit_contact.html", {
        "contact": contact
    })


# ---------------- DELETE CONTACT ----------------

def delete_contact(request, id):

    contact = get_object_or_404(Contact, id=id)

    contact.delete()

    return redirect("/contacts/")


# ---------------- IMPORT EXCEL ----------------

def import_excel(request):

    if request.method == "POST":

        excel_file = request.FILES["excel_file"]

        df = pd.read_excel(excel_file)

        # Replace NaN with blank strings
        df = df.fillna("")

        for _, row in df.iterrows():

            meeting_date = None

            try:
                if row.get("Day") and row.get("Month") and row.get("Year"):
                    meeting_date = date(
                        int(row["Year"]),
                        int(row["Month"]),
                        int(row["Day"])
                    )
            except:
                meeting_date = None

            Contact.objects.get_or_create(

                name=row.get("Name", ""),
                contact_number=str(row.get("Contact No.", "")),

                defaults={
                    "state": row.get("State", ""),
                    "city": row.get("City", ""),
                    "gender": row.get("Gender", ""),
                    "designation": row.get("Designation", ""),
                    "ward_name": row.get("Ward Name", ""),
                    "ward_number": row.get("Ward Number", ""),
                    "special_position": row.get("Special Position", ""),
                    "political_party": row.get("Political Party", ""),
                    "email": row.get("Email", ""),
                    "praja_member": row.get("Praja Member", ""),
                    "fellow": row.get("Fellows", ""),
                    "meeting_mode": row.get("Mode", ""),
                    "meeting_date": meeting_date,
                    "minutes": row.get("Minutes", ""),
                }

            )

        return redirect("/contacts/")

    return render(request, "import_excel.html")


# ---------------- VIEW CONTACT ----------------

def view_contact(request, id):

    contact = get_object_or_404(Contact, id=id)

    return render(request, "view_contact.html", {
        "contact": contact
    })

def export_excel(request):

    wb = Workbook()
    ws = wb.active
    ws.title = "Contacts"

    ws.append([
        "Name",
        "Gender",
        "Designation",
        "State",
        "City",
        "Ward Name",
        "Ward Number",
        "Special Position",
        "Political Party",
        "Contact Number",
        "Email",
        "Praja Member",
        "Fellow",
        "Meeting Mode",
        "Meeting Date",
        "Minutes",
    ])

    contacts = Contact.objects.all()

    for contact in contacts:

        ws.append([
            contact.name,
            contact.gender,
            contact.designation,
            contact.state,
            contact.city,
            contact.ward_name,
            contact.ward_number,
            contact.special_position,
            contact.political_party,
            contact.contact_number,
            contact.email,
            contact.praja_member,
            contact.fellow,
            contact.meeting_mode,
            str(contact.meeting_date) if contact.meeting_date else "",
            contact.minutes,
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    response["Content-Disposition"] = 'attachment; filename="Praja_Contacts.xlsx"'

    wb.save(response)

    return response