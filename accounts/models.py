from django.contrib.auth.models import AbstractUser


# فعلا خالیه ولی از اول باید باشه، بعدا عوض کردنش دردسره
# شماره تماس، تاریخ تولد و کد یکبارمصرف رو علی اضافه می‌کنه
class User(AbstractUser):
    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"
