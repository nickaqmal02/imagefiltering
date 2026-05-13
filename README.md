# 🖼️ QUICK ACTION - Image Filtering Web Application

An interactive web application for learning and experimenting with image filtering techniques in computer vision. Built with Django, this tool helps students understand average filtering and Gaussian filtering through hands-on calculations and visual simulations.

## ✨ Features

### 📊 Average Filter Calculator
- **Rectangular Filter Support**: Create custom filter sizes (e.g., 3×5, 5×7, 2×4)
- **Manual Entry Mode**: Input custom pixel values manually
- **Random Generation Mode**: Generate random pixel values (grayscale or BGR color)
- **Step-by-Step Calculations**: See the complete averaging formula in action
- **Visual Grid Display**: Interactive grid showing all pixel positions

### 🎯 Average Filtering Operation
- Interactive learning modules
- Visual demonstrations of kernel operations
- Pros & cons analysis
- Real-time calculation examples

### 🚀 Gaussian Filtering (Coming Soon)
- Weighted average filtering
- Normal distribution visualization

## 🛠️ Technology Stack

- **Backend**: Django 5.1.7
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Bootstrap 5, Custom CSS
- **Icons**: Font Awesome 6
- **Static Files**: WhiteNoise
- **Deployment**: Railway

## 📦 Installation

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### Local Development Setup

1. **Clone the repository**
```bash
git clone https://github.com/nickaqmal02/imagefiltering.git
cd imagefiltering

2. **Create and activate virtual environment**
```bash
python -m venv myenv
source myenv/bin/activate  # On Windows: myenv\Scripts\activate

3. **Install dependencies**
```bash
pip install -r requirements.txt

4. **run migration**
```bash
python manage.py migrate

5. **create static directory**
```bash
mkdir -p static

6. **startdevelopmentserver**
```bash
python manage.py runserver

7. **open your browser**
```bash
http://127.0.0.1:8000/

8. **projectdirectories**
```bash
(myenv) apple@apples-MacBook-Pro imagefiltering % pwd
/Users/apple/DIP/imagefiltering
