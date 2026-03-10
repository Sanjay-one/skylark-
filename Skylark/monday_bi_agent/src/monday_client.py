import os
import requests

MONDAY_API_URL = "https://api.monday.com/v2"

class MondayClient:
    def __init__(self, api_token=None):
        self.api_token = api_token or os.getenv("MONDAY_API_TOKEN")
        if not self.api_token:
            raise ValueError("MONDAY_API_TOKEN not set in environment")
        self.headers = {
            "Authorization": self.api_token,
            "Content-Type": "application/json",
        }

    def query(self, query: str, variables: dict = None) -> dict:
        payload = {"query": query}
        if variables:
            payload["variables"] = variables
        resp = requests.post(MONDAY_API_URL, json=payload, headers=self.headers)
        resp.raise_for_status()
        data = resp.json()
        if "errors" in data:
            raise RuntimeError(f"Monday API error: {data['errors']}")
        return data["data"]

    def get_board_items(self, board_id: int) -> list:
        gql = """
        query ($boardId: Int!) {
            boards(ids: [$boardId]) {
                items {
                    id
                    name
                    column_values {
                        id
                        text
                    }
                }
            }
        }
        """
        data = self.query(gql, {"boardId": board_id})
        boards = data.get("boards", [])
        if not boards:
            return []
        return boards[0].get("items", [])
