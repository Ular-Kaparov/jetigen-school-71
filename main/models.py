from django.db import models


class SiteSettings(models.Model):
    logo = models.ImageField(upload_to='logos/', verbose_name="Логотип школы", blank=True, null=True)
    
    hero_image = models.ImageField(upload_to='hero/', verbose_name="Главное фото (фоновое)", blank=True, null=True)
    
    title = models.CharField(max_length=255, verbose_name="Заголовок на главном экране", blank=True)
    subtitle = models.TextField(verbose_name="Подзаголовок (описание)", blank=True)
    logo_text = models.CharField(max_length=100, default="Общеобразовательная школа Жетиген", verbose_name="Текст логотипа", blank=True)
    
    about_title = models.CharField(max_length=100, default="О нашей школе", verbose_name="Заголовок 'О школе'", blank=True)
    about_description = models.TextField(verbose_name="Текст описания школы", blank=True)
    about_image = models.ImageField(upload_to='about/', verbose_name="Фото для блока 'О школе'", blank=True, null=True)

    contacts_hero_image = models.ImageField(upload_to='hero/contacts/', verbose_name="Фоновое изображение страницы Контакты", blank=True, null=True)
    reviews_hero_image = models.ImageField(upload_to='hero/reviews/', verbose_name="Фоновое изображение страницы Отзывы", blank=True, null=True)
    gallery_hero_image = models.ImageField(upload_to='hero/gallery/', verbose_name="Фоновое изображение страницы Галерея", blank=True, null=True)
    teachers_hero_image = models.ImageField(upload_to='hero/teachers/', verbose_name="Фоновое изображение страницы Преподаватели", blank=True, null=True)
    rewards_hero_image = models.ImageField(upload_to='hero/rewards/', verbose_name="Фоновое изображение страницы Награды", blank=True, null=True)
    mission_hero_image = models.ImageField(upload_to='hero/mission/', verbose_name="Фоновое изображение страницы Миссия", blank=True, null=True)

    footer_copy = models.CharField(max_length=255, verbose_name="Текст копирайта в футере", blank=True)
    address = models.CharField(max_length=255, verbose_name="Адрес", blank=True)
    phone = models.CharField(max_length=50, verbose_name="Телефон", blank=True)
    
    instagram_url = models.URLField(
        max_length=500, 
        verbose_name="Ссылка на Instagram", 
        blank=True, 
        null=True,
        help_text="Вставьте ссылку на Instagram"
    )
    
    facebook_url = models.URLField(
        max_length=500, 
        verbose_name="Ссылка на Facebook", 
        blank=True, 
        null=True,
        help_text="Вставьте ссылку на Facebook"
    )

    class Meta:
        verbose_name = "Основные настройки"
        verbose_name_plural = "Основные настройки"

    def __str__(self):
        return "Настройки контента лендинга"


class Application(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя ученика", blank=True)
    phone = models.CharField(max_length=20, verbose_name="Номер телефона", blank=True)
    instrument = models.CharField(max_length=100, verbose_name="Отделение/Класс", blank=True)
    age = models.PositiveIntegerField(verbose_name="Возраст ученика", blank=True, null=True)
    message = models.TextField(verbose_name="Комментарий", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заявки")

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"

    def __str__(self):
        return f"{self.name} - {self.phone}"


class Reward(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название награды", blank=True)
    image = models.ImageField(upload_to='rewards/', verbose_name="Изображение награды", blank=True, null=True)
    description = models.TextField(verbose_name="Описание", blank=True, null=True)
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок сортировки")

    class Meta:
        verbose_name = "Награда"
        verbose_name_plural = "Награды"
        ordering = ['order']

    def __str__(self):
        return self.title


class Teacher(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="ФИО учителя", blank=True)
    photo = models.ImageField(upload_to='teachers/', verbose_name="Фотография", blank=True, null=True)
    specialty = models.CharField(max_length=100, verbose_name="Специализация (напр. Математика)", blank=True)
    experience = models.CharField(max_length=100, verbose_name="Стаж/Регалии", blank=True)
    description = models.TextField(verbose_name="О себе", blank=True)
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок вывода")

    class Meta:
        verbose_name = "Учитель"
        verbose_name_plural = "Учителя"
        ordering = ['order']

    def __str__(self):
        return self.full_name


class Review(models.Model):
    name = models.CharField(max_length=100, verbose_name="ФИ клиента", blank=True)
    text = models.TextField(verbose_name="Текст отзыва", blank=True)
    rating = models.PositiveIntegerField(
        default=5, 
        verbose_name="Оценка (1-5)", 
        choices=[(i, str(i)) for i in range(1, 6)]
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    is_published = models.BooleanField(default=False, verbose_name="Опубликовать на сайте")

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ['-created_at']

    def __str__(self):
        return f"Отзыв от {self.name}"


class GalleryImage(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название фото", blank=True)
    image = models.ImageField(upload_to='gallery/', verbose_name="Фото", blank=True, null=True)
    caption = models.CharField(max_length=255, verbose_name="Описание", blank=True)
    event_date = models.CharField(max_length=50, verbose_name="Дата/Мероприятие", blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата загрузки")
    is_published = models.BooleanField(default=True, verbose_name="Опубликовать")

    class Meta:
        verbose_name = "Фото в галерее"
        verbose_name_plural = "Фото галереи"
        ordering = ['-created_at']

    def __str__(self):
        return self.title
    