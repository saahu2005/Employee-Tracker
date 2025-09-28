# from django.http import HttpResponse
# from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.core.mail import send_mail
import json


@csrf_exempt
def send_high_priority_email(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        task_name = data.get("taskName", "Unnamed Task")
        project = data.get("projectTitle", "Unknown Project")

        send_mail(
            subject=f"🚨 High Priority Task: {task_name}",
            message=(
                f"🚨 High Priority Task Alert\n\n"
                f"📌 Project Title: {project}\n"
                f"📝 Task Name: {data.get('taskName')}\n"
                f"🎫 Task Key: {data.get('taskKey')}\n"
                f"🔢 Ticket ID: {data.get('ticketId')}\n"
                f"👨‍💼 Mission Head: {data.get('missionHead')}\n"
                f"👷 Assigned To: {data.get('employee')}\n"
                f"📅 Date: {data.get('date')}\n"
                f"⏱️ Time Taken: {data.get('timeTaken')}\n"
                f"📊 Status: {data.get('status')}\n\n"
                f"Please review this task immediately!"
            ),

            from_email='shettyshravya771@gmail.com',  # ✅ Must match EMAIL_HOST_USER in settings.py
            recipient_list=['shettysharada655@gmail.com','sgg775418@tatatechnologies.com','nbb91@tatatechnologies.com'],  # ✅ Receiver of the alert
        )

        return JsonResponse({'status': 'Email sent'})
    return JsonResponse({'error': 'Invalid request'}, status=400)



# Create your views here.
def task(request):
    return render(request, "task.html")
def calendar(request):
    return render(request, "calendar.html")
def auth(request):
    return render(request,"auth.html")
def home(request):
    return render(request,"home.html")
def dashboard(request):
    return render(request, "dashboard.html")