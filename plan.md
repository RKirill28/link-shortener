## Use cases:

### Registration:

- Request(Body: data from form) -> Server(POST /reg) ->
- -> user_data_validate -> add(add to db(to authors table)) ->
- -> Response(access and refresh tokens(based on JWT))

### Short link:

- Request(Body: link=https://....) -> Server(POST /short) ->
- -> validate_link(ValidationService) -> short_link(ShorterService) ->
- -> add(add to database(to links table by author)) -> Response(Сокращенная ссылка)

---

## Business-logic

### Бизнес-логика для Shor link use-case:

- Проверить URL
- Проверить что автор существует
- Сохранить новую ссылку в бд к соответсвующему автору
- Вернуть автору сокращенную ссылку

### Бизнес-логика для Registration use-case:

- Провалидировать введеные данные из формы(Frontend)
- Проверить что такого автора еще не сущетсвует
- Сохранить нового автора в БД
- Создать пару access-refresh токенов на основе JWT для дальнейшей авторизации действий
