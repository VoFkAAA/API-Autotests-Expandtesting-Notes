import f01_data
import f03_receive_data


def test_positive_200_forgot_password_send_required_field_email():
    sending_response = f03_receive_data.forgot_password(
        f01_data.body_forgot_password_required_field
    )

    assert sending_response.status_code == 200

    body_data = sending_response.json()

    assert body_data["success"] == True
    assert body_data["status"] == 200
    assert (
        body_data["message"]
        == "Password reset link successfully sent to practice@expandtesting.com. Please verify by clicking on the given link"
    )


def test_negative_400_forgot_password_not_full_email():
    sending_response = f03_receive_data.forgot_password(
        f01_data.body_forgot_password_not_full_email
    )

    assert sending_response.status_code == 400

    body_data = sending_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "A valid email address is required"


def test_negative_400_forgot_password_wrong_type_in_email():
    sending_response = f03_receive_data.forgot_password(
        f01_data.body_forgot_password_wrong_type_in_email
    )

    assert sending_response.status_code == 400

    body_data = sending_response.json()

    assert body_data["success"] == False
    assert body_data["status"] == 400
    assert body_data["message"] == "A valid email address is required"
