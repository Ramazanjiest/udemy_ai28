from .views import UserProfileViewSet, StudentViewSet, TeacherViewSet, SolveViewSet, QuestionViewSet, ExamViewSet, \
    ExamResultViewSet, AssignmentViewSet, AnswerViewSet, LessonViewSet, CertificateViewSet, ReviewViewSet, \
    CourseListViewSet, CourseDetailSerializer, RegisterSerializer, CustomLoginView, LogoutView, RegisterView, \
    CourseDetailViewSet
from django.urls import path,include
from rest_framework import routers

router = routers.DefaultRouter()


router.register('user_profile',UserProfileViewSet,basename='user_profile')
router.register('students',StudentViewSet,basename='student')
router.register('teachers',TeacherViewSet,basename='teacher')
router.register('lessons',LessonViewSet,basename='lesson')
router.register('certificates',CertificateViewSet,basename='certificate')
router.register('reviews',ReviewViewSet,basename='review')
router.register('exams',ExamViewSet,basename='exam')
router.register('examresults',ExamResultViewSet,basename='examresult')
router.register('assignments',AssignmentViewSet,basename='assignment')
router.register('answers',AnswerViewSet,basename='answer')
router.register('solves',SolveViewSet,basename='solve')
router.register('questions',QuestionViewSet,basename='question')



urlpatterns = (
    path('',include(router.urls)),

    path('register/',RegisterView.as_view(),name='register'),
    path('login/',CustomLoginView.as_view(),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),


    path('course/',CourseListViewSet.as_view(),name='udemy-list'),
    path('coursedt/<int:pk>/',CourseDetailViewSet.as_view(),name='udemy-detail'),
)