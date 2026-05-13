from django.shortcuts import render, HttpResponse
from .forms import OutputPixelsForm
import math

# Create your views here.
def say_hello(request):
    return HttpResponse("hai")

def welcome(request):
    return render(request, "filter/main.html")

def lesson(request):
    return render(request,"filter/lesson.html")

def simulator(request):
    return render(request,"filter/simulator.html")

def averaging(request):
    return render(request,"filter/averagingoption.html")

def weighted(request):
    return render(request,"filter/weightedoption.html")

def calculationtype(request):
    return render(request, "filter/calculationtype.html")
# Delete this function:
# def averagingcalc(request):
#     return render(request, "filter/averagingcalc.html")

# Keep only this one:
import random
import numpy as np  # Optional, for more control
def average_filter_calculator(request):
    result_data = None
    
    if request.method == 'POST':
        # Get the input method
        input_method = request.POST.get('input_method')  # 'manual' or 'random'
        
        # Get filter dimensions (rows and columns)
        filter_rows = request.POST.get('filter_rows')
        filter_cols = request.POST.get('filter_cols')
        
        if filter_rows and filter_cols:
            filter_rows = int(filter_rows)
            filter_cols = int(filter_cols)
            num_pixels = filter_rows * filter_cols
            
            # Collect pixel values based on input method
            pixel_values = []
            
            if input_method == 'manual':
                # Manual entry - collect from form
                for i in range(num_pixels):
                    pixel_key = f'pixel_{i}'
                    if pixel_key in request.POST:
                        value = request.POST.get(pixel_key)
                        if value:
                            pixel_values.append(int(value))
            
            elif input_method == 'random':
                # Random generation
                image_type = request.POST.get('image_type')  # 'bgr' or 'grayscale'
                
                if image_type == 'bgr':
                    # BGR range: 0-255 for each channel
                    # For average filter, we need single values, so we'll average the channels
                    for i in range(num_pixels):
                        # Generate random BGR values
                        b = random.randint(0, 255)
                        g = random.randint(0, 255)
                        r = random.randint(0, 255)
                        # Convert to grayscale-like value using weighted average
                        # Or you can use just one channel for simplicity
                        pixel_value = (r + g + b) // 3  # Average of BGR
                        pixel_values.append(pixel_value)
                
                elif image_type == 'grayscale':
                    # Grayscale range: 0-255
                    for i in range(num_pixels):
                        pixel_value = random.randint(0, 255)
                        pixel_values.append(pixel_value)
            
            # Calculate if we have all pixels
            if len(pixel_values) == num_pixels and num_pixels > 0:
                total = sum(pixel_values)
                fraction = 1 / num_pixels
                result = total * fraction
                
                result_data = {
                    'filter_rows': filter_rows,
                    'filter_cols': filter_cols,
                    'num_pixels': num_pixels,
                    'fraction': fraction,
                    'pixel_values': pixel_values,  # Store for display
                    'total': total,
                    'result': result,
                    'input_method': input_method,
                    'image_type': request.POST.get('image_type', 'N/A'),
                }
    
    return render(request, 'filter/averagingcalc.html', {
        'result_data': result_data
    })



import math
from django.shortcuts import render

import random
from django.shortcuts import render

def weighted_calculation(request):
    result_data = None
    
    if request.method == 'POST':
        # Get input method (manual or random)
        input_method = request.POST.get('input_method')
        
        # Get kernel size choice
        kernel_choice = request.POST.get('kernel_choice')
        
        if kernel_choice:
            kernel_choice = int(kernel_choice)
            
            # Define Gaussian kernels (pre-normalized weights)
            if kernel_choice == 1:
                size = 3
                weights = [
                    [1/16, 2/16, 1/16],
                    [2/16, 4/16, 2/16],
                    [1/16, 2/16, 1/16]
                ]
                kernel_name = "3×3 Gaussian Kernel"
                
            elif kernel_choice == 2:
                size = 5
                weights = [
                    [1/273, 4/273, 7/273, 4/273, 1/273],
                    [4/273, 16/273, 26/273, 16/273, 4/273],
                    [7/273, 26/273, 41/273, 26/273, 7/273],
                    [4/273, 16/273, 26/273, 16/273, 4/273],
                    [1/273, 4/273, 7/273, 4/273, 1/273]
                ]
                kernel_name = "5×5 Gaussian Kernel"
                
            else:  # choice == 3
                size = 7
                weights = [
                    [0/1003, 0/1003, 1/1003, 2/1003, 1/1003, 0/1003, 0/1003],
                    [0/1003, 3/1003, 13/1003, 22/1003, 13/1003, 3/1003, 0/1003],
                    [1/1003, 13/1003, 59/1003, 97/1003, 59/1003, 13/1003, 1/1003],
                    [2/1003, 22/1003, 97/1003, 159/1003, 97/1003, 22/1003, 2/1003],
                    [1/1003, 13/1003, 59/1003, 97/1003, 59/1003, 13/1003, 1/1003],
                    [0/1003, 3/1003, 13/1003, 22/1003, 13/1003, 3/1003, 0/1003],
                    [0/1003, 0/1003, 1/1003, 2/1003, 1/1003, 0/1003, 0/1003]
                ]
                kernel_name = "7×7 Gaussian Kernel"
            
            num_pixels = size * size
            
            # Collect or generate pixel values based on input method
            pixel_values = []
            image_type = None
            
            if input_method == 'manual':
                # Manual entry - collect from form
                for i in range(num_pixels):
                    pixel_key = f'pixel_{i}'
                    if pixel_key in request.POST:
                        value = request.POST.get(pixel_key)
                        if value:
                            pixel_values.append(int(value))
            
            elif input_method == 'random':
                # Random generation
                image_type = request.POST.get('image_type')  # 'bgr' or 'grayscale'
                
                if image_type == 'grayscale':
                    # Grayscale range: 0-255
                    for i in range(num_pixels):
                        pixel_value = random.randint(0, 255)
                        pixel_values.append(pixel_value)
                
                elif image_type == 'bgr':
                    # BGR - generate random values (0-255)
                    for i in range(num_pixels):
                        pixel_value = random.randint(0, 255)
                        pixel_values.append(pixel_value)
            
            # Calculate weighted sum
            if len(pixel_values) == num_pixels and num_pixels > 0:
                result = 0
                calculations = []
                
                idx = 0
                for i in range(size):
                    for j in range(size):
                        product = pixel_values[idx] * weights[i][j]
                        result += product
                        calculations.append({
                            'row': i+1,
                            'col': j+1,
                            'value': pixel_values[idx],
                            'weight': weights[i][j],
                            'product': product
                        })
                        idx += 1
                
                result_data = {
                    'size': size,
                    'kernel_name': kernel_name,
                    'weights': weights,
                    'num_pixels': num_pixels,
                    'pixel_values': pixel_values,
                    'result': result,
                    'calculations': calculations,
                    'weight_sum': 1,  # Already normalized
                    'input_method': input_method,
                    'image_type': image_type,
                }
    
    return render(request, 'filter/weightedcalc.html', {
        'result_data': result_data
    })




from django.shortcuts import render
from django.core.files.uploadedfile import InMemoryUploadedFile


def generate_kernel_image(sigma):
    import cv2 as cv
    import numpy as np
    import io
    from PIL import Image
    import base64

    size = 2 * int(3 * sigma) + 1
    if size < 3 :
        size = 3
    if size % 2 == 0:
        size += 1

    #create 2d gaussian kernel views 
    kernel = cv.getGaussianKernel(size, sigma)
    kernel_2d = np.outer(kernel, kernel)

    # Normalize for display (0-255)
    kernel_norm = (kernel_2d - kernel_2d.min()) / (kernel_2d.max() - kernel_2d.min())
    kernel_norm = (kernel_norm * 255).astype(np.uint8)
    
    # Convert to PIL image
    kernel_buffer = io.BytesIO()
    kernel_img = Image.fromarray(kernel_norm)
    kernel_img.save(kernel_buffer, format='PNG')
    kernel_base64 = base64.b64encode(kernel_buffer.getvalue()).decode()
    
    # Convert numpy array to list for template rendering
    kernel_matrix_list = kernel_2d.tolist()
    
    return f"data:image/png;base64,{kernel_base64}", kernel_matrix_list, size

def gaussian_filter_web(request):
    import cv2 as cv
    import numpy as np
    import io
    from PIL import Image
    import base64
    

    original_image = None
    filtered_image = None
    sigma_value = 5  # Default value
    kernel_size = None  # Initialize with default value
    kernel_matrix = None  # Initialize with default value
    kernel_image = None  # Initialize with default value
    
    if request.method == 'POST':
        # Get sigma value from slider
        sigma_value = float(request.POST.get('sigma', 5))
        
        # Get uploaded image
        if request.FILES.get('image'):
            uploaded_file = request.FILES['image']
            
            # Read image file
            image_data = uploaded_file.read()
            nparr = np.frombuffer(image_data, np.uint8)
            img = cv.imdecode(nparr, cv.IMREAD_COLOR)
            
            if img is not None:
                # Resize image for display (optional)
                height, width = img.shape[:2]
                scale = 0.5  # Scale down for web display
                new_width = int(width * scale)
                new_height = int(height * scale)
                img = cv.resize(img, (new_width, new_height))
                
                # Convert to RGB for display
                img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
                
                # Convert original to base64
                original_pil = Image.fromarray(img_rgb)
                original_buffer = io.BytesIO()
                original_pil.save(original_buffer, format='PNG')
                original_image = base64.b64encode(original_buffer.getvalue()).decode()
                original_image = f"data:image/png;base64,{original_image}"
                
                # Apply Gaussian blur
                # Calculate kernel size based on sigma (standard formula)
                ksize = 2 * int(3 * sigma_value) + 1
                if ksize < 3:
                    ksize = 3
                if ksize % 2 == 0:
                    ksize += 1
                
                img_filtered = cv.GaussianBlur(img, (ksize, ksize), sigma_value)
                img_filtered_rgb = cv.cvtColor(img_filtered, cv.COLOR_BGR2RGB)
                
                # Convert filtered to base64
                filtered_pil = Image.fromarray(img_filtered_rgb)
                filtered_buffer = io.BytesIO()
                filtered_pil.save(filtered_buffer, format='PNG')
                filtered_image = base64.b64encode(filtered_buffer.getvalue()).decode()
                filtered_image = f"data:image/png;base64,{filtered_image}"
    
                # Generate kernel visualization
                kernel_image, kernel_matrix, kernel_size = generate_kernel_image(sigma_value)

    return render(request, 'filter/gaussian_web.html', {
        'original_image': original_image,
        'filtered_image': filtered_image,
        'sigma_value': sigma_value,
        'kernel_size': kernel_size,  # This will be None for GET requests
        'kernel_matrix': kernel_matrix,  # This will be None for GET requests
        'kernel_image': kernel_image,  # Added this to template context
    })


def generate_average_kernel(kernel_size):
    import cv2 as cv
    import numpy as np
    import io
    from PIL import Image
    import base64

    # genereate averate kernel visualization
    # Create kernel with equal weights
    kernel_2d = np.ones((kernel_size, kernel_size)) / (kernel_size * kernel_size)
    
    # Normalize for display (0-255)
    kernel_norm = (kernel_2d - kernel_2d.min()) / (kernel_2d.max() - kernel_2d.min())
    kernel_norm = (kernel_norm * 255).astype(np.uint8)
    
    # Convert to PIL image
    kernel_buffer = io.BytesIO()
    kernel_img = Image.fromarray(kernel_norm)
    kernel_img.save(kernel_buffer, format='PNG')
    kernel_base64 = base64.b64encode(kernel_buffer.getvalue()).decode()
    
    return f"data:image/png;base64,{kernel_base64}", kernel_2d


def generate_average_kernel(kernel_size):
    import cv2 as cv
    import numpy as np
    import io
    from PIL import Image
    import base64

    """Generate average kernel visualization"""
    # Create kernel with equal weights
    kernel_2d = np.ones((kernel_size, kernel_size)) / (kernel_size * kernel_size)
    
    # Normalize for display (0-255)
    kernel_norm = (kernel_2d - kernel_2d.min()) / (kernel_2d.max() - kernel_2d.min())
    kernel_norm = (kernel_norm * 255).astype(np.uint8)
    
    # Convert to PIL image
    kernel_buffer = io.BytesIO()
    kernel_img = Image.fromarray(kernel_norm)
    kernel_img.save(kernel_buffer, format='PNG')
    kernel_base64 = base64.b64encode(kernel_buffer.getvalue()).decode()
    
    # Convert numpy array to list for template rendering
    kernel_list = kernel_2d.tolist()
    
    return f"data:image/png;base64,{kernel_base64}", kernel_list

def average_filter_web(request):

    import cv2 as cv
    import numpy as np
    import io
    from PIL import Image
    import base64

    original_image = None
    filtered_image = None
    kernel_image = None
    kernel_size_value = 3  # Default kernel size (3x3)
    kernel_matrix = None
    num_pixels = 9  # Default: 3x3 = 9
    weight_per_pixel = "1/9"
    has_kernel = False  # Flag to check if kernel exists
    
    if request.method == 'POST':
        # Get kernel size from slider
        kernel_size_value = int(request.POST.get('kernel_size', 3))
        
        # Ensure kernel size is odd (for proper convolution)
        if kernel_size_value % 2 == 0:
            kernel_size_value += 1  # Make it odd if even
        
        # Calculate values in view
        num_pixels = kernel_size_value * kernel_size_value
        weight_per_pixel = f"1/{num_pixels}"
        
        # Get uploaded image
        if request.FILES.get('image'):
            uploaded_file = request.FILES['image']
            
            # Read image file
            image_data = uploaded_file.read()
            nparr = np.frombuffer(image_data, np.uint8)
            img = cv.imdecode(nparr, cv.IMREAD_COLOR)
            
            if img is not None:
                # Resize image for display (optional)
                height, width = img.shape[:2]
                scale = 0.5  # Scale down for web display
                new_width = int(width * scale)
                new_height = int(height * scale)
                img = cv.resize(img, (new_width, new_height))
                
                # Convert to RGB for display
                img_rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
                
                # Convert original to base64
                original_pil = Image.fromarray(img_rgb)
                original_buffer = io.BytesIO()
                original_pil.save(original_buffer, format='PNG')
                original_image = base64.b64encode(original_buffer.getvalue()).decode()
                original_image = f"data:image/png;base64,{original_image}"
                
                # Apply Average blur (box filter)
                img_filtered = cv.blur(img, (kernel_size_value, kernel_size_value))
                img_filtered_rgb = cv.cvtColor(img_filtered, cv.COLOR_BGR2RGB)
                
                # Convert filtered to base64
                filtered_pil = Image.fromarray(img_filtered_rgb)
                filtered_buffer = io.BytesIO()
                filtered_pil.save(filtered_buffer, format='PNG')
                filtered_image = base64.b64encode(filtered_buffer.getvalue()).decode()
                filtered_image = f"data:image/png;base64,{filtered_image}"
                
                # Generate kernel visualization (returns list, not numpy array)
                kernel_image, kernel_matrix = generate_average_kernel(kernel_size_value)
                has_kernel = True  # Set flag to True
    
    return render(request, 'filter/average_web.html', {
        'original_image': original_image,
        'filtered_image': filtered_image,
        'kernel_image': kernel_image,
        'kernel_size_value': kernel_size_value,
        'kernel_matrix': kernel_matrix,
        'num_pixels': num_pixels,
        'weight_per_pixel': weight_per_pixel,
        'has_kernel': has_kernel,  # Pass flag to template
    })