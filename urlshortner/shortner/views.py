from django.shortcuts import render, redirect
import uuid
from .models import Url
import qrcode
from io import BytesIO
import base64

# Home page — empty form
def index(request):
    return render(request, 'index.html')


# Create short URL
def create(request):
    if request.method == 'POST':
        link = request.POST.get('link')
        password = request.POST.get('password')

        # Generate short UUID
        uid = str(uuid.uuid4())[:5]

        # Save URL
        new_url = Url(link=link, uuid=uid, password=password)
        new_url.save()

        # Redirect to success page (GET request) to avoid form resubmission
        return redirect('success', uid=uid)

    return redirect('index')


# Success page — show short URL + QR
def success(request, uid):
    url_details = Url.objects.get(uuid=uid)

    # Ensure link has http or https
    link = url_details.link
    if not link.startswith(('http://', 'https://')):
        link = 'https://' + link

    # Short URL (your domain + UUID)
    short_url = "http://127.0.0.1:8000/" + uid

    # Generate QR Code for the short URL
    qr = qrcode.make(short_url)
    buffer = BytesIO()
    qr.save(buffer, format='PNG')
    qr_image = base64.b64encode(buffer.getvalue()).decode()

    # Render success.html
    return render(request, 'success.html', {
        'short_url': short_url,
        'qr_image': qr_image,
        'uid': uid
    })


# Redirect to original link
def go(request, pk):
    url_details = Url.objects.get(uuid=pk)
    link = url_details.link

    # Ensure link has http or https
    if not link.startswith(('http://', 'https://')):
        link = 'https://' + link

    # Check for password protection
    if url_details.password:
        if request.method == "POST":
            entered_pass = request.POST.get("password")
            if entered_pass == url_details.password:
                return redirect(link)
            else:
                return render(request, "password.html", {"uid": pk, "error": "Incorrect password"})

        return render(request, "password.html", {"uid": pk})

    # No password — redirect immediately
    return redirect(link)
