"""ConsoleView 출력 메서드 단위 테스트.

검증 대상: show_menu, show_sample_list, show_message
입력 메서드(input_sample_data, get_user_choice, input_search_keyword)는
표준입력에 의존하므로 이 파일에서는 테스트하지 않는다.
"""

import io
import sys
import unittest

from model.sample import Sample
from view.console_view import ConsoleView


class TestShowMenu(unittest.TestCase):
    """show_menu() 출력 검증."""

    def setUp(self) -> None:
        self.view = ConsoleView()

    def test_show_menu_contains_options(self) -> None:
        """show_menu() 출력에 [1],[2],[3],[0] 항목이 모두 포함되어야 한다."""
        captured = io.StringIO()
        sys.stdout = captured
        try:
            self.view.show_menu()
        finally:
            sys.stdout = sys.__stdout__

        output = captured.getvalue()
        self.assertIn("[1]", output)
        self.assertIn("[2]", output)
        self.assertIn("[3]", output)
        self.assertIn("[0]", output)


class TestShowSampleList(unittest.TestCase):
    """show_sample_list() 출력 검증."""

    def setUp(self) -> None:
        self.view = ConsoleView()

    def test_show_sample_list_empty(self) -> None:
        """빈 리스트를 전달하면 '등록된 시료가 없습니다.'를 출력해야 한다."""
        captured = io.StringIO()
        sys.stdout = captured
        try:
            self.view.show_sample_list([])
        finally:
            sys.stdout = sys.__stdout__

        output = captured.getvalue()
        self.assertIn("등록된 시료가 없습니다.", output)

    def test_show_sample_list_with_data(self) -> None:
        """Sample 데이터를 전달하면 해당 ID와 이름이 출력에 포함되어야 한다."""
        sample = Sample(
            id="S-001",
            name="TestSample",
            avg_production_time=10.5,
            yield_rate=0.95,
            stock=100,
        )

        captured = io.StringIO()
        sys.stdout = captured
        try:
            self.view.show_sample_list([sample])
        finally:
            sys.stdout = sys.__stdout__

        output = captured.getvalue()
        self.assertIn("S-001", output)
        self.assertIn("TestSample", output)


class TestShowMessage(unittest.TestCase):
    """show_message() 출력 검증."""

    def setUp(self) -> None:
        self.view = ConsoleView()

    def test_show_message(self) -> None:
        """전달한 문자열이 그대로 출력되어야 한다."""
        message = "테스트 메시지입니다."

        captured = io.StringIO()
        sys.stdout = captured
        try:
            self.view.show_message(message)
        finally:
            sys.stdout = sys.__stdout__

        output = captured.getvalue()
        self.assertIn(message, output)


if __name__ == "__main__":
    unittest.main()
