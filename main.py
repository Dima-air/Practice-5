import random

class Music:
    """Класс, описывающий музыку"""
    def __init__(self, title, genre, weekly_listens=None):
        self.title = title
        self.genre = genre
        self.weekly_listens = weekly_listens if weekly_listens is not None else random.randint(0, 1000)

    def __str__(self):
        return f"'{self.title}' (Жанр: {self.genre}, Прослушиваний: {self.weekly_listens})"

class User:
    """Класс, описывающий пользователя"""
    def __init__(self, last_name, first_name, patronymic, fav_titles, fav_genres):
        self.last_name = last_name
        self.first_name = first_name
        self.patronymic = patronymic
        self.fav_titles = fav_titles
        self.fav_genres = fav_genres
        self.weekly_listens = [random.randint(0, 1000) for _ in range(len(fav_titles))]

    def get_most_listened_index(self):
        """
        :return: self.weekly_listens.index(max_val)
        """
        if not self.weekly_listens:
            return -1
        max_val = max(self.weekly_listens)
        return self.weekly_listens.index(max_val)


class Selection:
    """Класс для формирования подборки рекомендаций."""

    def __init__(self, user_full_name):
        self.user_full_name = user_full_name
        self.recommended_tracks = []

    def check_genre(self, user_obj, music_obj):
        """Проверяет совпадение жанра музыки с предпочтениями пользователя."""
        return music_obj.genre in user_obj.fav_genres

    def generate_recommendations(self, user, music_pool):
        """Логика подбора композиций."""
        top_idx = user.get_most_listened_index()
        if top_idx == -1:
            self.recommended_tracks = sorted(music_pool, key=lambda x: x.weekly_listens, reverse=True)[:3]
            return
        favorite_genre = user.fav_genres[top_idx]
        threshold_listens = user.weekly_listens[top_idx]

        recommendations = []
        for track in music_pool:
            if track.genre == favorite_genre:
                recommendations.append(track)
            elif track.weekly_listens > (threshold_listens * 1.5):
                recommendations.append(track)
        if not recommendations:
            recommendations = sorted(music_pool, key=lambda x: x.weekly_listens, reverse=True)[:3]

        self.recommended_tracks = recommendations

    def display_info(self):
        """Вывод информации о подборке."""
        print(f"ПОДБОРКА ДЛЯ: {self.user_full_name} ---")
        if not self.recommended_tracks:
            print("Рекомендации отсутствуют.")
        else:
            for i, track in enumerate(self.recommended_tracks, 1):
                print(f"{i}. {track}")

if __name__ == "__main__":
    genres_list = ["Рок", "Поп", "Джаз", "Техно", "Электронная", "Классическая", "Метал", "Хард-рок", "Лайт-рок", "Альтернативная"]
    music_library = [
        Music(f"Track_{i}", random.choice(genres_list)) for i in range(1, 11)
    ]
    print("Введите данные пользователя")
    l_name = input("Фамилия: ")
    f_name = input("Имя: ")
    p_name = input("Отчество: ")
    user_fav_tracks = ["Fav_Song_1", "Fav_Song_2", "Fav_Song_3"]
    user_fav_genres = ["Rock", "Jazz", "Pop"]

    user = User(l_name, f_name, p_name, user_fav_tracks, user_fav_genres)

    full_name_str = f"{user.last_name} {user.first_name} {user.patronymic}"
    selection = Selection(full_name_str)

    selection.generate_recommendations(user, music_library)

    selection.display_info()
    print("Статус: Поля объекта ПОДБОРКА обновлены успешно.")