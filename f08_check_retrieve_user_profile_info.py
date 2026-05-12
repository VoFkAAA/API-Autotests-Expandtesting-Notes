import f01_data
import f03_receive_data


def test_positive_200_retrieve_profile_info_without_update():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Логин
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    # Проверка логина
    assert login_response is not None
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Передать токен с запросом на получение profile info
    retrieve_response = f03_receive_data.retrieve_profile_info(token)

    assert retrieve_response.status_code == 200

    body_data = retrieve_response.json()

    assert body_data["success"] == True
    assert body_data["status"] == 200
    assert body_data["message"] == "Profile successful"

    # Проверка "вложенного" списка

    inv_data = body_data["data"]

    assert inv_data["id"] is not None
    assert isinstance(inv_data["id"], str)
    ## Проверить, что формат данных токена - строка (string)
    ## Можно проверить и остальные поля на соответствие типов данных

    assert inv_data["name"] == f01_data.body_register_user_1["name"]
    assert inv_data["email"] == f01_data.body_register_user_1["email"]

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200


def test_positive_200_retrieve_profile_info_after_update():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Логин
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    # Проверка логина
    assert login_response is not None
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Передать токен с запросом
    retrieve_response = f03_receive_data.update_user_profile(
        f01_data.body_update_user_1_all_fields, token
    )

    assert retrieve_response.status_code == 200

    body_data = retrieve_response.json()

    assert body_data["success"] == True
    assert body_data["status"] == 200
    assert body_data["message"] == "Profile updated successful"

    # Проверка "вложенного" списка

    inv_data = body_data["data"]

    assert inv_data["id"] is not None
    assert isinstance(inv_data["id"], str)
    ## Проверить, что формат данных токена - строка (string)
    ## Можно проверить и остальные поля на соответствие типов данных

    assert inv_data["name"] == f01_data.body_update_user_1_all_fields["name"]
    assert inv_data["phone"] == f01_data.body_update_user_1_all_fields["phone"]
    assert inv_data["company"] == f01_data.body_update_user_1_all_fields["company"]

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200


def test_negative_401_retrieve_profile_without_token():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Логин
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    # Проверка логина
    assert login_response is not None
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    retrieve_response = f03_receive_data.retrieve_profile_info_without_token()

    assert retrieve_response.status_code == 401

    body_data = retrieve_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 401
    assert (
        body_data["message"]
        == "No authentication token specified in x-auth-token header"
    )

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200
