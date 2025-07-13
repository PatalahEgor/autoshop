from django.core.mail import send_mail
from django.conf import settings

def send_order_confirmation(order):
    subject = f'Подтверждение заказа №{order.id}'
    message = (
        f'Здравствуйте, {order.first_name}!\n\n'
        f'Спасибо за ваш заказ в нашем магазине автозапчастей.\n'
        f'Номер заказа: {order.id}\n'
        f'Сумма заказа: {order.get_total_cost()} ₽\n\n'
        f'Детали заказа:\n'
        f'Имя: {order.first_name} {order.last_name}\n'
        f'Email: {order.email}\n'
        f'Телефон: {order.phone}\n'
        f'Адрес: {order.address}\n'
        f'Город: {order.city}\n'
        f'Почтовый индекс: {order.postal_code}\n\n'
        f'Товары в заказе:\n'
    )
    
    # Добавляем список товаров
    for item in order.items.all():
        message += f'- {item.product.name} x {item.quantity} = {item.get_cost()} ₽\n'
    
    message += f'\nИтого: {order.get_total_cost()} ₽\n\n'
    message += f'Мы свяжемся с вами для подтверждения заказа.\n\n'
    message += f'С уважением, команда магазина автозапчастей!'
    
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [order.email],
        fail_silently=False,
    )