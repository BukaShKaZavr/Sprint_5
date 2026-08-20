# Sprint_5 final project
___________
## test_registration.py
### test_registration_success
Позитивная проверка регистрации нового юзера

### test_registration_invalid_users_red_border
Негативная проверка регистрации юзера   
Email не по маске и существующий юзер  
Проверка красной рамки вокруг полей формы

### test_registration_invalid_users_error_under_email
Негативная проверка регистрации юзера   
Email не по маске и существующий юзер  
Проверка надписи "ошибка" под полем Email

## test_login.py
### test_login_success
Позитивная проверка логина существующего юзера

## test_logout.py
### test_logout_success
Позитивная проверка логина заранее созданного пользователя, а затем выхода из профиля

## test_ad_creating.py
### test_ad_creating_failed
Негативная проверка создания объявления неавторизированным юзером

### test_ad_creating_success
Позитивная проверка создания объявления авторизированным юзером