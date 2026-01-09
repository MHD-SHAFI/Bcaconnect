from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    roll_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=50)
    dob = models.DateField()
    phone = models.CharField(max_length=10)
    address = models.CharField(max_length=200)
    course = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Staff(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    employee_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=50)
    dob = models.DateField()
    phone = models.CharField(max_length=10)
    qualification = models.CharField(max_length=100, default='')

    def __str__(self):
        return self.name

class Subject(models.Model):
    sname = models.CharField(max_length=50)

    def __str__(self):
        return self.sname

class Semester(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    sem = models.CharField(max_length=10)

    def __str__(self):
        return self.sem + " - " + self.subject.sname

class Syllabus(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    syl = models.FileField(upload_to='media/')

class Timetable(models.Model):
    SEMESTER_CHOICES = [
        ('SEM 1', 'SEMESTER 1'),
        ('SEM 2', 'SEMESTER 2'),
        ('SEM 3', 'SEMESTER 3'),
        ('SEM 4', 'SEMESTER 4'),
        ('SEM 5', 'SEMESTER 5'),
        ('SEM 6', 'SEMESTER 6')
    ]
    semester=models.CharField(max_length=100,default='',choices=SEMESTER_CHOICES)
    day = models.CharField(max_length=10, default='')
    period1 = models.CharField(max_length=50)
    period2 = models.CharField(max_length=50)
    period3 = models.CharField(max_length=50)
    period4 = models.CharField(max_length=50)
    period5 = models.CharField(max_length=50)

class Assignsub(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    def __str__(self):
        return self.subject.sname

class Academiccalender(models.Model):
    date = models.DateField()
    occation = models.CharField(max_length=100)

class Announcement(models.Model):
    content = models.CharField(max_length=200)
    date = models.DateField(auto_now=True)

class Studymaterial(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE, null=True, blank=True)
    subject = models.ForeignKey(Assignsub, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=100,default='')
    material = models.FileField(upload_to='studymaterial/')

class Assignment(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ]

    subject = models.ForeignKey(Assignsub,on_delete=models.CASCADE,default='')
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    pubdate = models.DateField(auto_now_add=True)
    duedate = models.DateField()
    status = models.CharField(
        max_length=8,
        choices=STATUS_CHOICES,
        default='active'
    )

class Submitassignment(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add = True)
    file = models.FileField(upload_to='assignment/')

class Examshedule(models.Model):
    semester = models.ForeignKey(Semester,on_delete=models.CASCADE)
    date = models.DateField()
    time = models.CharField(max_length=30,default='')

class Inmark(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    assign1 = models.PositiveIntegerField(validators=[MinValueValidator(0),MaxValueValidator(2)])
    assign2 = models.PositiveIntegerField(validators=[MinValueValidator(0), MaxValueValidator(3)])
    assign3 = models.PositiveIntegerField(validators=[MinValueValidator(0), MaxValueValidator(5)])
    total = models.CharField(max_length=2)

    def save(self,*args,**kwargs):
        self.total = self.assign1 + self.assign2 + self.assign3
        super(Inmark, self).save(*args,**kwargs)

    def __str__(self):
        return self.total

class Stdperformance(models.Model):
    GRADE_CHOICES = [
        ('A+', 'A+'),
        ('A', 'A'),
        ('B+', 'B+'),
        ('B', 'B'),
        ('C+', 'C+'),
        ('C', 'C'),
        ('D+', 'D+'),
        ('D', 'D'),
        ('F', 'F'),
    ]

    PERFORMANCE_CHOICES = [
        ('outstanding', 'OUTSTANDING'),
        ('great', 'GREAT'),
        ('active', 'ACTIVE'),
        ('good', 'GOOD'),
        ('bad', 'BAD'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    grade = models.CharField(
        max_length=8,
        choices=GRADE_CHOICES,
        default=''
    )
    performance = models.CharField(
        max_length=20,
        choices=PERFORMANCE_CHOICES,
        default=''
    )

class Feedback(models.Model):
    RATING_CHOICES = [
        (1, "Very Poor"),
        (2, "Poor"),
        (3, "Average"),
        (4, "Good"),
        (5, "Excellent"),
    ]

    student = models.ForeignKey("Student", on_delete=models.CASCADE)
    staff = models.ForeignKey("Staff", on_delete=models.CASCADE, null=True, blank=True)
    subject = models.ForeignKey("Subject", on_delete=models.CASCADE, null=True, blank=True)

    rating = models.IntegerField(choices=RATING_CHOICES, default=3)
    comments = models.TextField(blank=True)
    response = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
