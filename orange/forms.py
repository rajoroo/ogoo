from django import forms

MODEL_CHOICES = [
    ("hourly", "Hourly"),
    ("m30", "30 Minute"),
    ("m5", "5 Minute"),
]


class UploadFileForm(forms.Form):
    model_name = forms.ChoiceField(
        choices=MODEL_CHOICES,
        label="Select model name",
    )
    file = forms.FileField()
