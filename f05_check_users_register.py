import f01_data
import f03_receive_data


def test_positive_201_register_user_1_all_fields_correct():
    # Регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)

    assert (
        register_response is not None
    ), "Упс! Что-то пошло не так... Невозможно создать пользователя"

    assert register_response.status_code == 201

    body_data = register_response.json()

    assert body_data["success"] == True
    assert body_data["status"] == 201
    assert body_data["message"] == "User account created successfully"

    # проверка "вложенного" списка

    inv_data = body_data["data"]
    assert inv_data["id"] is not None
    assert inv_data["name"] == f01_data.body_register_user_1["name"]
    assert inv_data["email"] == f01_data.body_register_user_1["email"]

    # Проверка логина пользователя
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)

    assert login_response.status_code == 200

    # Получить/забрать токен из ответа
    # TODO: внести token в отдельный файл (для безопасности)
    token = login_response.json()["data"]["token"]

    # Удалить пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    delete_response = f03_receive_data.delete_user_account(token)

    assert delete_response.status_code == 200


def test_negative_400_empty_name():

    response = f03_receive_data.user_register(f01_data.invalid_data_register_empty_name)
    assert response.status_code == 400

    body_data = response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "User name must be between 4 and 30 characters"


def test_negative_400_wrong_type_in_name():

    response = f03_receive_data.user_register(
        f01_data.invalid_data_register_wrong_type_in_name
    )

    assert response.status_code == 400

    body_data = response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "User name must be between 4 and 30 characters"
