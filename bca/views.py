import smtplib

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .forms import *
from django.contrib.auth import authenticate, login, logout
from django.db.models import Q
from django.contrib.auth.models import User

# Create your views here.
@login_required(login_url='/bca/')
def adhome(request):
    return render(request, 'adminindex.html')


def logout_get(request):
    logout(request)
    return redirect('/bca/')

@login_required(login_url='/bca/')
def staff_register(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        staff_form = StaffRegisterForm(request.POST)

        if user_form.is_valid() and staff_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data["password"])
            user.save()

            staff = staff_form.save(commit=False)
            staff.user = user
            staff.save()

            login(request,user)
            messages.success(request, "Staff added successfully ✅")
            return redirect('/bca/adhome/')

    else:
        user_form = UserRegisterForm()
        staff_form = StaffRegisterForm()
    return render(request, 'Register-staff.html', {'user_form':user_form , 'staff_form':staff_form})

@login_required(login_url='/bca/')
def viewstaff(request):
    q = request.GET.get("q")

    if q:
        data = Staff.objects.filter(
            Q(name__icontains=q) |
            Q(phone__icontains=q) |
            Q(qualification__icontains=q)
        )
    else:
        data = Staff.objects.all()

    return render(request, "View-staff.html", {"data": data})

@login_required(login_url='/bca/')
def editstaff(request, id):
    staff = get_object_or_404(Staff, id=id)

    if request.method == 'POST':
        form = StaffRegisterForm(request.POST, instance=staff)
        if form.is_valid():
            form.save()
            messages.success(request, "Staff edited successfully ✅")
            return redirect('/bca/adhome/')  # after saving, reload page
    else:
        form = StaffRegisterForm(instance=staff)

    return render(request, 'Edit-staff.html', {'form': form, 'staff': staff})

@login_required(login_url='/bca/')
def deletestaff(request, id):
    try:
        staff = Staff.objects.get(id=id)
        if staff.user:
            staff.user.delete()
        staff.delete()
        messages.success(request, "Staff deleted successfully ✅")
    except Staff.DoesNotExist:
        pass

    dat = Staff.objects.all()

    return render(request, 'View-staff.html', {'data':dat})



@login_required(login_url='/bca/')
def student_register(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        student_form = StudentRegisterForm(request.POST)
        if user_form.is_valid() and student_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data["password"])
            user.save()

            student = student_form.save(commit=False)
            student.user = user
            student.save()

            login(request,user)
            messages.success(request, "Student added successfully ✅")
            return redirect('/bca/adhome/')

    else:
        user_form = UserRegisterForm()
        student_form = StudentRegisterForm()
    return render(request, 'Register-student.html', {'user_form':user_form , 'student_form':student_form})

@login_required(login_url='/bca/')
def viewstudents(request):
    query = request.GET.get('q', '').strip()

    if query:
        data = Student.objects.filter(
            Q(name__icontains=query) |
            Q(phone__icontains=query) |
            Q(address__icontains=query) |
            Q(course__icontains=query)
        )
    else:
        data = Student.objects.all()

    return render(request, 'View-student.html', {'data': data, 'query': query})

@login_required(login_url='/bca/')
def editstudent(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentRegisterForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student edited successfully ✅")
            return redirect('/bca/adhome/')  # after saving, reload page
    else:
        form = StudentRegisterForm(instance=student)

    return render(request, 'Edit-student.html', {'form': form, 'student': student})

@login_required(login_url='/bca/')
def deletestudent(request, id):
    try:
        student = Student.objects.get(id=id)
        if student.user:
            student.user.delete()
        student.delete()
        messages.success(request, "Student deleted successfully ✅")
    except Student.DoesNotExist:
        pass

    dat = Student.objects.all()

    return render(request, 'View-student.html', {'data':dat})

from django.contrib import messages
from django.contrib.auth import authenticate, login

def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)

                if hasattr(user, "student"):
                    return redirect('/bca/stdhome/')
                elif hasattr(user, "staff"):
                    return redirect('/bca/stfhome/')
                else:
                    return redirect('/bca/adhome/')
            else:
                # 🔴 Login failed
                messages.error(request, "Invalid username or password")
    else:
        form = LoginForm()

    return render(request, 'Login.html', {'form': form})




@login_required(login_url='/bca/')
def addsubject(request):
    query = request.GET.get('q', '').strip()

    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Subject added successfully ✅")
            return redirect('/bca/addsubject/')
    else:
        form = SubjectForm()

    if query:
        dat = Subject.objects.filter(sname__icontains=query)
    else:
        dat = Subject.objects.all()

    return render(request, 'Add-subject.html', {
        'form': form,
        'data': dat,
        'query': query
    })

@login_required(login_url='/bca/')
def deletesubject(request,id):
    Subject.objects.filter(id=id).delete()
    messages.success(request, "Subject deleted successfully ✅")
    return redirect('/bca/adhome/')



@login_required(login_url='/bca/')
def assignsubject(request):
    if request.method == 'POST':
        form = AssignsubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Subject assigned successfully ✅")
            return redirect('/bca/adhome/')
    else:
        form = AssignsubjectForm()
        data = Assignsub.objects.all()
    return render(request, 'Add-Assignsubject.html', {'form':form, 'data':data})


@login_required(login_url='/bca/')
def deleteassign(request, id):
    Assignsub.objects.filter(id=id).delete()
    messages.success(request, "Assigned Subject deleted successfully ✅")
    return redirect('assign_sub')


@login_required(login_url='/bca/')
def semester(request):
    return render(request, 'Semester.html')

@login_required(login_url='/bca/')
def addsemester(request):
    query = request.GET.get('search', '')  # Get search text from URL

    if request.method == 'POST':
        form = SemesterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Semester added successfully ✅")
            return redirect('/bca/addsemester/')   # redirect back to same page
    else:
        form = SemesterForm()

    # If search is empty → show all
    if query:
        dat = Semester.objects.filter(sem__icontains=query).order_by('sem')
    else:
        dat = Semester.objects.all().order_by('sem')

    return render(request, 'Add-semester.html', {
        'form': form,
        'dat': dat,
        'query': query
    })

@login_required(login_url='/bca/')
def deletesemester(request, id):
    semester = get_object_or_404(Semester, id=id)
    semester.delete()
    messages.success(request, "Semester deleted successfully ✅")
    # dat = Semester.objects.all()
    return redirect('add_sem')

@login_required(login_url='/bca/')
def addsyllabus(request):
    query = request.GET.get('q')  # <-- SAME NAME

    if request.method == 'POST':
        form = SyllabusForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Syllabus added successfully ✅")
            return redirect('/bca/addsyllabus/')
    else:
        form = SyllabusForm()
        data = Syllabus.objects.all()

        if query:
            data = Syllabus.objects.filter(
                Q(subject__sname__icontains=query) |
                Q(syl__icontains=query)
            )

    return render(request, 'Add-syllabus.html', {
        'form': form,
        'data': data,
        'query': query
    })

@login_required(login_url='/bca/')
def deletesyllabus(request, id):
    Syllabus.objects.filter(id=id).delete()
    messages.success(request, "Syllabus deleted successfully ✅")
    return redirect('/bca/addsyllabus/')

@login_required(login_url='/bca/')
def addtimetable(request):
    query = request.GET.get('q')  # <-- GET search keyword

    if request.method == 'POST':
        form = TimetableForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Timetable added successfully ✅")
            return redirect('/bca/addtimetable/')  # Redirect back to same page
    else:
        form = TimetableForm()

    # 🔍 Apply search filter
    if query:
        data = Timetable.objects.filter(
            Q(semester__icontains=query) |
            Q(day__icontains=query) |
            Q(period1__icontains=query) |
            Q(period2__icontains=query) |
            Q(period3__icontains=query) |
            Q(period4__icontains=query) |
            Q(period5__icontains=query)
        ).order_by('semester')
    else:
        data = Timetable.objects.all().order_by('semester')

    return render(request, 'Add-timetable.html', {
        'form': form,
        'data': data,
        'query': query
    })

@login_required(login_url='/bca/')
def edittimetable(request, id):
    timetable = get_object_or_404(Timetable, id=id)
    if request.method == "POST":
        form = TimetableForm(request.POST, instance=timetable)
        if form.is_valid():
            form.save()
            data = Timetable.objects.all()
            messages.success(request, "Timetable edited successfully ✅")
            return render(request, "partials/timetable_table.html", {"data": data})
    else:
        form = TimetableForm(instance=timetable)

    return render(request, "partials/timetable_edit_form.html", {"form": form, "timetable": timetable})

@login_required(login_url='/bca/')
def deletetimetable(request, id):
    Timetable.objects.filter(id=id).delete()
    messages.success(request, "Timetable deleted successfully ✅")
    return redirect('/bca/adhome/')


@login_required(login_url='/bca/')
def academiccalender(request):
    if request.method == 'POST':
        form = AcademiccalenderForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Added successfully ✅")
            return redirect('/bca/adhome/')
    else:
        form = AcademiccalenderForm()
        dat = Academiccalender.objects.all().order_by('date')
    return render(request, 'Add-academiccalender.html', {'form':form , 'dat':dat})

@login_required(login_url='/bca/')
def deletecalender(request, id):
    Academiccalender.objects.filter(id=id).delete()
    messages.success(request, "Deleted successfully ✅")
    return redirect('/bca/adhome/')

@login_required(login_url='/bca/')
def academic(request):
    data = Academiccalender.objects.all().order_by('date')
    return render(request, 'View-academic calender.html', {'dat':data})


@login_required(login_url='/bca/')
def announcement(request):
    if request.method == 'POST':
        form = AnnouncementForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Announcement added successfully ✅")
            return redirect('/bca/announcement/')
    else:
        form = AnnouncementForm()
        dat = Announcement.objects.all().order_by('date')
    return render(request, 'Announcement.html', {'form':form , 'data':dat})

@login_required(login_url='/bca/')
def deleteannouncement(request, id):
    Announcement.objects.filter(id=id).delete()
    messages.success(request, "Announcement deleted successfully ✅")
    return redirect('/bca/announcement/')


@login_required(login_url='/bca/')
def stfhome(request):
    return render(request, 'Staff-dash.html')

@login_required
def view_profile(request):
    user = request.user

    profile = None
    role = None

    try:
        profile = user.student
        role = "student"
        base_template = "base-std.html"
    except:
        try:
            profile = user.staff
            role = "staff"
            base_template = "base-stf.html"
        except:
            role = "unknown"
            base_template = "base-std.html"

    return render(request, "View-profile.html", {
        "user": user,
        "profile": profile,
        "role": role,
        "base_template": base_template
    })

@login_required(login_url='/bca/')
def edit_profile(request):
    user = request.user

    if hasattr(user, "student"):
        profile = user.student
        role = "student"
        base_template = "base-std.html"
    elif hasattr(user, "staff"):
        profile = user.staff
        role = "staff"
        base_template = "base-stf.html"
    else:
        role = "unknown"
        profile = None
        base_template = "base-std.html"

    if request.method == "POST" and profile:
        profile.name = request.POST.get("name")
        profile.dob = request.POST.get("dob")
        profile.phone = request.POST.get("phone")

        if role == "student":
            profile.address = request.POST.get("address")
            profile.course = request.POST.get("course")
        else:
            profile.qualification = request.POST.get("qualification")

        profile.save()
        messages.success(request, "Profile edited successfully ✅")
        return redirect("/bca/profile/")

    return render(request, "Edit-Profile.html", {
        "user": user,
        "profile": profile,
        "role": role,
        "base_template": base_template
    })


@login_required(login_url='/bca/')
def viewassignsub(request):
    lid = request.user.id
    staff = Staff.objects.get(user_id = lid)
    data = Assignsub.objects.filter(staff=staff)
    return render(request, 'Viewstf_assignsub.html',{'data':data} )

@login_required(login_url='/bca/')
def studymat(request):
    staff = Staff.objects.get(user=request.user)

    if request.method == 'POST':
        form = StudymaterialForm(request.POST, request.FILES, staff=staff)
        if form.is_valid():
            study = form.save(commit=False)
            study.staff = staff
            study.save()
            messages.success(request, "Study material added successfully ✅")
            return redirect('/bca/stfhome/')
    else:
        form = StudymaterialForm(staff=staff)

    dat = Studymaterial.objects.filter(staff=staff)
    return render(request, 'Studymaterial.html', {'form': form, 'data': dat})

@login_required(login_url='/bca/')
def deletestudy(request, id):
    Studymaterial.objects.filter(id=id).delete()
    messages.success(request, "Study material deleted successfully ✅")
    return redirect('/bca/stfhome/')


@login_required(login_url='/bca/')
def assignment(request):
    staff = Staff.objects.get(user=request.user)

    assigned_subjects = Assignsub.objects.filter(staff=staff)

    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.staff = staff
            assignment.save()
            messages.success(request, "Assignment added successfully ✅")
            return redirect('/bca/stfhome/')
    else:
        form = AssignmentForm()
        form.fields['subject'].queryset = assigned_subjects  # 🔥 Only the staff’s subjects

    dat = Assignment.objects.filter(subject__in=assigned_subjects)  # 🔥 Correct filtering
    return render(request, 'Assignment.html', {'form': form, 'data': dat})

@login_required(login_url='/bca/')
def editassignment(request,id):
    easid = get_object_or_404(Assignment, id=id)
    if request.method == 'POST':
        form = AssignmentForm(request.POST,instance=easid)
        if form.is_valid():
            form.save()
            messages.success(request, "Assignment edited successfully ✅")
            return redirect('/bca/stfhome/')
    else:
        form = AssignmentForm(instance=easid)
    return render(request, 'Edit-assignment.html',{'form':form , 'easid':easid})

@login_required(login_url='/bca/')
def deleteassignment(request,id):
    Assignment.objects.get(id=id).delete()
    messages.success(request, "Assignment deleted successfully ✅")
    return redirect('/bca/stfhome/')

@login_required(login_url='/bca/')
def internalmark(request):
    query = request.GET.get('q', '').strip()

    if request.method == 'POST':
        form = InmarksForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Internal Mark added successfully ✅")
            return redirect('/bca/stfhome')
    else:
        form = InmarksForm()

        if query:
            data = Inmark.objects.filter(
                Q(student__name=query)
            )
        else:
            data = Inmark.objects.all().order_by('student')
    return render(request, 'InternalMarks.html', {'form':form , 'data':data})

@login_required(login_url='/bca/')
def editinternalmark(request,id):
    einid = get_object_or_404(Inmark,id=id)
    if request.method == 'POST':
        form = InmarksForm(request.POST,instance=einid)
        if form.is_valid():
            form.save()
            messages.success(request, "Internal Mark edited successfully ✅")
            return redirect('/bca/stfhome')
    else:
        form = InmarksForm(instance=einid)
    return render(request, 'Edit-internalmark.html', {'form':form , 'einid':einid})

@login_required(login_url='/bca/')
def deleteinternalmark(request,id):
    Inmark.objects.filter(id=id).delete()
    messages.success(request, "Internal Mark deleted successfully ✅")
    return redirect('/bca/stfhome/')


@login_required(login_url='/bca/')
def examshedule(request):
    query = request.GET.get('q', '').strip()

    if request.method == 'POST':
        form = ExamsheduleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Exam Shedule added successfully ✅")
            return redirect('/bca/examshedule/')
    else:
        form = ExamsheduleForm()

    if query:
        data = Examshedule.objects.filter(
            Q(semester__sem__icontains=query) |
            Q(semester__subject__sname__icontains=query) |
            Q(date__icontains=query)
        )
    else:
        data = Examshedule.objects.all()

    return render(request, 'Examshdule.html', {
        'form': form,
        'data': data,
        'query': query
    })


@login_required(login_url='/bca/')
def editexamshedule(request,id):
    examid = get_object_or_404(Examshedule,id=id)
    if request.method == 'POST':
        form = ExamsheduleForm(request.POST,instance=examid)
        if form.is_valid():
            form.save()
            messages.success(request, "Exam Shedule edited successfully ✅")
            return redirect('/bca/stfhome/')
    else:
        form = ExamsheduleForm(instance=examid)
    return render(request, 'Editexamshedule.html', {'form':form , 'examid':examid})

@login_required(login_url='/bca/')
def deleteexamshedule(request, id):
    Examshedule.objects.get(id=id).delete()
    messages.success(request, "Exam Shedule deleted successfully ✅")
    return redirect('/bca/stfhome/')


@login_required(login_url='/bca/')
def stdperformance(request):
    staff = Staff.objects.get(user=request.user)

    query = request.GET.get('q', '').strip()

    assigned_subjects = Subject.objects.filter(id__in=Assignsub.objects.filter(staff=staff).values_list('subject_id', flat=True))

    if request.method == 'POST':
        form = StdperformanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student Performance added successfully ✅")
            return redirect('/bca/stfhome/')
    else:
        form = StdperformanceForm()
        form.fields['subject'].queryset = assigned_subjects
        dat = Stdperformance.objects.filter(subject__in=assigned_subjects)

        if query:
            dat = dat.filter(student__name__icontains=query)

    return render(request, 'Studentperformance.html',{'form':form , 'data':dat})

@login_required(login_url='/bca/')
def editstdperformance(request, id):
    estd = get_object_or_404(Stdperformance, id=id)
    if request.method == 'POST':
        form = StdperformanceForm(request.POST,instance=estd)
        if form.is_valid():
            form.save()
            messages.success(request, "Student Performace edited successfully ✅")
            return redirect('/bca/stfhome/')
    else:
        form = StdperformanceForm(instance=estd)
    return render(request, 'Edit-studentperformance.html',{'form':form, 'estd':estd})

@login_required(login_url='/bca/')
def deleteperformance(request, id):
    Stdperformance.objects.get(id=id).delete()
    messages.success(request, "Student performance deleted successfully ✅")
    return redirect('/bca/stfhome/')

@login_required(login_url='/bca/')
def subjectvisereport(request):
    staff = Staff.objects.get(user=request.user)
    query = request.GET.get('q', '').strip()

    assigned_subjects = Subject.objects.filter(
        id__in=Assignsub.objects.filter(staff=staff)
        .values_list('subject_id', flat=True)
    )

    data = Stdperformance.objects.filter(
        subject__in=assigned_subjects
    ).select_related('student', 'subject').order_by('student')

    if query:
        data = data.filter(student__name__icontains=query)

    return render(request, 'Subjectvise-Report.html', {
        'data': data
    })


@login_required(login_url='/bca/')
def stdhome(request):
    return render(request, 'student-dash.html')

@login_required(login_url='/bca/')
def semesternotes(request):
    query = request.GET.get('q', '').strip()

    if query:
        dat = Studymaterial.objects.filter(Q(subject__subject__sname__icontains=query))
    else:
        dat = Studymaterial.objects.all()

    return render(request, 'Semester-Notes.html', {
        'data': dat,
        'query': query
    })

@login_required(login_url='/bca/')
def syllabus(request):
    dat = Syllabus.objects.all()
    return render(request, 'View-Syllabus.html', {'data':dat})

@login_required(login_url='/bca/')
def timetable(request):
    query = request.GET.get('q', '').strip()

    if query:
        dat = Timetable.objects.filter(Q(semester__sem__icontains=query))
    else:
        dat = Timetable.objects.all()

    return render(request, 'Timetable.html', {
        'data': dat,
        'query': query
    })

@login_required(login_url='/bca/')
def notification(request):
    dat = Announcement.objects.all().order_by('date')
    return render(request, 'Notification.html', {'data':dat})


@login_required(login_url='/bca/')
def stdexam(request):
    dat = Examshedule.objects.all().order_by('date')
    return render(request, 'Student-Exam.html', {'data':dat})

@login_required(login_url='/bca/')
def viewassign(request):
    student = Student.objects.get(user=request.user)

    assignments = Assignment.objects.all()
    submitted_ids = Submitassignment.objects.filter(student=student).values_list('assignment_id', flat=True)
    return render(request,'View_assignment.html',{'data': assignments,'submitted_ids': submitted_ids})

@login_required(login_url='/bca/')
def submitassign(request, id):
    assignm = get_object_or_404(Assignment,id=id)
    student = Student.objects.get(user = request.user)

    if request.method == 'POST':
        form = SubmitassignmentForm(request.POST,request.FILES)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.assignment = assignm
            submission.student = student
            submission.save()
            messages.success(request, "Assignment Submitted successfully ✅")
            return redirect('/bca/stdhome/')
    else:
        form = SubmitassignmentForm()
    return render(request,'Submit_Assignment.html',{'form':form,'assignment':assignm})

@login_required(login_url='/bca/')
def sendfeedback(request):
    student = Student.objects.get(user = request.user)
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            fb = form.save(commit=False)
            fb.student = student
            fb.save()
            messages.success(request, "Feedback send successfully ✅")
            return redirect('/bca/stdhome/')
        else:
            print(form.errors)
    else:
        form = FeedbackForm()
        data = Feedback.objects.filter(student = student).order_by('created_at')
    return render(request, 'Send-Feedback.html', {'form':form, 'data':data})

@login_required(login_url='/bca/')
def replyfeedback(request, id):
    user = request.user
    rep = get_object_or_404(Feedback, id=id)

    if request.method == 'POST':
        form = ReplyFeedbackForm(request.POST, instance=rep)
        if form.is_valid():
            form.save()
            if hasattr(user, "staff"):
                return redirect("/bca/stfhome/")
            elif user.is_superuser or user.is_staff:
                return redirect("/bca/adhome/")
            else:
                return redirect("/bca/")
    else:
        form = ReplyFeedbackForm(instance=rep)
    return render(request, "Reply-Feedback.html", {"form": form, "rep": rep})

@login_required(login_url='/bca/')
def viewfeedback(request):
    data = Feedback.objects.all().order_by('created_at')
    return render(request, 'View-feedback.html', {'data':data})

@login_required(login_url='/bca/')
def viewfeedback2(request):
    data = Feedback.objects.all().order_by('created_at')
    return render(request, 'View-feedback2.html', {'data':data})

@login_required(login_url='/bca/')
def viewinternal(request):
    student = Student.objects.get(user=request.user)
    data = Inmark.objects.filter(student=student)
    return render(request, 'View-internalmark.html', {'data':data})

@login_required(login_url='/bca/')
def change_password(request):
    user = request.user

    # 🔹 Decide base template
    if user.is_superuser:
        base_template = 'adminindex.html'
    elif Student.objects.filter(user=user).exists():
        base_template = 'student-dash.html'
    elif Staff.objects.filter(user=user).exists():
        base_template = 'Staff-dash.html'
    else:
        base_template = 'adminindex.html'  # fallback

    if request.method == 'POST':
        old_pass = request.POST.get('old_password')
        new_pass = request.POST.get('new_password')
        confirm_pass = request.POST.get('confirm_password')

        if not user.check_password(old_pass):
            messages.error(request, 'Old password is incorrect.')
        elif new_pass != confirm_pass:
            messages.error(request, 'New passwords do not match.')
        else:
            user.set_password(new_pass)
            user.save()
            messages.success(request, 'Password changed successfully.')
            return redirect('/bca/')  # or dashboard

    return render(request, 'partials/Change-Password.html', {
        'base_template': base_template
    })

def forgot_password(request):
    return render(request,'forgotpassword.html')

def forgotpassword_post(request):


    email=request.POST['email']
    print(email)

    if User.objects.filter(username=email).exists():

        import random
        new_pass = random.randint(00000, 99999)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("bcaconnect05@gmail.com", " iwcjjnvhmairdskq")  # App Password
        to = email
        subject = "New Password"
        body = " Dear User , This is to confirm that the password for your account has been successfully changed . If you made this change, no further action is required. If you did not request this password change, please contact us immediately at bcaconnect05@gmail.com to secure your account. For your security, we recommend using a strong, unique password and enabling two-factor authentication if available. Thank you, bcaconnect Team . NEW PASSWORD = " + str(new_pass)
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
        server.quit()

        user = User.objects.get(username=email)
        user.set_password(str(new_pass))
        user.save()

        return redirect('/bca/')
    else:
        messages.warning(request, 'email not  exists')
        return redirect('/bca/forgotpassword/')