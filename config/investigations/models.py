from django.db import models


class Investigator(models.Model):
    investigator_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    badge_number = models.CharField(max_length=20, unique=True)
    rank = models.CharField(max_length=50)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Case(models.Model):
    case_id = models.AutoField(primary_key=True)
    case_number = models.CharField(max_length=30, unique=True)
    title = models.CharField(max_length=150)
    description = models.TextField()
    date_opened = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=[
            ("Open", "Open"),
            ("Pending", "Pending"),
            ("Closed", "Closed"),
        ],
        default="Open"
    )
    priority = models.CharField(
        max_length=20,
        choices=[
            ("Low", "Low"),
            ("Medium", "Medium"),
            ("High", "High"),
        ],
        default="Medium"
    )

    def __str__(self):
        return self.case_number



class CaseAssignment(models.Model):
    assignment_id = models.AutoField(primary_key=True)

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    investigator = models.ForeignKey(
        Investigator,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    assigned_date = models.DateField()

    class Meta:
        unique_together = ("case", "investigator")

    def __str__(self):
        return f"{self.investigator} - {self.case}"


class Evidence(models.Model):
    evidence_id = models.AutoField(primary_key=True)

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name="evidence"
    )

    evidence_type = models.CharField(max_length=100)
    description = models.TextField()
    date_collected = models.DateField()
    storage_location = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.evidence_type} - {self.case}"

class Witness(models.Model):
    witness_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    contact_information = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class CaseWitness(models.Model):
    case_witness_id = models.AutoField(primary_key=True)

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name="case_witnesses"
    )

    witness = models.ForeignKey(
        Witness,
        on_delete=models.CASCADE,
        related_name="case_witnesses"
    )

    interview_date = models.DateField(null=True, blank=True)

    statement_status = models.CharField(
        max_length=20,
        choices=[
            ("Not Started", "Not Started"),
            ("Scheduled", "Scheduled"),
            ("Completed", "Completed"),
        ],
        default="Not Started"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["case", "witness"],
                name="unique_case_witness"
            )
        ]


class CaseUpdate(models.Model):
    update_id = models.AutoField(primary_key=True)

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name="updates"
    )

    investigator = models.ForeignKey(
        Investigator,
        on_delete=models.CASCADE,
        related_name="updates"
    )

    update_date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField()

    def __str__(self):
        return f"Update for {self.case.case_number}"




# Create your models here.

