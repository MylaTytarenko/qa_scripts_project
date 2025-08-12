import requests

def test_api():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(url)

    assert response.status_code == 200, "❌ Статус-код не 200"
    print("✅ API ответ корректный")

    data = response.json()
    assert "userId" in data, "❌ Поле userId отсутствует"
    assert "title" in data, "❌ Поле title отсутствует"

    print("📦 Данные:", data)

if __name__ == "__main__":
    test_api()
