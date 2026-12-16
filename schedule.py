def get_activity(hour, minute):
    if hour < 7:
        return "время сна"
    elif hour < 7 and minute < 30:
        return "гигиенические процедуры"
    elif hour == 7 and minute < 30:
        return "гигиенические процедуры"
    elif hour == 7 and minute >= 30:
        return "завтрак"
    elif hour == 8:
        return "уборка в комнате"
    elif 9 <= hour < 11:
        return "просмотр сериалов"
    elif 11 <= hour < 12:
        return "поход за продуктами"
    elif hour == 12 and minute < 30:
        return "обед"
    elif hour == 12 and minute >= 30:
        return "проверка почты"
    elif 13 <= hour < 15:
        return "выполнение учебных заданий"
    elif 15 <= hour < 17:
        return "прогулка с друзьями"
    elif hour == 17:
        return "ужин"
    elif 18 <= hour <= 23:
        return "досуг"
    else:
        return "неизвестно"