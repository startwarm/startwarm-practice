# ASP.NET Core API starter

A small C# project for practising on [StartWarm](https://startwarm.dev). It holds a library catalogue with two made-up books, plus tests. You build your task on top of it.

## Run it

You need the .NET 10 SDK.

```sh
dotnet restore tests/Catalogue.Tests.csproj --locked-mode
dotnet run --project src/Catalogue.csproj
```

## Test it

```sh
dotnet test tests/Catalogue.Tests.csproj
```

## Hand in your task

StartWarm shows your ticket and the exact commands to begin. In short:

1. Fork this repository.
2. Create the `work/…` branch StartWarm gives you, and commit your work there.
3. Open a pull request into your own `tasks/…` branch, not `main`.
4. Paste the pull request link into StartWarm to get feedback.

Your fork, commits and pull request are public. GitHub can give you a [private email address](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address) for commits.

Released under the MIT licence.
