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

### Short link use-case:

- Проверить URL
- Проверить что автор существует
- Сократить ссылку
- Сохранить новую ссылку в бд к соответсвующему автору
- Вернуть автору сокращенную ссылку

### Registration use-case:

- Провалидировать введеные данные из формы(Frontend)
- Проверить что такого автора еще не сущетсвует
- Сохранить нового автора в БД
- Создать пару access-refresh токенов на основе JWT для дальнейшей авторизации действий

---

# todo

## Domain (Сервисы, сущности)

- [ ] Сделать сервис валидации ссылок
- [ ] Сделать сервис сокращения ссылок
- [ ] Сервис для регистрации юзера
- [ ] Сервис для валидации юзера

## use_cases (Сценарий использования пользователем)

- [ ] Написать Use Case для сокращения ссылки
- [ ] Написать Use Case для регистрации автора
