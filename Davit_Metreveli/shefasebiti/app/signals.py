from django.db.models.signals import post_save, post_delete
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile, Post, Follow


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=Post)
def increase_post_count(sender, instance, created, **kwargs):
    if created:
        profile = instance.author.profile
        profile.posts_count += 1
        profile.save()
        print(f"New post created by {instance.author.username}")


@receiver(post_delete, sender=Post)
def decrease_post_count(sender, instance, **kwargs):
    profile = instance.author.profile
    profile.posts_count -= 1
    profile.save()
    print(f"Post deleted: {instance.title}")


@receiver(post_save, sender=Follow)
def increase_followers(sender, instance, created, **kwargs):
    if created:
        profile = instance.following.profile
        profile.followers_count += 1
        profile.save()


@receiver(post_delete, sender=Follow)
def decrease_followers(sender, instance, **kwargs):
    profile = instance.following.profile
    profile.followers_count -= 1
    profile.save()