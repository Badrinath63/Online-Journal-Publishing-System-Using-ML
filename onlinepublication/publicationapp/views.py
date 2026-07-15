from django.shortcuts import render, redirect
from .models import *
from .forms import NotificationsForm, CustomerForm
from django.core.mail import send_mail
from django.conf import settings
from .models import Publication
from django.shortcuts import render, redirect
from .forms import PublicationForm

from django.shortcuts import render
from .models import ResearchArea

from django.shortcuts import render
from .models import ResearchArea, Publication
from django.shortcuts import render
from .models import ResearchArea
from .models import ResearchArea
from django.shortcuts import render, redirect, get_object_or_404
from django.shortcuts import redirect, get_object_or_404
from .models import Publication
from django.shortcuts import render, redirect, get_object_or_404
from .models import Publication

# EDIT PUBLICATION
from django.shortcuts import render, redirect, get_object_or_404
from .models import Publication
from django.shortcuts import render, redirect
from .models import Publication, ResearchArea
from .utils import extract_text, check_plagiarism
from django.shortcuts import render, redirect
from .models import Publication, ResearchArea

from .utils import extract_text, check_plagiarism

from django.shortcuts import render, redirect
from .models import Publication, ResearchArea
from .utils import extract_text, check_plagiarism

from django.shortcuts import render, redirect
from .models import Publication, ResearchArea
from .utils import extract_text, check_plagiarism
from django.contrib import messages


# Create your views here.
def index(request):
    return render(request, 'index.html', {})


def about(request):
    return render(request, 'about.html', {})


def contact(request):
    msg = ""

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        msg = "Message Sent Successfully!"

    return render(request, "contact.html", {"msg": msg})


def admin_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            admin = Admin.objects.get(email=email)

            if admin.password == password:
                request.session['admin_id'] = admin.id
                request.session['admin_email'] = admin.email
                return redirect('admin_home')
            else:
                return render(request, "admin_login.html",
                              {"msg": "Invalid Password"})

        except Admin.DoesNotExist:
            return render(request, "admin_login.html",
                          {"msg": "Invalid Email"})

    return render(request, "admin_login.html")


def admin_home(request):
    if 'admin_email' in request.session:
        return render(request, "admin_home.html", {
            "msg": request.session['admin_email']
        })
    return redirect('admin_login')


def view_contact(request):
    cont = Contact.objects.all()
    return render(request, 'view_contact.html', {"cont": cont})


def view_customers(request):
    try:
        customer = Customer.objects.all()
    except Exception as e:
        print(e)
    return render(request, "view_customers.html", {"customer": customer})


def admin_add_notification(request):
    if request.method == "POST":
        form = NotificationsForm(request.POST)
        print(form.errors)

        if form.is_valid():
            form.save()
            return redirect('admin_view_notification')  # redirect here

    else:
        form = NotificationsForm()

    return render(request, "admin_add_notification.html", {'form': form})


def admin_view_notification(request):
    noti = Notifications.objects.all()
    return render(request, 'admin_view_notification.html', {"noti": noti})


def admin_delete_not(request, id):
    """
    Delete a notification by its ID and redirect to the notifications list.
    """
    try:
        notification = Notifications.objects.get(id=id)
        notification.delete()
    except Notifications.DoesNotExist:
        pass  # optional: handle the case if the notification does not exist
    return redirect('/admin_view_notification')  # replace with your URL


def admin_change_password(request):
    email = request.session.get("admin_email")

    if not email:
        return redirect("admin_login")

    if request.method == "POST":
        old_password = request.POST.get("password")
        new_password = request.POST.get("new_password")

        if old_password == new_password:
            return render(request, "admin_change_password.html", {
                "email": email,
                "msg": "New password cannot be the same as old password."
            })

        try:
            user = Admin.objects.get(email=email, password=old_password)
            user.password = new_password
            user.save()

            # redirect to login page after password change
            request.session.flush()  # logout admin
            return redirect("admin_login")

        except Admin.DoesNotExist:
            return render(request, "admin_change_password.html", {
                "email": email,
                "msg": "Old password is incorrect."
            })

    return render(request, "admin_change_password.html", {"email": email})


def admin_logout(request):
    return render(request, "admin_login.html", {})


def customer_registration(request):
    print("register")
    if request.method == "POST":
        print("posted")
        register = CustomerForm(request.POST, request.FILES)
        print(register.errors)
        validation = request.POST["email"]
        obj1 = Customer.objects.filter(email=validation).exists()
        obj2 = Admin.objects.filter(email=validation).exists()
        if not obj1 and not obj2:
            if register.is_valid():
                print("is valid")
                if register.is_valid():
                    register.save()
                    return render(request, "customer_login.html", {"msg": "Your Details Are Registered Successfully"})
            return render(request, 'customer_registration.html', {"msg": "Not Registered"})
        else:
            return render(request, 'customer_registration.html', {"msg": "This Email is Already Exists"})
    return render(request, 'customer_registration.html', {})


def customer_login(request):
    if request.method == "POST":
        email = request.POST.get("email").strip()
        password = request.POST.get("password").strip()

        try:
            customer = Customer.objects.get(email=email, password=password)
        except Customer.DoesNotExist:
            return render(request, "customer_login.html", {"msg": "Invalid email or password"})

        # Normalize status to lowercase for comparison
        status = customer.status.lower()

        if status == "accepted":
            # Set session and redirect to home
            request.session['email'] = customer.email
            return render(request, "customer_home.html", {"msg": "Login Successfully"})
        elif status == "pending":
            return render(request, "customer_login.html", {"msg": "Your account is on hold!"})
        elif status == "rejected":
            return render(request, "customer_login.html", {"msg": "Your account has been rejected!"})
        else:
            return render(request, "customer_login.html", {"msg": "Unknown account status"})

    return render(request, "customer_login.html")


def accept_customer(request, id):
    cus = Customer.objects.get(id=id)
    cus.status = "accepted"
    cus.save()
    return redirect('/view_customers')


def reject_customer(request, id):
    cus = Customer.objects.get(id=id)
    cus.status = "rejected"
    cus.save()
    return redirect('/view_customers')


def customer_home(request):
    try:
        if 'email' in request.session:
            return render(request, "customer_home.html", {"msg": request.session['email']})
    except Exception as e:
        print(e)
    return redirect('customer_login')


def customer_view_notification(request):
    cusn = Notifications.objects.all()
    return render(request, 'customer_view_notification.html', {"cusn": cusn})


def customer_change_password(request):
    email = request.session.get("email")

    # Check if customer is logged in
    if not email:
        return redirect('/customer_login')

    msg = ''

    if request.method == "POST":
        old_password = request.POST.get("password")
        new_password = request.POST.get("new_password")

        try:
            user = Customer.objects.get(email=email)

            # Check old password
            if user.password != old_password:
                msg = "Old password is incorrect!"

            # Check new password not same as old
            elif old_password == new_password:
                msg = "New password cannot be same as old password!"

            else:
                # Update password
                user.password = new_password
                user.save()

                # logout user
                request.session.flush()

                # redirect to login page
                return redirect('/customer_login')

        except Customer.DoesNotExist:
            msg = "User does not exist!"

        return render(request, "customer_change_password.html", {"msg": msg, "email": email})

    return render(request, "customer_change_password.html", {"email": email})


def customer_profile(request):
    email = request.session["email"]
    pro = Customer.objects.get(email=email)
    return render(request, 'customer_profile.html', {"x": pro, "email": email})


def updateprofile(request):
    email = request.session.get('email')
    if not email:
        return redirect('customer_login')

    customer = Customer.objects.get(email=email)
    return render(request, 'updateprofile.html', {'x': customer})


def u_updateprofile(request):
    if request.method == "POST":
        email = request.session.get('email')
        customer = Customer.objects.get(email=email)
        customer.fullname = request.POST.get('fullname')
        customer.mobile = request.POST.get('mobile')
        customer.address = request.POST.get('address')
        customer.city = request.POST.get('city')
        customer.pincode = request.POST.get('pincode')

        if 'image' in request.FILES:
            customer.image = request.FILES['image']

        customer.save()
        return redirect('customer_profile')


def del_con(request, id):
    con = Customer.objects.get(id=id)
    con.delete()
    return redirect('/customerhome')


def customer_logout(request):
    return render(request, "customer_login.html", {})


def forgot_password(request):
    """
        Handle password reset request:
        # Verify email exists
        # Generate OTP
        # Send OTP via email
        # Redirect to OTP verification
        """
    msg = ''
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = Customer.objects.get(email=email)
            otp_entry, created = PasswordResetOTP.objects.get_or_create(user=user)
            otp_entry.generate_otp()
            print("OTP:", otp_entry.otp)

            # Send OTP (printed to console in dev)
            send_mail(
                'Your OTP for Password Reset',
                f'Your OTP is {otp_entry.otp}',
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
            )
            request.session['email'] = email
            msg = "OTP sent! Check your console output."
            return redirect('customer_verify_otp')
        except Customer.DoesNotExist:
            msg = "Email not found"

    return render(request, 'forgot_password.html', {'msg': msg})


def customer_verify_otp(request):
    if request.method == 'POST':
        email = request.session.get('email')
        otp = request.POST.get('otp')
        try:
            user = Customer.objects.get(email=email)
            otp_entry = PasswordResetOTP.objects.get(user=user)
            if otp_entry.otp == otp:
                return redirect('reset_password')
            else:
                return render(request, 'customer_verify_otp.html', {'error': 'Invalid OTP'})
        except PasswordResetOTP.DoesNotExist:
            return render(request, 'customer_verify_otp.html', {'error': 'OTP not found'})
        return render(request, 'customer_verify_otp.html', {'error': 'OTP not found'})
    return render(request, 'customer_verify_otp.html')


def reset_password(request):
    if request.method == 'POST':

        email = request.session.get('email')

        if not email:
            return redirect('forgot_password')

        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'reset_password.html',
                          {'error': 'Passwords do not match'})

        try:
            user = Customer.objects.get(email=email)

            # Store password normally (plain text)
            user.password = password
            user.save()

            request.session.flush()

            return redirect('customer_login')

        except Customer.DoesNotExist:
            return render(request, 'reset_password.html',
                          {'error': 'User not found'})

    return render(request, 'reset_password.html')


def add_publication(request):
    research_areas = ResearchArea.objects.all()
    email = request.session['email']

    if request.method == "POST":
        paper_title = request.POST.get('paper_title')
        abstract = request.POST.get('abstract')
        keywords = request.POST.get('keywords')
        research_area = request.POST.get('research_area')
        paper_file = request.FILES.get('paper_file')

        publication = Publication.objects.create(
            customer_email=email,
            paper_title=paper_title,
            abstract=abstract,
            keywords=keywords,
            research_area_id=research_area,
            paper_file=paper_file,
            status="New",
            plagiarism_status="Checking...",
            plagiarism_percentage=0,  # ← ADD THIS
            plagiarism_sources="",  # ← ADD THIS
        )

        try:
            file_path = publication.paper_file.path
            document_text = extract_text(file_path)

            percentage, result, sources = check_plagiarism(document_text)

            publication.plagiarism_percentage = percentage  # ← ADD THIS
            publication.plagiarism_status = f"{result} ({percentage}%)"

            if result == "Plagiarized":
                publication.plagiarism_sources = "\n".join(sources) if sources else ""
            else:
                publication.plagiarism_sources = ""

            publication.save()

        except Exception as e:
            publication.plagiarism_status = "Error"
            publication.plagiarism_percentage = 0
            publication.plagiarism_sources = ""
            publication.save()
            print("PLAGIARISM ERROR:", e)

        return redirect('my_publications')  # ← ADD THIS — redirect after success

    return render(request, "add_publication.html", {
        "research_areas": research_areas,
        "email": email
    })


def my_publications(request):
    email = request.session.get('email')
    publications = Publication.objects.filter(
        customer_email=email  # ← just filter by email, NO status filter
    ).prefetch_related('likes', 'comments').order_by('-id')

    return render(request, 'my_publications.html', {
        'publications': publications,
        'email': email,
    })


def add_research(request):
    msg = ""

    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')

        ResearchArea.objects.create(
            title=title,
            description=description
        )

        msg = "Research Area Added Successfully"

    return render(request, "admin_add_research.html", {"msg": msg})


def view_research(request):
    research = ResearchArea.objects.all()
    return render(request, 'admin_view_research.html', {'research': research})


from django.shortcuts import render
from .models import Publication, PublicationLike

def view_all_publications(request):
    email = request.session.get('email')

    # ✅ Show ALL accepted publications (no exclude)
    publications = Publication.objects.filter(status="Accepted").order_by('-id')

    # ✅ Get liked publications for logged-in user
    liked_ids = []
    if email:
        liked_ids = PublicationLike.objects.filter(
            customer_email=email
        ).values_list('publication_id', flat=True)

    context = {
        'publications': publications,
        'email': email,
        'liked_ids': liked_ids
    }

    return render(request, 'view_all_publications.html', context)

def admin_view_all_publications(request):
    publications = Publication.objects.all().prefetch_related(
        'likes', 'comments'
    ).order_by('-id')

    return render(request, 'admin_view_all_publications.html', {
        'publications': publications,
    })


def delete_publication(request, id):
    publication = Publication.objects.get(id=id)
    publication.delete()

    return redirect('/my_publications')


# def update_publication(request,id):
#
#     publication = Publication.objects.get(id=id)
#     research_areas = ResearchArea.objects.all()
#
#     if request.method == "POST":
#
#         publication.paper_title = request.POST['paper_title']
#         publication.abstract = request.POST['abstract']
#         publication.keywords = request.POST['keywords']
#
#         research_id = request.POST['research_area']
#         publication.research_area = ResearchArea.objects.get(id=research_id)
#
#         if 'paper_file' in request.FILES:
#             publication.paper_file = request.FILES['paper_file']
#
#         publication.save()
#
#         return redirect('/my_publications')
#
#     return render(request,'update_publication.html',{
#         'publication':publication,
#         'research_areas':research_areas
#     })
#


def edit_publication(request, id):
    publication = get_object_or_404(Publication, id=id)

    if request.method == "POST":
        publication.paper_title = request.POST.get('paper_title')
        publication.abstract = request.POST.get('abstract')

        if 'paper_file' in request.FILES:
            publication.paper_file = request.FILES['paper_file']

        publication.save()

        return redirect('my_publications')

    return render(request, 'edit_publication.html', {
        'publication': publication
    })


# DELETE PUBLICATION
def delete_publication(request, id):
    publication = get_object_or_404(Publication, id=id)
    publication.delete()

    return redirect('my_publications')


def accept_publication(request, id):
    publication = get_object_or_404(Publication, id=id)

    publication.status = "Accepted"
    publication.save()

    return redirect('admin_view_all_publications')


def reject_publication(request, id):
    publication = get_object_or_404(Publication, id=id)

    if request.method == "POST":
        reason = request.POST.get("reason")

        publication.status = "Rejected"
        publication.reject_reason = reason
        publication.save()

        return redirect('admin_view_all_publications')

    return render(request, "reject_publication.html", {"publication": publication})


def review_publication(request, id):
    publication = get_object_or_404(Publication, id=id)

    publication.status = "Under Review"
    publication.save()

    return redirect('admin_view_all_publications')


def plagiarism_report(request, pub_id):
    publication = Publication.objects.get(id=pub_id)
    sources = []
    if publication.plagiarism_sources:
        sources = [s for s in publication.plagiarism_sources.splitlines() if s.strip()]

    return render(request, 'plagiarism_report.html', {
        'publication': publication,
        'sources': sources
    })


def admin_plagiarism_report(request, pub_id):
    publication = get_object_or_404(Publication, id=pub_id)
    sources = publication.plagiarism_sources.split("\n") if publication.plagiarism_sources else []

    if request.method == 'POST':
        from .utils import check_plagiarism, extract_text
        file_path = publication.paper_file.path
        text = extract_text(file_path)
        percentage, status, sources = check_plagiarism(text)

        publication.plagiarism_percentage = percentage
        publication.plagiarism_status = f"{status} ({percentage}%)"
        publication.plagiarism_sources = "\n".join(sources) if sources else ""
        publication.save()

        sources = publication.plagiarism_sources.split("\n") if publication.plagiarism_sources else []

    return render(request, 'admin_plagiarism_report.html', {
        'publication': publication,
        'sources': sources,
    })


from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Publication, PublicationLike, PublicationComment


def view_all_publications(request):
    email = request.session.get('email')
    publications = Publication.objects.filter(
        status="Accepted"
    ).exclude(
        customer_email=email
    ).prefetch_related('likes', 'comments')

    # Build liked set for this user
    liked_ids = set(
        PublicationLike.objects.filter(customer_email=email).values_list('publication_id', flat=True)
    ) if email else set()

    return render(request, 'view_all_publications.html', {
        'publications': publications,
        'email': email,
        'liked_ids': liked_ids,
    })


from django.http import JsonResponse
from django.views.decorators.http import require_POST


@require_POST
def toggle_like(request, pub_id):
    email = request.session.get('email')

    if not email:
        return JsonResponse({'error': 'Login required'})

    pub = Publication.objects.get(id=pub_id)

    like, created = PublicationLike.objects.get_or_create(
        publication=pub,
        customer_email=email
    )

    if not created:
        like.delete()
        return JsonResponse({'liked': False, 'count': pub.likes.count()})

    return JsonResponse({'liked': True, 'count': pub.likes.count()})


@require_POST
def add_pub_comment(request, pub_id):
    import json
    email = request.session.get('email')

    if not email:
        return JsonResponse({'success': False, 'error': 'Login required'})

    data = json.loads(request.body)
    text = data.get('text', '').strip()

    if not text:
        return JsonResponse({'success': False, 'error': 'Empty comment'})

    pub = Publication.objects.get(id=pub_id)

    # ✅ prevent duplicate
    if PublicationComment.objects.filter(publication=pub, customer_email=email).exists():
        return JsonResponse({'success': False, 'error': 'You already commented'})

    PublicationComment.objects.create(
        publication=pub,
        customer_email=email,
        comment_text=text
    )

    return JsonResponse({'success': True})


from .models import Article, ArticleComment
from django.shortcuts import redirect, get_object_or_404


# ---------- Add Article ----------
def add_article(request):
    email = request.session.get('email')
    if not email:
        return redirect('/login/')

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        keywords = request.POST.get('keywords')
        image = request.FILES.get('image')

        Article.objects.create(
            customer_email=email,
            title=title,
            description=description,
            keywords=keywords,
            image=image
        )
        return redirect('my_articles')

    return render(request, 'add_article.html', {'email': email})


def edit_article(request, article_id):
    email = request.session.get('email')
    article = get_object_or_404(Article, id=article_id, customer_email=email)

    if request.method == 'POST':
        article.title = request.POST.get('title')
        article.description = request.POST.get('description')
        article.keywords = request.POST.get('keywords')
        if request.FILES.get('image'):
            article.image = request.FILES.get('image')
        article.save()
        return redirect('my_articles')

    return render(request, 'edit_article.html', {
        'article': article,
        'email': email
    })


def delete_article(request, article_id):
    email = request.session.get('email')
    article = get_object_or_404(Article, id=article_id, customer_email=email)
    article.delete()
    return redirect('my_articles')


def all_articles(request):
    email = request.session.get('email')
    articles = Article.objects.exclude(
        customer_email=email
    ).order_by('-created_at')
    return render(request, 'all_articles.html', {
        'articles': articles,
        'email': email
    })


# ---------- Add Comment ----------
@require_POST
def add_article_comment(request, article_id):
    import json
    from django.http import JsonResponse
    from django.shortcuts import get_object_or_404

    email = request.session.get('email')
    if not email:
        return JsonResponse({'success': False, 'error': 'Login required'})

    data = json.loads(request.body)
    text = data.get('text', '').strip()

    if not text:
        return JsonResponse({'success': False, 'error': 'Empty comment'})

    article = get_object_or_404(Article, id=article_id)

    # ✅ CHECK: already commented or not
    already_commented = ArticleComment.objects.filter(
        article=article,
        customer_email=email
    ).exists()

    if already_commented:
        return JsonResponse({
            'success': False,
            'error': 'You already posted a comment'
        })

    # ✅ Save comment
    ArticleComment.objects.create(
        article=article,
        customer_email=email,
        comment_text=text
    )

    return JsonResponse({'success': True})


import anthropic
import anthropic
from django.conf import settings

import anthropic

import google.generativeai as genai
from django.conf import settings

from groq import Groq
from django.conf import settings


def generate_content(request):
    email = request.session.get('email')
    generated_text = None
    title = ''
    keywords = ''

    if request.method == 'POST':
        title = request.POST.get('title', '')
        keywords = request.POST.get('keywords', '')

        try:
            client = Groq(api_key=settings.GROQ_API_KEY)
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": f"Write a detailed article content based on the following:\nTitle: {title}\nKeywords: {keywords}\n\nWrite only the article body, no headings, in a clear and professional tone."
                    }
                ],
                max_tokens=1024
            )
            generated_text = response.choices[0].message.content

        except Exception as e:
            generated_text = f"Error: {str(e)}"

    return render(request, 'generate_content.html', {
        'email': email,
        'generated_text': generated_text,
        'title': title,
        'keywords': keywords,
    })


def check_publication_plagiarism(request, pub_id):
    email = request.session.get('email')
    publication = get_object_or_404(Publication, id=pub_id, customer_email=email)
    sources = publication.plagiarism_sources.split("\n") if publication.plagiarism_sources else []

    if request.method == 'POST':
        from .utils import check_plagiarism, extract_text

        # ✅ CHECK IF FILE EXISTS
        if not publication.paper_file:
            from django.contrib import messages
            messages.error(request, "No file uploaded for this publication")
            return redirect('view_publication')

        file_path = publication.paper_file.path
        text = extract_text(file_path)

        percentage, status, sources = check_plagiarism(text)

        publication.plagiarism_percentage = percentage
        publication.plagiarism_status = f"{status} ({percentage}%)"
        publication.plagiarism_sources = "\n".join(sources) if sources else ""
        publication.save()

        sources = publication.plagiarism_sources.split("\n") if publication.plagiarism_sources else []

    return render(request, 'plagiarism_report.html', {
        'email': email,
        'publication': publication,
        'sources': sources,
    })


from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.utils import ImageReader
from reportlab.lib import colors
import os


def accept_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    article.status = 'Accepted'
    article.save()
    return redirect('admin_all_articles')


def reject_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    article.status = 'Rejected'
    article.save()
    return redirect('admin_all_articles')


def generate_certificate(request, article_id):
    article = get_object_or_404(Article, id=article_id, status="Accepted")
    article.certificate_generated = True
    article.save()
    messages.success(request,
                     f'✅ Certificate for "{article.title}" generated successfully! The customer can now download it.')
    return redirect('admin_all_articles')


def download_certificate(request, article_id):
    article = get_object_or_404(Article, id=article_id)

    try:
        customer = Customer.objects.get(email=article.customer_email)
        customer_name = customer.fullname
    except:
        customer_name = article.customer_email

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="certificate_{article.id}.pdf"'

    width, height = landscape(A4)
    c = canvas.Canvas(response, pagesize=landscape(A4))

    bg_path = os.path.join(
        settings.BASE_DIR,
        'publicationapp',
        'static',
        'images',
        'certificate_template.png'
    )

    if os.path.exists(bg_path):
        c.drawImage(bg_path, 0, 0, width=width, height=height)

    # Name
    c.setFont("Helvetica-Bold", 28)
    c.setFillColor(colors.HexColor("#0d1b5e"))
    c.drawCentredString(width / 2, height / 2 + 20, customer_name)

    # Body text
    c.setFont("Helvetica", 13)
    c.setFillColor(colors.HexColor("#333333"))
    c.drawCentredString(width / 2, height / 2 - 30,
                        "in recognition of the publication of the paper titled")
    c.setFont("Helvetica-Bold", 13)
    c.setFillColor(colors.HexColor("#0d1b5e"))
    c.drawCentredString(width / 2, height / 2 - 62,
                        f'"{article.title}"')
    c.setFont("Helvetica", 13)
    c.setFillColor(colors.HexColor("#333333"))
    c.drawCentredString(width / 2, height / 2 - 84,
                        "published in Online Journal Publishing System,")
    c.drawCentredString(width / 2, height / 2 - 104,
                        f"Published on {article.created_at.strftime('%d %B %Y')}.")

    c.save()
    return response


def admin_all_articles(request):
    search = request.GET.get('search', '')
    articles = Article.objects.all().order_by('-created_at')
    if search:
        articles = articles.filter(
            title__icontains=search
        ) | Article.objects.filter(
            keywords__icontains=search
        )
        articles = articles.order_by('-created_at')

    for a in articles:
        try:
            customer = Customer.objects.get(email=a.customer_email)
            a.customer_name = customer.fullname
        except:
            a.customer_name = a.customer_email

    return render(request, 'admin_all_articles.html', {
        'articles': articles,
        'search': search,
    })


def my_articles(request):
    email = request.session.get('email')
    articles = Article.objects.filter(
        customer_email=email
    ).prefetch_related('comments').order_by('-created_at')
    return render(request, 'my_articles.html', {
        'articles': articles,
        'email': email,
    })
