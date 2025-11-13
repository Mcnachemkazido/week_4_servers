from fastapi import FastAPI,HTTPException
import uvicorn
from pydantic import BaseModel


app = FastAPI()


class Body(BaseModel):
    text:str
    offset:int
    mode:str

@app.get("/test")
def test():
    return  { "msg": "hi from test"}


@app.get("/test/{name}")
def saved_user(name:str):
    with open("names.txt","a") as file:
        file.write(f"{name}\n")
        return { "msg": "saved user"}


@app.post("/caesar")
def caesar_cipher_endpoint(body: Body):
    letters = ["a","b","c","d","e","f","g","h","i","j","k","l",
               "m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
    text = body.text.lower()
    list_text = list(text)
    for letter in range(len(list_text)):
        if list_text[letter] != " ":
            list_text[letter] = letters[(letters.index(list_text[letter])  + (body.offset if body.mode == "encrypt" else - body.offset)) % 26]
    return  {body.mode :"".join(list_text)}


@app.get("/fence/encrypt")
def fence_cipher_endpoints(text:str):
    list_str = list(text)
    for letter in list_str:
        if letter == " ":
            list_str.remove(letter)

    list_double = []
    list_no_double = []
    for i in range(len(list_str)):
        if i % 2 == 0:
            list_double.append(list_str[i])
        else:
            list_no_double.append(list_str[i])
    return {"encrypted_text": "".join(list_double + list_no_double)}




if __name__ == "__main__":
    uvicorn.run(app,host="localhost",port=8000)