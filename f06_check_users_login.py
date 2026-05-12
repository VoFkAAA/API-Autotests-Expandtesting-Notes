import f01_data
import f03_receive_data


def test_positive_200_login_user_1_all_fields_correct():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Потом проверка логина
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response is not None, "Неверный логин и/или пароль"

    assert login_response.status_code == 200

    body_data = login_response.json()

    assert body_data["success"] == True
    assert body_data["status"] == 200
    assert body_data["message"] == "Login successful"

    inv_data = body_data["data"]

    assert inv_data["id"] is not None
    assert inv_data["email"] == f01_data.body_register_user_1["email"]
    assert inv_data["name"] == f01_data.body_register_user_1["name"]
    assert inv_data["token"] is not None
    assert isinstance(inv_data["token"], str)
    ## Проверить, что формат данных токена - строка (string)
    ## Можно проверить и остальные поля на соответствие типов данных

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200


def test_negative_400_wrong_type_in_email():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    # Потом проверка (подтверждение) регистрации
    assert register_response.status_code == 201

    # Потом проверка некорректного логина
    fail_login_response = f03_receive_data.user_login(
        f01_data.invalid_data_login_wrong_type_in_email
    )

    assert fail_login_response.status_code == 400

    body_data = fail_login_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "A valid email address is required"

    # Проверка корректного логина (нужно для дальнейшего удаления пользователя)
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response is not None, "Неверный логин и/или пароль"
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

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

    body_data = fail_login_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 401
    assert body_data["message"] == "Incorrect email address or password"

    # Проверка корректного логина (нужно для дальнейшего удаления пользователя)
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response is not None, "Неверный логин и/или пароль"
    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200
