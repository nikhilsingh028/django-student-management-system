
from django.db.models.signals import post_save, m2m_changed
from django.dispatch import receiver
from .models import Student, StudentProfile


@receiver(post_save, sender=Student)
def create_student_profile(sender, instance, created, raw=False, **kwargs):
    if created and not raw:
        StudentProfile.objects.get_or_create(
            student=instance,
            defaults={"name": instance.name}
        )
        print("Student profile created automatically!")


@receiver(m2m_changed, sender=Student.courses.through)
def course_changed(sender, instance, action, **kwargs):

    if action == "post_add":
        print("Course added to student!")

    elif action == "post_remove":
        print("Course removed from student!")

    elif action == "post_clear":
        print("All courses removed!")
