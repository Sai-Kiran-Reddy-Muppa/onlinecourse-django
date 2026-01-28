from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Course, Question, Choice, Submission, Enrollment


@login_required
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrollment = Enrollment.objects.get(user=request.user, course=course)

    submission = Submission.objects.create(enrollment=enrollment)

    for question in Question.objects.filter(course=course):
        selected_choice_id = request.POST.get(f'question_{question.id}')
        if selected_choice_id:
            choice = Choice.objects.get(id=selected_choice_id)
            submission.choices.add(choice)

    submission.save()

    return redirect(
        'show_exam_result',
        course_id=course.id,
        submission_id=submission.id
    )


@login_required
def show_exam_result(request, course_id, submission_id):
    submission = get_object_or_404(Submission, pk=submission_id)

    context = {
        'course': submission.enrollment.course,
        'score': submission.get_score(),
        'total': submission.get_total_score(),
        'submission': submission,
    }

    return render(request, 'courses/exam_result.html', context)