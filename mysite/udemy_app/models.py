from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG',default='+996')
    age = models.PositiveSmallIntegerField(default=0)
    profile_image = models.ImageField(upload_to='profile_image/')
    full_name = models.CharField(max_length=100)
    ROLE_CHOICES = (
    ('teacher','teacher'),
    ('student','student')
    )
    role = models.CharField(max_length=7,choices=ROLE_CHOICES,default='student')

class Teacher(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    biography = models.TextField()

class Student(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

class Course(models.Model):
    course_name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.PositiveIntegerField(default=0)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    LEVEL_CHOICES = (
    ('начинающий','начинающий'),
    ('средний','средний'),
    ('продвинутый','продвинутый')
    )
    level = models.CharField(max_length=11,choices=LEVEL_CHOICES,default='начинающий')
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    def __str__(self):
        return self.course_name

class Lesson(models.Model):
    title = models.TextField()
    video = models.FileField(upload_to='lesson_video/')
    content = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

class Assignment(models.Model):
    title = models.TextField()
    description = models.TextField()
    due_date = models.DateField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

class Solve(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    solve_file = models.FileField(upload_to='submissions/', blank=True, null=True)
    solve_text = models.TextField(blank=True)

class Exam(models.Model):
    title = models.TextField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

class ExamResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    score = models.SmallIntegerField()
    passed = models.BooleanField(default=False)

class Question(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    question_name = models.CharField(max_length=100)

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    ANSWER_CHOICES = (
    ('A','A'),
    ('B','B'),
    ('C','C'),
    ('D','D'),
    )
    answer = models.CharField(max_length=1,choices=ANSWER_CHOICES)

class Certificate(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    issued_at = models.DateField(auto_now_add=True)
    certfile = models.FileField(upload_to='certificate/')

class Review(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 6)],null=True, blank=True)


