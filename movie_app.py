import random
import uuid

# 데이터베이스 시뮬레이션

users = {
    "donghwa": "1234",
    "test": "1234"
}

movies = {
    "Inception": ["12:00", "15:30", "18:00"],
    "Interstellar": ["11:00", "14:00", "19:00"]
}

seats = {
    "Inception_12:00": ["A1", "A2", "A3"],
    "Inception_15:30": ["A1", "A2", "A3"],
    "Inception_18:00": ["A1", "A2", "A3"],
    "Interstellar_11:00": ["B1", "B2", "B3"],
    "Interstellar_14:00": ["B1", "B2", "B3"],
    "Interstellar_19:00": ["B1", "B2", "B3"]
}

# 기능 구현

def login():
    print("== 로그인 ==")
    user = input("ID: ")
    pw = input("PW: ")
    if user in users and users[user] == pw:
        print("로그인 성공!\n")
        return True
    else:
        print("로그인 실패.\n")
        return False

def select_movie():
    print("== 영화 목록 ==")
    for i, title in enumerate(movies):
        print(f"{i + 1}. {title}")
    choice = int(input("영화를 선택하세요 (번호): ")) - 1
    movie_title = list(movies.keys())[choice]
    return movie_title

def select_time(movie_title):
    print(f"\n== '{movie_title}' 상영 시간 ==")
    for i, t in enumerate(movies[movie_title]):
        print(f"{i + 1}. {t}")
    choice = int(input("시간 선택 (번호): ")) - 1
    return movies[movie_title][choice]

def select_seat(movie_title, time):
    key = f"{movie_title}_{time}"
    available = seats[key]
    print(f"\n== 좌석 정보 ({movie_title} {time}) ==")
    for i, s in enumerate(available):
        print(f"{i + 1}. {s}")
    choice = int(input("좌석 선택 (번호): ")) - 1
    seat = available.pop(choice)
    return seat

def process_payment():
    print("\n== 결제 중 ==")
    print("카드 결제 완료.")
    return True

def generate_qr_ticket(movie_title, time, seat):
    print("\n== 예매 완료 ==")
    ticket_id = str(uuid.uuid4())[:8]
    print(f"티켓 ID: {ticket_id}")
    print(f"영화: {movie_title}, 시간: {time}, 좌석: {seat}")
    print(f"QR 코드: {ticket_id}")
    print("앱 또는 이메일에서 확인해 주세요.\n")

# 메인 흐름

def main():
    if not login():
        return

    movie = select_movie()
    time = select_time(movie)
    seat = select_seat(movie, time)

    if process_payment():
        generate_qr_ticket(movie, time, seat)

if __name__ == "__main__":
    main()
