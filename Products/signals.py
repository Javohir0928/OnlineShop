from django.dispatch import receiver
from django.contrib.auth.models import User
from allauth.account.signals import user_signed_up
from allauth.socialaccount.models import SocialAccount

@receiver(user_signed_up)
def populate_profile(sociallogin, user, **kwargs):
    if sociallogin.account.provider == 'google':
        user_data = user.socialaccount_set.filter(provider='google').first().extra_data
        user.first_name = user_data.get('given_name', '')
        user.last_name = user_data.get('family_name', '')
        user.save()

        # Здесь вы можете выполнить дополнительные действия с данными пользователя
        # Например, создать профиль пользователя или сохранить дополнительную информацию
        print(f"Новый пользователь зарегистрирован через Google: {user.email}")
        print(f"Дополнительные данные: {user_data}")