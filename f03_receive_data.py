import requests
import f01_data
import f02_config


def check_health_notes():
    return requests.get(f"{f02_config.base_URL}{f02_config.endpoint_health_check}")


def user_register(user_data):
    return requests.post(
        f"{f02_config.base_URL}{f02_config.endpoint_users_register}", json=user_data
    )


def user_login(user_data):
    return requests.post(
        f"{f02_config.base_URL}{f02_config.endpoint_users_login}",
        json=user_data,
    )


def update_user_profile(user_data, token):
    # Добавить заголовок с токеном (нужен для авторизации)
    # x-auth-token - из документации (Swagger)
    header_token = {"x-auth-token": token}
    return requests.patch(
        f"{f02_config.base_URL}{f02_config.endpoint_update_users_profile}",
        json=user_data,
        headers=header_token,
    )


def update_user_profile_without_token(user_data):
    # Функция БЕЗ токена (нужна для негативных проверок)
    return requests.patch(
        f"{f02_config.base_URL}{f02_config.endpoint_update_users_profile}",
        json=user_data,
    )


def delete_user_account(token):
    # Добавить заголовок с токеном (нужен для авторизации)
    # x-auth-token - из документации (Swagger)
    header_token = {"x-auth-token": token}
    return requests.delete(
        f"{f02_config.base_URL}{f02_config.endpoint_delete_account}",
        headers=header_token,
    )


def retrieve_profile_info(token):
    # Добавить заголовок с токеном (нужен для авторизации)
    # x-auth-token - из документации (Swagger)
    header_token = {"x-auth-token": token}
    return requests.get(
        f"{f02_config.base_URL}{f02_config.endpoint_retrieve_profile_info}",
        headers=header_token,
    )


def retrieve_profile_info_without_token():
    # Функция БЕЗ токена (нужна для негативных проверок)
    return requests.get(
        f"{f02_config.base_URL}{f02_config.endpoint_retrieve_profile_info}"
    )


def forgot_password(user_data):
    return requests.post(
        f"{f02_config.base_URL}{f02_config.endpoint_forgot_password}", json=user_data
    )
