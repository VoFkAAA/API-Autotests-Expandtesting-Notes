import f01_data
import f03_receive_data


def test_positive_200_forgot_password_send_required_field_email():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)
    assert register_response.status_code == 201

    # Запрос на восстановление пароля (по email)
    email = f01_data.body_register_user_1["email"]
    sending_response = f03_receive_data.forgot_password({"email": email})

    assert sending_response.status_code == 200

    body_data = sending_response.json()
    assert body_data["success"] == True
    assert body_data["status"] == 200

    # Проверяем, что email в сообщении
    assert email in body_data["message"]

    # Логин и последующее удаление пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)
    assert login_response.status_code == 200
    token = login_response.json()["data"]["token"]
    delete_response = f03_receive_data.delete_user_account(token)
    assert delete_response.status_code == 200


def test_negative_400_forgot_password_not_full_email():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)
    assert register_response.status_code == 201

    sending_response = f03_receive_data.forgot_password(
        f01_data.body_forgot_password_not_full_email
    )

    assert sending_response.status_code == 400

    body_data = sending_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "A valid email address is required"

    # Логин и последующее удаление пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)
    assert login_response.status_code == 200
    token = login_response.json()["data"]["token"]
    delete_response = f03_receive_data.delete_user_account(token)
    assert delete_response.status_code == 200


def test_negative_400_forgot_password_wrong_type_in_email():
    # Сначала регистрация пользователя
    register_response = f03_receive_data.user_register(f01_data.body_register_user_1)
    assert register_response.status_code == 201

    sending_response = f03_receive_data.forgot_password(
        f01_data.body_forgot_password_wrong_type_in_email
    )

    assert sending_response.status_code == 400

    body_data = sending_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "A valid email address is required"

    # Логин и последующее удаление пользователя: не будет ошибки 409 Conflict; не увеличивается БД
    login_response = f03_receive_data.user_login(f01_data.body_register_user_1)
    assert login_response.status_code == 200
    token = login_response.json()["data"]["token"]
    delete_response = f03_receive_data.delete_user_account(token)
    assert delete_response.status_code == 200
