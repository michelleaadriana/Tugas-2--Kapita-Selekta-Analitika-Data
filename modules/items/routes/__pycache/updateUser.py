```python
from fastapi import FastAPI
from modules.items.routes.createUser import router as createUserRouter
from modules.items.routes.readUser import router as readUserRouter
from modules.items.routes.updateUser import router as updateUserRouter
from modules.items.routes.deleteUser import router as deleteUserRouter

app = FastAPI()

# include routers
app.include_router(createUserRouter, prefix="/users", tags=["Users"])
app.include_router(readUserRouter, prefix="/users", tags=["Users"])
app.include_router(updateUserRouter, prefix="/users", tags=["Users"])
app.include_router(deleteUserRouter, prefix="/users", tags=["Users"])


@app.get("/")
def root():
    return {"message": "Welcome to FastAPI Project"}
```
