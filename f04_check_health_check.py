import f03_receive_data


def test_positive_health_check():
    response = f03_receive_data.check_health_notes()

    assert response is not None, "Упс, что-то пошло не так..."

    assert (
        response.status_code == 200
    ), f"Ожидался статус-код 200, но получен {response}"

    body_data = response.json()

    assert body_data["success"] == True
    assert body_data["status"] == 200
    assert body_data["message"] == "Notes API is Running"
