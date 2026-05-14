from faker import Faker

fake = Faker()
# Faker — это библиотека, которая умеет генерировать:
# Имена (fake.name()), Email (fake.email()), Адреса (fake.address()), Телефоны (fake.phone_number()), Даты (fake.date_of_birth()) и др.

# ========== КОРРЕКТНЫЕ ДАННЫЕ ==========

body_register_user_1 = {
    "name": fake.name(),
    "email": fake.email(),
    "password": fake.password(),
}
body_register_user_2 = {
    "name": fake.name(),
    "email": fake.email(),
    "password": fake.password(),
}
body_register_user_3 = {
    "name": fake.name(),
    "email": fake.email(),
    "password": fake.password(),
}

body_register_user_4 = {
    "name": fake.name(),
    "email": fake.email(),
    "password": fake.password(),
}

body_register_user_5 = {
    "name": fake.name(),
    "email": fake.email(),
    "password": fake.password(),
}

body_update_user_1_required_only = {"name": fake.name()}

body_update_user_1_all_fields = {
    "name": fake.name(),
    "phone": fake.numerify("8926######1"),
    ## генерируются случайные цифры: 1 # = 1 цифра
    ## "1" в конце номера - для гарантии валидности:
    ## даже если будут нули, единица в конце гарантирует "существующий" номер
    "company": fake.company(),
}

body_update_user_2_required_only = {"name": fake.name()}

body_update_user_2_all_fields = {
    "name": fake.name(),
    "phone": fake.numerify("8926######1"),
    ## генерируются случайные цифры: 1 # = 1 цифра
    ## "1" в конце номера - для гарантии валидности:
    ## даже если будут нули, единица в конце гарантирует "существующий" номер
    "company": fake.company(),
}

body_update_user_3_required_only = {"name": fake.name()}

body_update_user_3_all_fields = {
    "name": fake.name(),
    "phone": fake.numerify("8926######1"),
    ## генерируются случайные цифры: 1 # = 1 цифра
    ## "1" в конце номера - для гарантии валидности:
    ## даже если будут нули, единица в конце гарантирует "существующий" номер
    "company": fake.company(),
}

body_forgot_password_required_field = {"email": fake.email()}


# ======== НЕКОРРЕКТНЫЕ ДАННЫЕ ========

invalid_data_register_empty_name = {
    "name": "",
    "email": fake.email(),
    "password": "user_123",
}

invalid_data_register_wrong_type_in_name = {
    "name": 12345,
    "email": fake.email(),
    "password": "user_123",
}

invalid_data_login_wrong_type_in_email = {
    "email": 12345,
    "password": "user_123",
}

invalid_data_login_unauthorized = {
    "email": "test_email@ya.ru",
    # не существующий в БД, но валидный email
    "password": "user_123",
}

invalid_data_body_update_user_1_required_only_wrong_type_in_name = {"name": 123456789}

invalid_data_body_update_user_1_all_fields_wrong_type_in_name = {
    "name": 123456789,
    "phone": fake.numerify("8926######1"),
    ## генерируются случайные цифры: 1 # = 1 цифра
    ## "1" в конце номера - для гарантии валидности:
    ## даже если будут нули, единица в конце гарантирует "существующий" номер
    "company": fake.company(),
}

body_forgot_password_not_full_email = {"email": "partofemail"}

body_forgot_password_wrong_type_in_email = {"email": 123456789}
