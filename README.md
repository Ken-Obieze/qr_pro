# QR Code Generator & Scanner

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Django](https://img.shields.io/badge/django-4.2+-green.svg)
![Bootstrap](https://img.shields.io/badge/bootstrap-5-purple.svg)
![OpenCV](https://img.shields.io/badge/opencv-4.5+-red.svg)
![License](https://img.shields.io/badge/license-Open%20Source-brightgreen.svg)

## Demo

![QR Code Generator Demo](screenshots/home.jpeg)
![QR Code Generator Demo](screenshots/gen_qr.jpeg)
![QR Code Generator Demo](screenshots/qr_result.jpeg)
![QR Code Generator Demo](screenshots/qr_scan.jpeg)
![QR Code Generator Demo](screenshots/qr_scan_result.jpeg)

### DARK MODE
![QR Code Generator Demo](screenshots/home_dark.jpeg)
![QR Code Generator Demo](screenshots/gen_qr_dark.jpeg)
![QR Code Generator Demo](screenshots/qr_result_dark.jpeg)
![QR Code Generator Demo](screenshots/qr_scan_dark.jpeg)
![QR Code Generator Demo](screenshots/qr_scan_result_dark.jpeg)

A modern, user-friendly web application for generating QR codes from any text or data, and decoding QR codes to extract embedded information. Built with Django, OpenCV, and styled with Bootstrap 5.

## Features

### QR Code Generation
- Generate QR codes from any text, URLs, or data
- Support for both text and URL content types
- Automatic URL detection and validation
- Instant QR code generation
- Download QR codes as PNG images

### QR Code Scanning
- Scan QR codes using device camera
- Upload QR code images for scanning
- Drag-and-drop image upload support
- Extract and display embedded data
- Automatic URL detection in scanned content
- Copy scanned data to clipboard

### User Interface
- Fully responsive, mobile-friendly design
- Modern UI with Bootstrap 5
- Dark mode support
- Real-time camera preview
- Image preview for uploads
- Intuitive navigation and user feedback

## Prerequisites

- Python 3.8+
- Django 4.2+
- OpenCV 4.5+
- pyzbar (QR code decoding library)
- pip (Python package manager)

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ken-obieze/qr.git
   cd qr
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the development server**
   ```bash
   python manage.py runserver
   ```

2. **Open your browser and navigate to**
   ```
   http://127.0.0.1:8000/
   ```

## Usage

### QR Code Generation

1. **Generate a QR Code**
   - Navigate to the home page
   - Click on "Generate QR Code"
   - Enter a name for your QR code
   - Choose content type (URL or Text)
   - Enter your content (URL or text)
   - Click "Generate QR Code"

2. **Download the QR Code**
   - After generation, click "Download QR Code" to save the image
   - The QR code will be saved as a PNG file

3. **Create Another QR Code**
   - Click "Create Another QR Code" to generate a new one

### QR Code Scanning

1. **Scan with Camera**
   - Navigate to the home page
   - Click on "Scan QR Code"
   - Allow camera access when prompted
   - Position the QR code in the camera view
   - Click "Capture" to take a picture
   - Click "Scan QR" to decode the captured image

2. **Scan from Image File**
   - On the scan page, use the upload section
   - Drag and drop a QR code image or click to browse
   - Preview the selected image
   - Click "Scan This QR Code" to decode

3. **View Scan Results**
   - View the decoded data with automatic URL detection
   - Copy the data to clipboard if needed
   - Generate a new QR code from scanned data
   - Scan another QR code or return to home

## Project Structure

```
qr/
├── django_qr/               # Main Django project directory
│   ├── forms.py            # QR code form
│   ├── views.py            # Application views
│   ├── urls.py             # URL configuration
│   └── settings.py         # Django settings
├── media/                  # Generated QR codes (gitignored)
├── templates/              # HTML templates
│   ├── base.html           # Base template
│   ├── home.html           # Home page
│   ├── generate_qr.html    # QR code generation form
│   └── view_qr.html        # QR code display page
├── venv/                   # Virtual environment (gitignored)
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Configuration

You can customize the following settings in `django_qr/settings.py`:

- `DEBUG`: Set to `False` in production
- `ALLOWED_HOSTS`: Add your domain in production
- `MEDIA_ROOT` and `MEDIA_URL`: Configure for media file handling
- `STATIC_URL` and `STATICFILES_DIRS`: For static files configuration

## Deployment

For production deployment, consider:

1. Using a production-ready web server like Gunicorn or uWSGI
2. Setting up a proper database (PostgreSQL recommended)
3. Configuring proper static and media file handling
4. Setting up environment variables for sensitive information
5. Using HTTPS with a valid SSL certificate

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available for personal and educational use.

## Acknowledgments

- Built with [Django](https://www.djangoproject.com/)
- Styled with [Bootstrap 5](https://getbootstrap.com/)
- Icons from [Material Icons](https://fonts.google.com/icons)

---

Created by [Ejiofor Obieze](https://github.com/ken-obieze)
