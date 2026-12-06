label eva_ch3:
    $ save_name = _("Глава 3. Ева")

    scene black with dissolve
    "ЗАГЛУШКА: 3 глава открылась!"

    # Временная заглушка выбора концовок для теста (позже заменишь на условия/сценарий)
    menu:
        "Тест: Хорошая концовка (заглушка)":
            jump eva_ending_good
        "Тест: Плохая концовка (заглушка)":
            jump eva_ending_bad
        "Тест: Просто завершить рут":
            return

label eva_ending_good:
    $ save_name = _("Финал. Хорошая — Ева")
    scene black with dissolve
    "ЗАГЛУШКА: Хорошая концовка Евы. Выход в главное меню."
    return

label eva_ending_bad:
    $ save_name = _("Финал. Плохая — Ева")
    scene black with dissolve
    "ЗАГЛУШКА: Плохая концовка Евы. Выход в главное меню."
    return