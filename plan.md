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

- [x] Таблица авторов
- [x] Таблица ссылок
- [x] Валидировать ссылки
- [x] Сделать сервис генерации кодов
- [x] Сделать use case для сокращения ссылок
- [x] Ручка логина
- [x] Авторизация
- [x] Use case для регистрации юзера
- [x] Починить верификацию токена
- [ ] Сделать ручку получения новой пары токенов /refresh

---

- [ ] Редирект на страницу авторизации если истек access и refresh токены
- [ ] Написать View для отображения ссылок на аккаунте
- [ ] Ручка получения ссылок юзера

# Authentication

Сделать создания ссылок с помощью access токена(брать user_id для author_id). Сделать зависимость от токенов, чтобы если нету токеена то генерить его

#, типа get_current_user()

## Refresh tokens

- access ExpiredError/is None -> redirect to /tokens -> get refresh token from db by user_id(where take?) ->
  -> check if token_from_id == token_from_cookie(before check expire refresh token) then create new access

- /token - получает refresh токен юзера из бд и сопоставляет его с тем, что в куках у юзера. Перед этим проверяет не истек ли refresh токен.
  Если и refresh истек, то удаляем его из бд и редиректим на страницу авторизация для получени новых токенов.
  Иначе если все в проядке и токены равны, то генерим новые acces_token(зря удалил метод get_access_token)
  Клиент сам ловит 401 оишбку и сам делает запрос на /token для получения новых токенов. Вот почему:
  1. Серверу неоткуда брать refresh token если он сам инициирует себе запрос.
  2. Если в ответ на одну ручку придет ответ с /token ручки - будет странно.

- Если refresh оказался тоже не валидным, то сервер выбрасывает 403 ошибку, клиент ее ловит и кидает тебя на страницу авторизации.
