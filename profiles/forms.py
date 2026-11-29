from django import forms

from .models import UserProfile


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['display_name']

    def __int__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.field['display_name'].widget.attrs.update(
            {'class': 'form-control'}
        )
