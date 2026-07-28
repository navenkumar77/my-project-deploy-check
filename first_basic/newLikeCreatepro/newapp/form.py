from django import forms


class ContactForm(forms.Form):

    name = forms.CharField(max_length=500)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)

    def send_email(self):
        # Logic to send email using the form data
        name = self.cleaned_data["name"]
        email = self.cleaned_data["email"]
        message = self.cleaned_data["message"]
        # Implement email sending logic here
        return f"Email sent successfuly from {self.cleaned_data['name']} with email {self.cleaned_data['email']} and message: {self.cleaned_data['message']}            "
