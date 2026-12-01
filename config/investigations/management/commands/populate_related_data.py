
from datetime import date

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from investigations.models import (
    Case,
    Investigator,
    Witness,
    CaseWitness,
    Evidence,
    CaseUpdate,
    CaseAssignment,
)


class Command(BaseCommand):
    help = "Populate the database with sample investigation data"

    @transaction.atomic
    def handle(self, *args, **options):
        sample_investigators = [
            ("Emily", "Davis", "DEMO-201", "Detective"),
            ("Michael", "Wilson", "DEMO-202", "Senior Detective"),
            ("Sophia", "Taylor", "DEMO-203", "Sergeant"),
            ("Daniel", "Anderson", "DEMO-204", "Detective"),
            ("Olivia", "Thomas", "DEMO-205", "Lieutenant"),
            ]
        for first, last, badge, rank in sample_investigators:
            Investigator.objects.get_or_create(
                badge_number=badge,
                defaults={
                    "first_name": first,
                    "last_name": last,
                    "rank": rank,
                    "email": f"{badge.lower()}@example.com",
                    },
                    )
        cases = list(Case.objects.order_by("case_id"))
        investigators = list(Investigator.objects.order_by("investigator_id"))


        if not cases:
            raise CommandError("Please create at least one case first.")

        if not investigators:
            raise CommandError("Please create at least one investigator first.")

        today = date.today()

        # Create 10 fictional witnesses
        witness_names = [
            ("Alex", "Morgan"),
            ("Taylor", "Reed"),
            ("Jordan", "Parker"),
            ("Casey", "Brooks"),
            ("Riley", "Carter"),
            ("Morgan", "Hayes"),
            ("Jamie", "Foster"),
            ("Avery", "Bennett"),
            ("Drew", "Collins"),
            ("Cameron", "Price"),
        ]

        witnesses = []

        for i, (first, last) in enumerate(witness_names, start=1):
            witness, _ = Witness.objects.get_or_create(
                first_name=first,
                last_name=last,
                contact_information=f"witness{i}@example.com",
            )
            witnesses.append(witness)

        # Connect a witness to every case
        statuses = ["Completed", "Scheduled", "Not Started"]
        for i, case in enumerate(cases):
            witness = witnesses[i % len(witnesses)]
            
            CaseWitness.objects.get_or_create(
                case=case,
                witness=witness,
                defaults={
                    "interview_date": today,
                    "statement_status": statuses[i % len(statuses)],
                    },
            )

        # Create 20 evidence records
        evidence_types = [
            "Photograph", "Fingerprint", "Digital Evidence",
            "Document", "Physical Evidence"
        ]

        for i in range(20):
            case = cases[i % len(cases)]
            evidence_type = evidence_types[i % len(evidence_types)]
            description = (
                f"Sample {evidence_type.lower()} collected "
                f"during investigation {i + 1}."
            )

            Evidence.objects.get_or_create(
                case=case,
                evidence_type=evidence_type,
                description=description,
                defaults={
                    "date_collected": today,
                    "storage_location": f"Evidence Locker {i + 1}",
                },
            )

        # Create 20 case updates
        for i in range(20):
            case = cases[i % len(cases)]
            investigator = investigators[i % len(investigators)]
            notes = (
                f"Investigation progress update {i + 1}: "
                "Follow-up activities and findings recorded."
            )

            CaseUpdate.objects.get_or_create(
                case=case,
                investigator=investigator,
                notes=notes,
            )

        # Assign an investigator to every case
        for i, case in enumerate(cases):
            investigator = investigators[i % len(investigators)]
            
            CaseAssignment.objects.get_or_create(
                case=case,
                investigator=investigator,
                defaults={"assigned_date": today},
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Sample data population completed successfully!"
            )
        )
