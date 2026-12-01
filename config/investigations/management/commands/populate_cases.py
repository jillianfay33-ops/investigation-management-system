
from datetime import date, timedelta

from django.core.management.base import BaseCommand
from investigations.models import Case


class Command(BaseCommand):
    help = "Add fictional sample investigation cases"

    def handle(self, *args, **kwargs):

        sample_cases = [
            ("2026-003", "Residential Burglary", "Reported break-in at a private residence."),
            ("2026-004", "Commercial Theft", "Electronic equipment reported missing from a business."),
            ("2026-005", "Vehicle Vandalism", "Multiple vehicles reported damaged in a parking area."),
            ("2026-006", "Fraud Investigation", "Investigation into suspected fraudulent transactions."),
            ("2026-007", "Missing Property", "Personal property reported missing from a residence."),
            ("2026-008", "Identity Theft", "Report involving suspected unauthorized use of personal information."),
            ("2026-009", "Shoplifting Report", "Retail business reported a suspected shoplifting incident."),
            ("2026-010", "Motor Vehicle Theft", "Vehicle reported stolen from a residential street."),
            ("2026-011", "Property Damage", "Damage reported to public property."),
            ("2026-012", "Credit Card Fraud", "Unauthorized credit card transactions reported."),
            ("2026-013", "Package Theft", "Several delivered packages reported missing."),
            ("2026-014", "Business Burglary", "Forced entry reported at a local business."),
            ("2026-015", "Traffic Incident", "Investigation into a reported hit-and-run incident."),
            ("2026-016", "Online Fraud", "Resident reported suspected fraud involving an online purchase."),
            ("2026-017", "Vehicle Break-In", "Personal belongings reported missing from a vehicle."),
            ("2026-018", "Graffiti Investigation", "Graffiti reported on a commercial building."),
            ("2026-019", "Equipment Theft", "Tools and equipment reported missing from a worksite."),
            ("2026-020", "Harassment Report", "Investigation into a reported pattern of unwanted contact."),
            ("2026-021", "Check Fraud", "Business reported suspected fraudulent checks."),
            ("2026-022", "Residential Trespass", "Unauthorized entry reported at a private property."),
            ("2026-023", "Bicycle Theft", "Bicycle reported stolen from a public location."),
            ("2026-024", "Insurance Fraud", "Investigation into a potentially fraudulent insurance claim."),
            ("2026-025", "Office Theft", "Office equipment reported missing from a workplace."),
            ("2026-026", "Suspicious Activity", "Report requiring follow-up investigation."),
            ("2026-027", "Retail Fraud", "Retailer reported suspected fraudulent returns."),
            ("2026-028", "Property Recovery", "Investigation involving recovery of reported stolen property."),
            ("2026-029", "Vehicle Damage", "Vehicle owner reported damage requiring investigation."),
            ("2026-030", "Financial Investigation", "Report involving suspected financial misconduct."),
        ]

        for index, (case_number, title, description) in enumerate(sample_cases):
            Case.objects.get_or_create(
                case_number=case_number,
                defaults={
                    "title": title,
                    "description": description,
                    "date_opened": date.today() - timedelta(days=index),
                    "status": ["Open", "Pending", "Closed"][index % 3],
                    "priority": ["Low", "Medium", "High"][index % 3],
                },
            )

        self.stdout.write(
            self.style.SUCCESS("Sample investigation cases added successfully!")
        )
