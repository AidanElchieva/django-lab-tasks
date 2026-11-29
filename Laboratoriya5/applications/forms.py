from django import forms
from .models import Application


class RegistrationForm(forms.Form):
    full_name = forms.CharField(
        max_length=100,
        label="Ad və soyad"
    )
    email = forms.EmailField(label="Email")
    age = forms.IntegerField(label="Yaş")

    def clean_email(self):
        email = self.cleaned_data["email"]

        if not email.endswith("@azmiu.edu.az"):
            raise forms.ValidationError(
                "Email ünvanı @azmiu.edu.az ilə bitməlidir."
            )

        return email

    def clean_age(self):
        age = self.cleaned_data["age"]

        if age < 16 or age > 100:
            raise forms.ValidationError(
                "Yaş 16 ilə 100 arasında olmalıdır."
            )

        return age

    def clean(self):
        cleaned_data = super().clean()
        full_name = cleaned_data.get("full_name")

        if full_name and len(full_name.strip()) < 3:
            self.add_error(
                "full_name",
                "Ad və soyad ən azı 3 simvoldan ibarət olmalıdır."
            )

        return cleaned_data


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["full_name", "email", "age", "message"]
        labels = {
            "full_name": "Ad və soyad",
            "email": "Email",
            "age": "Yaş",
            "message": "Müraciət mətni",
        }