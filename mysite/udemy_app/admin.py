from django.contrib import admin
from .models import (UserProfile,Student,Teacher,Course,Solve,Answer,Assignment,Lesson,Exam,ExamResult,Question,Certificate,Review)

admin.site.register(UserProfile)
admin.site.register(Student)
admin.site.register(Teacher)
admin.site.register(Course)
admin.site.register(Solve)
admin.site.register(Answer)
admin.site.register(Exam)
admin.site.register(ExamResult)
admin.site.register(Question)
admin.site.register(Certificate)
admin.site.register(Review)
admin.site.register(Lesson)
admin.site.register(Assignment)

