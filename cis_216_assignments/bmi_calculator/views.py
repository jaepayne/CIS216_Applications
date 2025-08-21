"""
BMI Calculator View

This module implements a BMI (Body Mass Index) calculator that:
- Accepts weight in pounds and height in feet/inches
- Converts measurements to metric units using defined constants
- Calculates BMI and determines weight category
- Uses self-documenting variable names following Python conventions
- Includes comprehensive documentation and comments

Sources:
- BMI ranges: World Health Organization (WHO) standards
- Conversion factors: Standard metric-imperial conversion charts
"""

from django.shortcuts import render
from .forms import BMICalculatorForm

# Constants for unit conversions (self-documenting names)
POUNDS_TO_KILOGRAMS = 0.453592
INCHES_TO_METERS = 0.0254
FEET_TO_INCHES = 12

# BMI category thresholds based on WHO standards
BMI_UNDERWEIGHT_THRESHOLD = 18.5
BMI_NORMAL_WEIGHT_MIN = 18.5
BMI_NORMAL_WEIGHT_MAX = 24.9
BMI_OVERWEIGHT_MIN = 25.0
BMI_OVERWEIGHT_MAX = 29.9
BMI_OBESITY_THRESHOLD = 30.0

def calculate_bmi(request):
    """
    View function for BMI calculator.
    
    Handles both GET (form display) and POST (calculation) requests.
    Converts imperial measurements to metric, calculates BMI, and
    determines weight category based on WHO standards.
    
    Args:
        request: Django HttpRequest object
        
    Returns:
        Rendered template with form or results
    """
    if request.method == 'POST':
        # Process form submission
        form = BMICalculatorForm(request.POST)
        print(f"Form submitted with data: {request.POST}")
        print(f"Form is valid: {form.is_valid()}")
        if not form.is_valid():
            print(f"Form errors: {form.errors}")
        
        if form.is_valid():
            # Extract cleaned form data
            weight_pounds = form.cleaned_data['weight_pounds']
            height_feet = form.cleaned_data['height_feet']
            height_inches = form.cleaned_data['height_inches']
            
            print(f"Processing valid form: weight={weight_pounds}, height={height_feet}'{height_inches}\"")
            
            # Convert weight from pounds to kilograms
            weight_kilograms = weight_pounds * POUNDS_TO_KILOGRAMS
            
            # Convert height from feet/inches to total inches, then to meters
            total_height_inches = (height_feet * FEET_TO_INCHES) + height_inches
            height_meters = total_height_inches * INCHES_TO_METERS
            
            # Calculate BMI using the formula: weight (kg) / height (m)²
            bmi_value = weight_kilograms / (height_meters ** 2)
            
            # Round BMI to one decimal place as specified in requirements
            bmi_rounded = round(bmi_value, 1)
            
            # Determine BMI category based on WHO standards
            bmi_category = determine_bmi_category(bmi_rounded)
            
            print(f"BMI calculated: {bmi_rounded}, Category: {bmi_category['name']}")
            
            # Prepare context for result template
            context = {
                'form': form,
                'bmi_value': bmi_rounded,
                'bmi_category': bmi_category,
                'weight_kilograms': round(weight_kilograms, 2),
                'height_meters': round(height_meters, 2),
                'weight_pounds': weight_pounds,
                'height_feet': height_feet,
                'height_inches': height_inches,
                'show_results': True
            }
            
            return render(request, 'bmi_calculator/result.html', context)
    else:
        # Display empty form for GET request
        form = BMICalculatorForm()
    
    # Context for form display
    context = {
        'form': form,
        'show_results': False
    }
    
    return render(request, 'bmi_calculator/calculate.html', context)


def determine_bmi_category(bmi_value):
    """
    Determine BMI category based on WHO standards.
    
    Args:
        bmi_value (float): Calculated BMI value
        
    Returns:
        dict: Dictionary containing category name, description, and color
    """
    if bmi_value < BMI_UNDERWEIGHT_THRESHOLD:
        return {
            'name': 'Underweight',
            'description': 'BMI below 18.5',
            'color': 'warning',
            'icon': 'exclamation-triangle'
        }
    elif BMI_NORMAL_WEIGHT_MIN <= bmi_value <= BMI_NORMAL_WEIGHT_MAX:
        return {
            'name': 'Normal Weight',
            'description': 'BMI between 18.5 and 24.9',
            'color': 'success',
            'icon': 'check-circle'
        }
    elif BMI_OVERWEIGHT_MIN <= bmi_value <= BMI_OVERWEIGHT_MAX:
        return {
            'name': 'Overweight',
            'description': 'BMI between 25.0 and 29.9',
            'color': 'warning',
            'icon': 'exclamation-triangle'
        }
    else:  # bmi_value >= BMI_OBESITY_THRESHOLD
        return {
            'name': 'Obesity',
            'description': 'BMI 30.0 or higher',
            'color': 'danger',
            'icon': 'exclamation-triangle'
        }
