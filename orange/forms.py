from django import forms

MODEL_CHOICES = [
    ("m30", "30 Minute"),
    ("hourly", "Hourly"),
    ("track_hr", "Track Hourly"),
    ("daily", "Daily"),
]


class UploadFileForm(forms.Form):
    model_name = forms.ChoiceField(
        choices=MODEL_CHOICES,
        label="Select model name",
    )
    file = forms.FileField()
