from django.contrib import admin
from .models import (
    Investigator,
    Case,
    CaseAssignment,
    Evidence,
    Witness,
    CaseWitness,
    CaseUpdate,
)

admin.site.register(Investigator)
admin.site.register(Case)
admin.site.register(CaseAssignment)
admin.site.register(Evidence)
admin.site.register(Witness)
admin.site.register(CaseWitness)
admin.site.register(CaseUpdate)