import qrcode
import os
import base64
import cv2
import numpy as np
from django.shortcuts import render
from django_qr.settings import BASE_DIR
from .forms import QRCodeForm
from django.conf import settings
from django.core.files.base import ContentFile
from django.http import HttpResponse
from pyzbar.pyzbar import decode


def generate_qr(request):
    if request.method == 'POST':
        form = QRCodeForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            content = form.cleaned_data['content']
            is_url = form.cleaned_data.get('is_url', False)
            
            if is_url and not (content.startswith('http://') or content.startswith('https://')):
                content = 'http://' + content

            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(content)
            qr.make(fit=True)

            # Create the QR code image
            qr_img = qr.make_image(fill_color="black", back_color="white")

            # Save the QR code
            file_name = name.replace(' ', '_').lower() + '.png'
            file_path = os.path.join(settings.MEDIA_ROOT, file_name)
            qr_img.save(file_path)
            qr_url = os.path.join(settings.MEDIA_URL, file_name)

            context = {
                'file_name': file_name,
                'name': name,
                'qr_url': qr_url,
                'content': content,
                'is_url': is_url
            }
            return render(request, 'view_qr.html', context)
        else:
            # Form is invalid, re-render with errors
            context = {
                'form': form
            }
            return render(request, 'generate_qr.html', context)
    else:
        form = QRCodeForm()
    return render(request, 'generate_qr.html', {'form': form})


def home(request):
    return render(request, 'home.html')


def camera_view(request):
    if request.method == "POST":
        # Handle camera capture
        image_data = request.POST.get("image")
        if image_data:
            try:
                # Remove base64 header
                format, imgstr = image_data.split(';base64,')
                ext = format.split('/')[-1]
                img_bytes = base64.b64decode(imgstr)

                # Save image to media directory
                import uuid
                file_name = f"capture_{uuid.uuid4().hex[:8]}.{ext}"
                file_path = os.path.join(settings.MEDIA_ROOT, file_name)
                with open(file_path, "wb") as f:
                    f.write(img_bytes)

                # Convert to OpenCV image for QR scanning
                np_arr = np.frombuffer(img_bytes, np.uint8)
                img_cv = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

                # Scan QR codes
                qr_codes = decode(img_cv)
                if qr_codes:
                    qr_data = [qr.data.decode("utf-8") for qr in qr_codes]
                    return HttpResponse(
                        f"QR Code detected: {', '.join(qr_data)}"
                    )
                else:
                    return HttpResponse("Image captured. No QR code detected.")
            except Exception as e:
                return HttpResponse(f"Error processing image: {str(e)}")

        # Handle uploaded image file
        elif 'image_file' in request.FILES:
            try:
                uploaded_file = request.FILES['image_file']
                
                # Validate file type
                if not uploaded_file.content_type.startswith('image/'):
                    return HttpResponse("Please upload an image file.")
                
                # Save uploaded image to media directory
                import uuid
                ext = uploaded_file.name.split('.')[-1].lower()
                file_name = f"upload_{uuid.uuid4().hex[:8]}.{ext}"
                file_path = os.path.join(settings.MEDIA_ROOT, file_name)
                
                # Save the file
                with open(file_path, "wb") as f:
                    for chunk in uploaded_file.chunks():
                        f.write(chunk)

                # Convert to OpenCV image for QR scanning
                img_cv = cv2.imread(file_path)
                if img_cv is None:
                    return HttpResponse(
                        "Error: Could not read the uploaded image."
                    )

                # Scan QR codes
                qr_codes = decode(img_cv)
                if qr_codes:
                    qr_data = [qr.data.decode("utf-8") for qr in qr_codes]
                    return HttpResponse(
                        f"QR Code detected: {', '.join(qr_data)}"
                    )
                else:
                    return HttpResponse("Image uploaded. No QR code detected.")
            except Exception as e:
                return HttpResponse(
                    f"Error processing uploaded image: {str(e)}"
                )
        
        else:
            return HttpResponse("No image data received.")

    return render(request, "camera.html")
