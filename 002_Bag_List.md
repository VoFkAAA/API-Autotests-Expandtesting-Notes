## Известные баги/дефекты 

### Документация Swagger не соответствует реальным ответам API (в Postman)

#### Health check - 200 ОК: 

*ОР (Swagger):*  
"message": "Successful Request"  

*ФР (Postman):*  
"message": "Notes API is Running"  
    
*В тестах используются РЕАЛЬНЫЕ ответы (ФР из Postman)*  

============================================================
#### Registration:  

*ОР (Swagger):*  
"message": "Invalid input data"  

*ФР (Postman):*   
"message": "User name must be between 4 and 30 characters"  


============================================================
#### Login - 400 Bad Request:  

*ОР (Swagger):*  
"message": "Bad Request"  

*ФР (Postman):*  
"message": "A valid email address is required"  

*В тестах используются РЕАЛЬНЫЕ ответы (ФР из Postman)*  


============================================================
#### Login - 401 Unauthorized:  

*ОР (Swagger):*  
"message": "Unauthorized Request"  

*ФР (Postman):*  
"message": "Incorrect email address or password"  

*В тестах используются РЕАЛЬНЫЕ ответы (ФР из Postman)*  


============================================================
#### Update 

*ОР (Swagger):*  
"message": "Bad Request"  

*ФР (Postman):*  
"message": "User name must be between 4 and 30 characters"  

*В тестах используются РЕАЛЬНЫЕ ответы (ФР из Postman)*  


============================================================
#### Retrieve user profile information - 401 Unauthorized:  

*ОР (Swagger):*  
"message": "Unauthorized Request"  

*ФР (Postman):*  
"message": "No authentication token specified in x-auth-token header"  

*В тестах используются РЕАЛЬНЫЕ ответы (ФР из Postman)*  


============================================================
#### Forgot password - 400 Bad Request

*ОР (Swagger):*  
"message": "Bad Request"  

*ФР (Postman):*  
"message": "A valid email address is required"  

*В тестах используются РЕАЛЬНЫЕ ответы (ФР из Postman)*  