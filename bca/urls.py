"""
URL configuration for BcaConnect project.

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

from bca import views

urlpatterns = [
    path('',views.user_login),
    path('adhome/',views.adhome),
    path('staff_register/',views.staff_register, name="staff_register"),
    path('student_register/',views.student_register, name="student_register"),


    path('viewstaff/',views.viewstaff,name="viewstaff"),
    path('editstaff/<id>/',views.editstaff, name="editstaff"),
    path('deletestaff/<id>/',views.deletestaff,name="deletestaff"),

    path('viewstudent/',views.viewstudents),
    path('editstudent/<id>/',views.editstudent, name="editstudent"),
    path('deletestudent/<id>/',views.deletestudent),

    path('addsubject/',views.addsubject, name="add_sub"),
    path('deletesubject/<id>/',views.deletesubject),

    path('assignsubject/',views.assignsubject, name="assign_sub"),
    path('deleteassign/<id>/',views.deleteassign),

    path('semester/',views.semester),
    path('addsemester/',views.addsemester, name="add_sem"),
    path('deletesemester/<id>/',views.deletesemester),
    path('addsyllabus/',views.addsyllabus, name="add_syll"),
    path('deletesyllabus/<id>/',views.deletesyllabus),
    path('addtimetable/',views.addtimetable, name="add_time"),
    path('edittimetable/<id>/',views.edittimetable),
    path('deletetimetable/<id>/',views.deletetimetable),

    path('academiccalender/',views.academiccalender, name="academic_cal"),
    path('deletecalender/<id>/',views.deletecalender),

    path('announcement/',views.announcement, name="announcement"),
    path('deleteannouncement/<id>/',views.deleteannouncement),

    path('stfhome/',views.stfhome),
    path('profile/',views.view_profile),
    path('editprofile/',views.edit_profile,name="edit-profile"),
    path('viewassignsub/',views.viewassignsub),
    path('studymat/',views.studymat,name="study-mat"),
    path('deletestudy/<id>/',views.deletestudy),

    path('assignment/',views.assignment, name='add-assignment'),
    path('editassignment/<id>/',views.editassignment, name='edit-assignment'),
    path('deleteassignment/<id>/',views.deleteassignment),

    path('internalmark/',views.internalmark, name='internal-mark'),
    path('editinternalmark/<id>/',views.editinternalmark, name='edit-internal'),
    path('deleteinternalmark/<id>/',views.deleteinternalmark),

    path('examshedule/',views.examshedule, name='exam-schedule'),
    path('editexamshedule/<id>/',views.editexamshedule, name='edit-schedule'),
    path('deleteexamshedule/<id>/',views.deleteexamshedule),

    path('stdperformance/',views.stdperformance,name='std-perfor'),
    path('editstdperformance/<id>/',views.editstdperformance, name='edit-perfor'),
    path('deleteperformance/<id>/',views.deleteperformance),

    path('stdhome/',views.stdhome),
    path('semesternotes/',views.semesternotes),
    path('syllabus/',views.syllabus),
    path('timetable/',views.timetable),
    path('notification/',views.notification),
    path('academic/',views.academic),
    path('stdexam/',views.stdexam),
    path('viewassign/',views.viewassign),
    path('submitassign/<id>/',views.submitassign,name='submit_assignment'),
    path('sendfeedback/',views.sendfeedback, name='send-feedback'),
    path('viewfeedback/',views.viewfeedback),
    path('viewfeedback2/',views.viewfeedback2),
    path('replyfeedback/<id>/',views.replyfeedback, name='reply-feedback'),
    path('viewinternal/',views.viewinternal),
    path('subjectvicereport/',views.subjectvisereport),

    path('changepassword/',views.change_password, name="change_password"),

    path('forgotpassword/',views.forgot_password),
    path('forgotpassword_post/',views.forgotpassword_post),

    path('logout/',views.logout_get),

]
