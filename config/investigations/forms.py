from django import forms
from .models import Case


class CaseForm(forms.ModelForm):
    class Meta:
        model = Case
        fields = [
            "case_number",
            "title",
            "description",
            "date_opened",
            "status",
            "priority",
        ]

        widgets = {
            "date_opened": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"]

        if len(title.strip()) < 5:
            raise forms.ValidationError(
                "The case title must be at least 5 characters long."
            )

        return title