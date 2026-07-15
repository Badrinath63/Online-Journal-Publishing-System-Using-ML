"""
URL configuration for onlinepublication project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from publicationapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index,name="index"),
    path('about', views.about, name="about"),
    path('contact', views.contact, name="contact"),
    path('admin_login', views.admin_login, name="admin_login"),
    path('admin_home', views.admin_home, name="admin_home"),
    path('view_contact', views.view_contact, name="view_contact"),
    path('view_customers', views.view_customers, name="view_customers"),
    path('admin_add_notification', views.admin_add_notification, name="admin_add_notification"),
    path('admin_view_notification/', views.admin_view_notification, name='admin_view_notification'),
    path('admin_delete_not/<int:id>/', views.admin_delete_not, name='admin_delete_not'),
    path('admin_change_password', views.admin_change_password, name='admin_change_password'),
    path('admin_logout', views.admin_logout, name='admin_logout'),
    path('customer_registration', views.customer_registration, name='customer_registration'),
    path('customer_login', views.customer_login, name='customer_login'),
    path('accept_customer/<int:id>/', views.accept_customer, name='accept_customer'),
    path('reject_customer/<int:id>/', views.reject_customer, name='reject_customer'),
    path('customer_home', views.customer_home, name='customer_home'),
    path('customer_view_notification', views.customer_view_notification, name="customer_view_notification"),
    path('customer_change_password', views.customer_change_password, name="customer_change_password"),
    path('customer_profile', views.customer_profile, name="customer_profile"),
    path('updateprofile', views.updateprofile, name='updateprofile'),
    path('u_updateprofile', views.u_updateprofile, name='u_updateprofile'),
    path('del_con/<int:id>', views.del_con, name="del_con"),
    path('customer_logout', views.customer_logout, name="customer_logout"),
    path('forgot_password', views.forgot_password, name="forgot_password"),
    path('customer_verify_otp', views.customer_verify_otp, name="customer_verify_otp"),
    path('reset_password', views.reset_password, name="reset_password"),
    path('add_publication', views.add_publication, name="add_publication"),
    path('add_research', views.add_research, name="add_research"),
    path('view_research/',views.view_research,name='view_research'),
    path('my_publications', views.my_publications,name='my_publications'),
    path('view_all_publications', views.view_all_publications,name='view_all_publications'),
    path('admin_view_all_publications', views.admin_view_all_publications,name='admin_view_all_publications'),
    # path('delete_publication/<int:id>',views.delete_publication,name='delete_publication'),
    # path('update_publication/<int:id>',views.update_publication,name='update_publication'),
    path('edit_publication/<int:id>/', views.edit_publication, name='edit_publication'),
    path('delete_publication/<int:id>/', views.delete_publication, name='delete_publication'),
    path('accept_publication/<int:id>/',views.accept_publication,name='accept_publication'),
    path('reject_publication/<int:id>/',views.reject_publication,name='reject_publication'),
    path('review_publication/<int:id>/',views.review_publication,name='review_publication'),
    path('plagiarism_report/<int:pub_id>/', views.plagiarism_report, name='plagiarism_report'),
    path('admin_plagiarism_report/<int:pub_id>/', views.admin_plagiarism_report, name='admin_plagiarism_report'),
    path('toggle-like/<int:pub_id>/', views.toggle_like, name='toggle_like'),
    path('add-pub-comment/<int:pub_id>/', views.add_pub_comment, name='add_pub_comment'),
    path('add-article/', views.add_article, name='add_article'),
    path('my-articles/', views.my_articles, name='my_articles'),
    path('all-articles/', views.all_articles, name='all_articles'),
    path('article/edit/<int:article_id>/', views.edit_article, name='edit_article'),
    path('article/delete/<int:article_id>/', views.delete_article, name='delete_article'),
    path('add-article-comment/<int:article_id>/', views.add_article_comment, name='add_article_comment'),
    path('generate_content/', views.generate_content, name='generate_content'),
    path('publication/plagiarism/<int:pub_id>/', views.check_publication_plagiarism, name='check_publication_plagiarism'),
    path('admin_articles/', views.admin_all_articles, name='admin_all_articles'),
    path('admin_article_accept_<int:article_id>/', views.accept_article, name='accept_article'),
    path('admin_article_reject_<int:article_id>/', views.reject_article, name='reject_article'),
    path('admin_article_certificate_<int:article_id>/', views.download_certificate, name='download_certificate'),
    path('admin_article/<int:article_id>/generate-certificate/',
     views.generate_certificate,
     name='generate_certificate'),
]




if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
