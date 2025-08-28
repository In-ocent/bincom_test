from django import forms
from .models import Ward


class PollUnitForm(forms.Form):
    uniqueid = forms.CharField(
        max_length=50, widget=forms.TextInput(attrs={'class': 'form-control'}))
    ward = forms.ModelChoiceField(queryset=Ward.objects.all(
    ), widget=forms.Select(attrs={'class': 'form-select'}))

    score_PDP = forms.IntegerField(
        min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    score_DPP = forms.IntegerField(
        min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    score_ACN = forms.IntegerField(
        min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    score_PPA = forms.IntegerField(
        min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    score_CDC = forms.IntegerField(
        min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    score_JP = forms.IntegerField(
        min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
