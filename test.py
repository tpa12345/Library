import colorama

version = getattr(colorama, '__version__','unknown')
print(f"Установлена версия: {version}")
colorama.init()
if version == '0.4.4':
    print(colorama.Fore.GREEN + "ЗЕЛЕНЫЙ ТЕКСТ РАБОТАЕТ!")
else:
    print(colorama.Fore.RED + "Версия не работает!")
