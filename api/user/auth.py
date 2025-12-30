import httpx

class Auth:
    LOGIN_URL = "http://localhost:3000/api/v1/auth/login"
    def __init__(self):
        self.client = httpx.AsyncClient()

    async def login(self, email: str, password: str) -> dict:
        response = await self.client.post(
            self.LOGIN_URL,
            json={
                "email": email,
                "password": password
            }
        )

        if response.status_code == 200:
            return {"success": True, "data": response.json()}
        else:
            return {"success": False, "error": response.json().get("message", "Login failed")}
