import f01_data
import f03_receive_data


def test_positive_200_update_user_profile_only_required():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Потом проверка логина
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response is not None, "Неверный логин и/или пароль"
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Передать токен с запросом
    response = f03_receive_data.update_user_profile(
        f01_data.body_update_user_1_required_only, token
    )

    assert response.status_code == 200

    body_data = response.json()

    assert body_data["success"] == True
    assert body_data["status"] == 200
    assert body_data["message"] == "Profile updated successful"

    inv_data = body_data["data"]

    assert inv_data["id"] is not None
    assert isinstance(inv_data["id"], str)
    ## Проверить, что формат данных токена - строка (string)
    ## Можно проверить и остальные поля на соответствие типов данных
    assert inv_data["name"] == f01_data.body_update_user_1_required_only["name"]

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200


def test_positive_200_update_user_profile_all_fields():

    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Потом проверка логина
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response is not None, "Неверный логин и/или пароль"
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Передать токен с запросом
    update_response = f03_receive_data.update_user_profile(
        f01_data.body_update_user_1_all_fields, token
    )

    assert update_response.status_code == 200

    body_data = update_response.json()

    assert body_data["success"] == True
    assert body_data["status"] == 200
    assert body_data["message"] == "Profile updated successful"

    inv_data = body_data["data"]
    ## Проверка "вложенного" списка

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


def test_negative_400_update_user_profile_only_required_wrong_type_in_name():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Потом проверка логина
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response is not None, "Неверный логин и/или пароль"
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Передать токен с запросом
    update_response = f03_receive_data.update_user_profile(
        f01_data.invalid_data_body_update_user_1_required_only_wrong_type_in_name, token
    )

    assert update_response.status_code == 400

    body_data = update_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "User name must be between 4 and 30 characters"

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200


def test_negative_400_update_user_profile_all_fields_wrong_type_in_name():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Потом проверка логина
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response is not None, "Неверный логин и/или пароль"
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Передать токен с запросом
    update_response = f03_receive_data.update_user_profile(
        f01_data.invalid_data_body_update_user_1_all_fields_wrong_type_in_name, token
    )

    assert update_response.status_code == 400

    body_data = update_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "User name must be between 4 and 30 characters"

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200


def test_negative_401_unauthorized():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Потом проверка некорректного логина
    fail_login_response = f03_receive_data.user_login(
        f01_data.invalid_data_login_unauthorized
    )

    assert fail_login_response.status_code == 401

    # Отправить запрос на update profile
    update_response = f03_receive_data.update_user_profile_without_token(
        f01_data.body_register_user_1
    )

    assert update_response.status_code == 401

    # Потом проверка корректного логина
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response is not None, "Неверный логин и/или пароль"
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Передать токен с запросом на update profile

    response = f03_receive_data.update_user_profile(
        f01_data.body_update_user_1_all_fields, token
    )

    assert response.status_code == 200

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200
