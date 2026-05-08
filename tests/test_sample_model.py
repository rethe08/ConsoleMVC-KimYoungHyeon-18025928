"""단위 테스트 - model.sample.Sample 클래스 (phase-1-2)."""

import pytest

from model.sample import Sample


class TestSampleModel:
    """Sample 데이터 클래스 단위 테스트 모음."""

    def test_create_sample_success(self):
        """정상 값으로 Sample 인스턴스를 생성할 수 있다."""
        sample = Sample(
            id="S-001",
            name="TestSample",
            avg_production_time=5.0,
            yield_rate=0.85,
            stock=100,
        )
        assert sample is not None

    def test_yield_rate_upper_bound(self):
        """yield_rate = 1.0 은 허용된다 (ValueError 미발생)."""
        sample = Sample(
            id="S-002",
            name="UpperBound",
            avg_production_time=1.0,
            yield_rate=1.0,
            stock=0,
        )
        assert sample.yield_rate == 1.0

    def test_yield_rate_zero_allowed(self):
        """yield_rate = 0.0 은 허용된다 (ValueError 미발생)."""
        sample = Sample(
            id="S-003",
            name="ZeroYield",
            avg_production_time=1.0,
            yield_rate=0.0,
            stock=0,
        )
        assert sample.yield_rate == 0.0

    def test_yield_rate_over_one_raises(self):
        """yield_rate = 1.1 이면 ValueError 가 발생한다."""
        with pytest.raises(ValueError):
            Sample(
                id="S-004",
                name="OverYield",
                avg_production_time=1.0,
                yield_rate=1.1,
                stock=0,
            )

    def test_avg_time_zero_raises(self):
        """avg_production_time = 0 이면 ValueError 가 발생한다."""
        with pytest.raises(ValueError):
            Sample(
                id="S-005",
                name="ZeroTime",
                avg_production_time=0,
                yield_rate=0.5,
                stock=0,
            )

    def test_stock_negative_raises(self):
        """stock = -1 이면 ValueError 가 발생한다."""
        with pytest.raises(ValueError):
            Sample(
                id="S-006",
                name="NegativeStock",
                avg_production_time=1.0,
                yield_rate=0.5,
                stock=-1,
            )

    def test_sample_fields_stored_correctly(self):
        """생성 후 모든 필드 값이 입력값과 일치한다."""
        sample = Sample(
            id="S-007",
            name="FieldCheck",
            avg_production_time=3.5,
            yield_rate=0.72,
            stock=50,
        )
        assert sample.id == "S-007"
        assert sample.name == "FieldCheck"
        assert sample.avg_production_time == 3.5
        assert sample.yield_rate == 0.72
        assert sample.stock == 50
