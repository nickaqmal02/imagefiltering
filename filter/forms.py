from django import forms

class OutputPixelsForm(forms.Form):
    kernel_size = forms.IntegerField(
        min_value=1, 
        max_value=10,  # Reasonable limit
        label="Kernel Size",
        help_text="Enter kernel size (e.g., 2, 3, 4, 5, etc.)"
    )
    
    # We'll use a dynamic field for pixel values
    # But since Django forms are static, we'll handle pixel values differently
    
    def clean_kernel_size(self):
        size = self.cleaned_data['kernel_size']
        if size < 1:
            raise forms.ValidationError("Kernel size must be at least 1")
        if size > 10:  # Prevent huge forms
            raise forms.ValidationError("Kernel size cannot exceed 10")
        return size