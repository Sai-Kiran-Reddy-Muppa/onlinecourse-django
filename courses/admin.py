from django.contrib import admin
from .models import (
    Course,
    Lesson,
    Question,
    Choice,
    Instructor,
    Learner,
    Submission,
)

# ---------- Inlines ----------
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 2


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 2


# ---------- Admin Classes ----------
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title',)


class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ('text', 'grade')


class CourseAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]
    list_display = ('name',)


class InstructorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name')


class LearnerAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name')


# ---------- Register ----------
admin.site.register(Course, CourseAdmin)
admin.site.register(Lesson, LessonAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice)
admin.site.register(Instructor, InstructorAdmin)
admin.site.register(Learner, LearnerAdmin)
admin.site.register(Submission)