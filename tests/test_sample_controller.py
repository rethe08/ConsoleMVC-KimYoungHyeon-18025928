"""단위 테스트 - controller.sample_controller.SampleController (phase-1-3)."""

import pytest

from controller.sample_controller import SampleController
from model.sample import Sample


class TestSampleController:
    """SampleController 단위 테스트 모음."""

    # ------------------------------------------------------------------ #
    # helpers
    # ------------------------------------------------------------------ #

    def _make_controller(self) -> SampleController:
        """테스트마다 독립된 SampleController 인스턴스를 반환한다."""
        return SampleController()

    # ------------------------------------------------------------------ #
    # add_sample
    # ------------------------------------------------------------------ #

    def test_add_sample_success(self):
        """정상 값으로 시료를 추가하면 Sample 인스턴스가 반환된다."""
        ctrl = self._make_controller()
        result = ctrl.add_sample(
            id="S-001",
            name="Alpha",
            avg_production_time=5.0,
            yield_rate=0.85,
            stock=100,
        )
        assert isinstance(result, Sample)
        assert result.id == "S-001"
        assert result.name == "Alpha"
        assert result.avg_production_time == 5.0
        assert result.yield_rate == 0.85
        assert result.stock == 100

    def test_add_sample_duplicate_id_raises(self):
        """동일한 ID 로 두 번 추가하면 ValueError 가 발생한다."""
        ctrl = self._make_controller()
        ctrl.add_sample(
            id="S-001",
            name="Alpha",
            avg_production_time=5.0,
            yield_rate=0.85,
            stock=100,
        )
        with pytest.raises(ValueError):
            ctrl.add_sample(
                id="S-001",
                name="AlphaDuplicate",
                avg_production_time=3.0,
                yield_rate=0.5,
                stock=50,
            )

    def test_add_sample_invalid_yield_over_one_raises(self):
        """yield_rate = 1.1 (상한 초과) 이면 ValueError 가 발생한다."""
        ctrl = self._make_controller()
        with pytest.raises(ValueError):
            ctrl.add_sample(
                id="S-002",
                name="OverYield",
                avg_production_time=3.0,
                yield_rate=1.1,
                stock=10,
            )

    def test_add_sample_invalid_yield_below_zero_raises(self):
        """yield_rate = -0.1 (하한 미만) 이면 ValueError 가 발생한다."""
        ctrl = self._make_controller()
        with pytest.raises(ValueError):
            ctrl.add_sample(
                id="S-003",
                name="NegativeYield",
                avg_production_time=3.0,
                yield_rate=-0.1,
                stock=10,
            )

    # ------------------------------------------------------------------ #
    # get_all_samples
    # ------------------------------------------------------------------ #

    def test_get_all_samples_empty(self):
        """초기 상태에서 get_all_samples() 는 빈 리스트를 반환한다."""
        ctrl = self._make_controller()
        result = ctrl.get_all_samples()
        assert result == []

    def test_get_all_samples_multiple(self):
        """복수 시료를 추가한 후 반환된 목록의 길이가 추가 수와 일치한다."""
        ctrl = self._make_controller()
        ctrl.add_sample("S-001", "Alpha", 5.0, 0.85, 100)
        ctrl.add_sample("S-002", "Beta", 3.0, 0.90, 200)
        ctrl.add_sample("S-003", "Gamma", 4.0, 0.75, 150)
        result = ctrl.get_all_samples()
        assert len(result) == 3

    def test_get_all_samples_order(self):
        """get_all_samples() 는 등록 순서대로 Sample 을 반환한다."""
        ctrl = self._make_controller()
        ctrl.add_sample("S-001", "Alpha", 5.0, 0.85, 100)
        ctrl.add_sample("S-002", "Beta", 3.0, 0.90, 200)
        ctrl.add_sample("S-003", "Gamma", 4.0, 0.75, 150)
        result = ctrl.get_all_samples()
        assert [s.id for s in result] == ["S-001", "S-002", "S-003"]

    # ------------------------------------------------------------------ #
    # search_sample_by_name
    # ------------------------------------------------------------------ #

    def test_search_by_name_found(self):
        """name 에 keyword 가 포함된 시료가 검색 결과로 반환된다."""
        ctrl = self._make_controller()
        ctrl.add_sample("S-001", "AlphaWafer", 5.0, 0.85, 100)
        ctrl.add_sample("S-002", "BetaChip", 3.0, 0.90, 200)
        result = ctrl.search_sample_by_name("Wafer")
        assert len(result) == 1
        assert result[0].id == "S-001"

    def test_search_by_name_not_found(self):
        """일치하는 keyword 가 없으면 빈 리스트를 반환한다."""
        ctrl = self._make_controller()
        ctrl.add_sample("S-001", "AlphaWafer", 5.0, 0.85, 100)
        result = ctrl.search_sample_by_name("Nonexistent")
        assert result == []

    def test_search_by_name_case_insensitive(self):
        """검색은 대소문자를 구분하지 않는다."""
        ctrl = self._make_controller()
        ctrl.add_sample("S-001", "AlphaWafer", 5.0, 0.85, 100)
        ctrl.add_sample("S-002", "alphaChip", 3.0, 0.90, 200)
        # 소문자 키워드로 대소문자 혼합 이름 검색
        result_lower = ctrl.search_sample_by_name("alpha")
        assert len(result_lower) == 2
        # 대문자 키워드로 소문자 이름 검색
        result_upper = ctrl.search_sample_by_name("ALPHA")
        assert len(result_upper) == 2
