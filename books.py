from fastapi import Body,FastAPI

app=FastAPI(title="My app")

output= [{"category":"Hello Aakarsh"},
         {"category":"I am in Delhi"},
         {"category":"Science","name":"Viva Science"},
         {"category":"Maths","name":"Fun with Maths"},
         {"category":"Science","name":"Physics"}
        ]

@app.get("/")  #printing list
async def first_api():
    return output

@app.get("/books/{dynamic_para}")  #dynamic path param
async def all_books(dynamic_para):
    return {'dynamic_para': dynamic_para}

@app.get("/books/myfunc/{key}") #my dynamic path param code
async def my_first(key: str):
    for i in output:
        if key in i:
            return i[key]
        
@app.get("/books/combination/{category_name}")   #path param and query param combo #http://127.0.0.1:8000/combination/Science?name=viva%20science here science is path para while name is query para
async def query_pathparam(category_name:str,name:str):
    for i in output:
        if i.get("category").casefold()==category_name.casefold() and i.get("name").casefold()== name.casefold():
            return i
#anything that comes after app.get, for fastapi it is query param

@app.post("/books/addpost")     #post method, creating new data
async def post_method(new_data=Body({"category":"mental maths","name":"1234abcd"})):
    output.append(new_data)

@app.put("/books/updatedata")
async def put_method(update_dataBody=Body()):      #put method, updating new data, data is in docs swagger ui
    for i in output:
        if i.get("category").casefold()==update_dataBody.get("category").casefold():
            output[output.index(i)]=update_dataBody

@app.delete("/books/delete/{category_deleted}")     #delete method through dynamic para of category_deleted
async def delete_method(category_deleted:str):
    for i in output:
        if i.get("category").casefold() == category_deleted.casefold():
            output.remove(i)
            break

@app.get("/books/assignment/udemy")  #project 1 assignment
async def assignment(category:str):
    list=[]
    for i in output:
        if i.get('category').casefold()==category.casefold():
            list.append(i)
    return list