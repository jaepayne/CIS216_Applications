from django import forms

class BMICalculatorForm(forms.Form):
    """
    Form for BMI Calculator that collects weight in pounds and height in feet/inches.
    
    This form follows Django form conventions and will be styled with crispy forms
    and Bootstrap 5 for a modern, responsive user interface.
    """
    
    weight_pounds = forms.FloatField(
        label='Weight (pounds)',
        min_value=1.0,
        max_value=1000.0,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter weight in pounds',
            'step': '0.1'
        }),
        help_text='Enter your weight in pounds (e.g., 150.5)'
    )
    
    height_feet = forms.IntegerField(
        label='Height (feet)',
        min_value=1,
        max_value=10,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Feet',
            'min': '1',
            'max': '10'
        }),
        help_text='Enter the feet portion of your height'
    )
    
    height_inches = forms.IntegerField(
        label='Height (inches)',
        min_value=0,
        max_value=11,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Inches',
            'min': '0',
            'max': '11'
        }),
        help_text='Enter the inches portion of your height (0-11)'
    )
    
    def clean(self):
        """
        Custom validation to ensure height inches doesn't exceed 11.
        """
        cleaned_data = super().clean()
        height_feet = cleaned_data.get('height_feet')
        height_inches = cleaned_data.get('height_inches')
        
        if height_feet is not None and height_inches is not None:
            if height_inches >= 12:
                raise forms.ValidationError(
                    "Height inches cannot be 12 or greater. Use feet instead."
                )
        
        return cleaned_data
