"""ConsoleView - 콘솔 입출력 전담 View 계층.

비즈니스 로직을 포함하지 않는다.
Controller를 import하지 않는다.
model.sample.Sample 타입 참조만 허용한다.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from model.sample import Sample


class ConsoleView:
    """콘솔 입출력 전담 View 클래스.

    모든 print/input 호출은 이 클래스를 통해서만 수행한다.
    비즈니스 로직(계산, 탐색, 저장 등)을 포함하지 않는다.
    """

    # ------------------------------------------------------------------
    # 출력 메서드
    # ------------------------------------------------------------------

    def show_menu(self) -> None:
        """메인 메뉴를 출력한다."""
        print("=" * 40)
        print("  반도체 시료 관리 시스템")
        print("=" * 40)
        print("[1] 시료 등록")
        print("[2] 시료 목록 조회")
        print("[3] 시료 검색")
        print("[0] 종료")
        print("=" * 40)

    def show_sample_list(self, samples: list) -> None:
        """시료 목록을 테이블 형태로 출력한다.

        Args:
            samples: Sample 객체 목록.
                     빈 목록이면 "등록된 시료가 없습니다."를 출력한다.
        """
        if not samples:
            print("등록된 시료가 없습니다.")
            return

        header = f"{'ID':<10} {'이름':<15} {'평균생산시간(min/ea)':>20} {'수율':>8} {'재고':>6}"
        separator = "-" * len(header)
        print(separator)
        print(header)
        print(separator)
        for sample in samples:
            print(
                f"{sample.id:<10} {sample.name:<15} "
                f"{sample.avg_production_time:>20.2f} "
                f"{sample.yield_rate:>8.4f} "
                f"{sample.stock:>6}"
            )
        print(separator)

    def show_message(self, msg: str) -> None:
        """단순 메시지 1줄을 출력한다.

        Args:
            msg: 출력할 문자열.
        """
        print(msg)

    # ------------------------------------------------------------------
    # 입력 메서드
    # ------------------------------------------------------------------

    def input_sample_data(self) -> dict:
        """시료 등록에 필요한 입력값을 수집하여 dict로 반환한다.

        Returns:
            dict: {
                "id": str,
                "name": str,
                "avg_production_time": float,
                "yield_rate": float,
                "stock": int,
            }
        """
        print("--- 시료 등록 ---")
        sample_id = input("시료 ID: ").strip()
        name = input("시료 이름: ").strip()
        avg_production_time = float(input("평균 생산시간 (min/ea): ").strip())
        yield_rate = float(input("수율 (0.0 ~ 1.0): ").strip())
        stock = int(input("재고 수량: ").strip())

        return {
            "id": sample_id,
            "name": name,
            "avg_production_time": avg_production_time,
            "yield_rate": yield_rate,
            "stock": stock,
        }

    def get_user_choice(self) -> str:
        """메뉴 선택값을 입력받아 반환한다.

        Returns:
            str: 사용자가 입력한 선택 문자열.
        """
        return input("선택 > ").strip()

    def input_search_keyword(self) -> str:
        """검색 키워드를 입력받아 반환한다.

        Returns:
            str: 사용자가 입력한 검색 키워드.
        """
        return input("검색 키워드: ").strip()
