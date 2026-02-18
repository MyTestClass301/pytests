def test_user_creation():

    # Arrange
    user_data = {"name": "Ivan"}

    # Act
    result = create_user(user_data)

    # Assert
    assert result["name"] == "Ivan"
