# Laravel service starter

A small PHP project for practising on [StartWarm](https://startwarm.dev). It holds a library catalogue with two made-up books, plus tests. You build your task on top of it.

## Run it

You need PHP 8.4 and Composer.

```sh
composer install --no-interaction
php artisan serve --host=127.0.0.1 --port=3001
```

## Test it

```sh
vendor/bin/phpunit
```

## Hand in your task

StartWarm shows your ticket and the exact commands to begin. In short:

1. Fork this repository.
2. Create the `work/…` branch StartWarm gives you, and commit your work there.
3. Open a pull request into your own `tasks/…` branch, not `main`.
4. Paste the pull request link into StartWarm to get feedback.

Your fork, commits and pull request are public. GitHub can give you a [private email address](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address) for commits.

Released under the MIT licence.
