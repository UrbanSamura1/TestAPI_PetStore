import pytest #Импорт библиотек

from utils.api_client import ApiClient

BASE_URL = "https://petstore.swagger.io"   #Базовый URL магазина питомцев
pet_id = 2589   #Тестовые данные. Переменные содержащие информацию об id, имени и нового имени питомца
pet_name = "Black"
new_pet_name = "White"

@pytest.fixture
def api_client():
    return ApiClient(BASE_URL)

def test_create_pet(api_client):    #Функция для добавления нового питомца в магазин

    data = {    #Тело запроса, содержит информацию о новом питомце в магазине
        "id": pet_id,
        "name": pet_name,
        "photoUrls": ["http://example.com/photo.jpg"],
        "status": "available"
    }
    response = api_client.post("/v2/pet", data = data)  #Ответ на запрос добавления нового питомца

    assert response.status_code == 200  #Проверка кода у полученного ответа
    assert response.json()["name"] == pet_name  #Проверка имени питомца у полученного ответа
    print("Питомец успешно добавлен")

def test_get_pet(api_client):   #Тест получения информации о питомце по его id

    response = api_client.get(f"/v2/pet/{pet_id}")  #Ответ на запрос информации о питомце по его id
    assert response.status_code == 200  #Проверка кода у полученного ответа
    assert response.json()["id"] == pet_id  #Проверка, что полученный id соответствует указанному в тесте
    print("Информация о питомце получена")

def test_update_pet(api_client):    #Функция обновления информации о питомце

    data = {    #Тело запроса содержащее новую информацию о существующем питомце. В данном случае у питомца будет удаленно фото и изменено имя
        "id": pet_id,
        "name": new_pet_name,
        "status": "available"
    }
    response = api_client.put("/v2/pet", data = data)   #Ответ на запрос обновления информации о питомце
    assert response.status_code == 200  #Проверка кода у полученного ответа
    assert response.json()["name"] == new_pet_name  #Проверка, что имя питомца было изменено
    print("Информация о питомце обновлена")

def test_delete_pet(api_client):    #Функция удаления питомца
    response = api_client.delete(f"/v2/pet/{pet_id}")   #Ответ на запрос об удалении питомца
    assert response.status_code == 200  #Проверка кода у полученного ответа
    print("Питомец успешно удалён")

def test_get_pet_negative(api_client):  #Негативный тест о получении информации о питомце по его id.
    response = api_client.get("/v2/pet/D") #Ответ на запрос получения информации о питомце.
    assert response.status_code == 404  #Проверка кода у полученного ответа. В данном случае ожидаемый код ответа 404, т.к. питомца с id D не может существовать.
    print("Питомец с таким ID отсутствует")