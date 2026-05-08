"""main.py - 반도체 시료 관리 시스템 진입점.

Controller 와 View 를 연결하는 MVC 글루 코드만 담당한다.
비즈니스 로직은 SampleController, 입출력은 ConsoleView 에 위임한다.
"""

from controller.sample_controller import SampleController
from view.console_view import ConsoleView


def main() -> None:
    """메뉴 루프를 실행한다."""
    controller = SampleController()
    view = ConsoleView()

    while True:
        view.show_menu()
        choice = view.get_user_choice()

        if choice == "1":
            # 시료 등록
            data = view.input_sample_data()
            try:
                sample = controller.add_sample(**data)
                view.show_message(f"시료 '{sample.name}' 이(가) 등록되었습니다.")
            except ValueError as e:
                view.show_message(f"등록 실패: {e}")

        elif choice == "2":
            # 시료 목록 조회
            samples = controller.get_all_samples()
            view.show_sample_list(samples)

        elif choice == "3":
            # 시료 검색
            keyword = view.input_search_keyword()
            results = controller.search_sample_by_name(keyword)
            view.show_sample_list(results)

        elif choice == "0":
            # 종료
            view.show_message("종료합니다.")
            break

        else:
            view.show_message("잘못된 입력입니다.")


if __name__ == "__main__":
    main()
