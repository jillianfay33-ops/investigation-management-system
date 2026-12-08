from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.db import transaction
from .models import Case, Investigator, Evidence, Witness, CaseUpdate, CaseAssignment
from django.shortcuts import redirect
from .forms import CaseForm

def dashboard(request):
    total_cases = Case.objects.count()
    open_cases = Case.objects.filter(status="Open").count()
    closed_cases = Case.objects.filter(status="Closed").count()
    total_investigators = Investigator.objects.count()
    cases_by_status = Case.objects.values("status").annotate(total=Count("case_id")).order_by("status")

    context = {
        "total_cases": total_cases,
        "open_cases": open_cases,
        "closed_cases": closed_cases,
        "total_investigators": total_investigators,
        "cases_by_status": cases_by_status,
    }

    return render(request, "investigations/dashboard.html", context)


def cases_list(request):
    cases = (
        Case.objects
        .all()
        .order_by("-date_opened")
        .prefetch_related(
            "assignments__investigator",
            "case_witnesses__witness"
        )
    )

    return render(request, "investigations/cases.html", {
        "cases": cases
    })


def investigators_list(request):
    investigators = Investigator.objects.all().order_by("last_name")

    return render(request, "investigations/investigators.html", {
        "investigators": investigators
    })

def create_case(request):
    if request.method == "POST":
        form = CaseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("cases")
    else:
        form = CaseForm()

    return render(request, "investigations/create_case.html", {
        "form": form
    })

def edit_case(request, case_id):
    case = get_object_or_404(Case, case_id=case_id)

    if request.method == "POST":
        form = CaseForm(request.POST, instance=case)

        if form.is_valid():
            form.save()
            return redirect("cases")
    else:
        form = CaseForm(instance=case)

    return render(request, "investigations/edit_case.html", {
        "form": form,
        "case": case
    })

def delete_case(request, case_id):
    case = get_object_or_404(Case, case_id=case_id)

    if request.method == "POST":
        case.delete()
        return redirect("cases")

    return render(request, "investigations/delete_case.html", {
        "case": case
    })

def evidence_list(request):
    evidence_items = Evidence.objects.all().order_by("-date_collected")

    return render(request, "investigations/evidence.html", {
        "evidence_items": evidence_items
    })

def witnesses_list(request):
    witnesses = Witness.objects.all().order_by("last_name")
    return render(request, "investigations/witnesses.html", {
        "witnesses": witnesses
    })


def case_updates_list(request):
    if request.method == "POST":
        case_id = request.POST.get("case")
        investigator_id = request.POST.get("investigator")
        notes = request.POST.get("notes", "").strip()

        if case_id and investigator_id and notes:
            CaseUpdate.objects.create(
                case_id=case_id,
                investigator_id=investigator_id,
                notes=notes
            )

            return redirect("/case-updates/")

    updates = CaseUpdate.objects.all().order_by("-update_date")
    cases = Case.objects.all()
    investigators = Investigator.objects.all()

    return render(request, "investigations/case_updates.html", {
        "updates": updates,
        "cases": cases,
        "investigators": investigators
    })


def assignments_list(request):
    assignments = CaseAssignment.objects.all().select_related(
        "case", "investigator"
    ).order_by("-assigned_date")

    return render(request, "investigations/assignments.html", {
        "assignments": assignments
    })

def create_assignment(request):
    if request.method == "POST":
        case_id = request.POST.get("case")
        investigator_id = request.POST.get("investigator")
        assigned_date = request.POST.get("assigned_date")
        notes = request.POST.get("notes")

        with transaction.atomic():
            case = Case.objects.get(case_id=case_id)
            investigator = Investigator.objects.get(
                investigator_id=investigator_id
            )

            CaseAssignment.objects.create(
                case=case,
                investigator=investigator,
                assigned_date=assigned_date
            )

            CaseUpdate.objects.create(
                case=case,
                investigator=investigator,
                notes=notes
            )

        return redirect("assignments")

    cases = Case.objects.all()
    investigators = Investigator.objects.all()

    return render(request, "investigations/create_assignment.html", {
        "cases": cases,
        "investigators": investigators
    })
