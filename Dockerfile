FROM python:3.11-slim

#рабочая директория внутри контейнера
WORKDIR /app

#Копируем зависимости и устанавливаем их (кэшируем слой)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#Копируем код
COPY ./app ./app

#Открываем порт 
EXPOSE 8000

#Запускаем сервер
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]