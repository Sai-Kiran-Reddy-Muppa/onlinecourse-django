from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Question, Choice, Submission


@login_required
def submit(request, course_id):
    questions = Question.objects.all()

    Submission.objects.filter(
        user=request.user,
        question__in=questions
    ).delete()

    total_score = 0
    max_score = 0

    for question in questions:
        max_score += question.grade
        selected_choice_id = request.POST.get(f'question_{question.id}')

        if selected_choice_id:
            selected_choice = Choice.objects.get(id=selected_choice_id)

            Submission.objects.create(
                user=request.user,
                question=question,
                selected_choice=selected_choice
            )

            if selected_choice.is_correct:
                total_score += question.grade

    return render(request, 'courses/exam_result.html', {
        'score': total_score,
        'total': max_score,
    })


@login_required
def show_exam_result(request, course_id):
    submissions = Submission.objects.filter(user=request.user)

    total_score = 0
    max_score = 0

    for submission in submissions:
        max_score += submission.question.grade
        if submission.selected_choice.is_correct:
            total_score += submission.question.grade

    return render(request, 'courses/exam_result.html', {
        'score': total_score,
        'total': max_score,
        'submissions': submissions,
    })