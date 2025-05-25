sequenceDiagram
    participant User
    participant MovieSite
    participant PaymentGateway
    participant CinemaServer

    User->>MovieSite: 영화 예매 사이트 접속 요청
    MovieSite->>User: 로그인 화면 제공
    User->>MovieSite: 로그인 요청 (ID/PW 입력)
    alt 로그인 성공
        MovieSite-->>User: 로그인 성공 메시지
        User->>MovieSite: 영화 목록 조회
        MovieSite-->>User: 영화 목록 반환

        User->>MovieSite: 영화 선택
        MovieSite-->>User: 해당 영화 상영 시간 목록 반환

        User->>MovieSite: 상영 시간 선택
        MovieSite-->>User: 시간 선택 확인

        User->>MovieSite: 좌석 정보 요청
        MovieSite->>CinemaServer: 좌석 정보 요청
        CinemaServer-->>MovieSite: 좌석 정보 반환
        MovieSite-->>User: 좌석 정보 표시

        User->>MovieSite: 좌석 선택 및 예매 요청
        MovieSite->>PaymentGateway: 결제 요청
        PaymentGateway-->>MovieSite: 결제 성공

        MovieSite->>CinemaServer: 예매 확정
        CinemaServer-->>MovieSite: 예매 완료
        MovieSite->>MovieSite: QR 티켓 생성
        MovieSite-->>User: 예매 확인 및 QR 코드 전달


    else 로그인 실패
        MovieSite-->>User: 로그인 실패 메시지
    end
