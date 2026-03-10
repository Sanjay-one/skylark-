import requests

if __name__ == "__main__":
    q = input("Enter a question: ")
    resp = requests.post("http://localhost:5000/query", json={"query": q})
    print(resp.json())
