"""Sample 데이터 클래스 - 반도체 시료(Sample) 도메인 모델.

Model 계층은 데이터 구조 정의와 유효성 검증만 담당한다.
Controller 또는 View 모듈을 import 하지 않는다.
"""


class Sample:
    """반도체 시료를 표현하는 데이터 클래스.

    Attributes:
        id (str): 시료 고유 ID (예: S-001).
        name (str): 시료 이름.
        avg_production_time (float): 평균 생산시간 (min/ea). 양수여야 한다.
        yield_rate (float): 수율 (0.0 이상 1.0 이하).
        stock (int): 현재 재고 수량 (0 이상).

    Raises:
        ValueError: 아래 조건 중 하나라도 위반할 때 생성자에서 발생한다.
            - yield_rate < 0.0 또는 yield_rate > 1.0
            - avg_production_time <= 0
            - stock < 0
    """

    def __init__(
        self,
        id: str,
        name: str,
        avg_production_time: float,
        yield_rate: float,
        stock: int,
    ) -> None:
        if not (0.0 <= yield_rate <= 1.0):
            raise ValueError(
                f"yield_rate 는 0.0 이상 1.0 이하여야 합니다. 입력값: {yield_rate}"
            )
        if avg_production_time <= 0:
            raise ValueError(
                f"avg_production_time 은 0 보다 커야 합니다. 입력값: {avg_production_time}"
            )
        if stock < 0:
            raise ValueError(
                f"stock 은 0 이상이어야 합니다. 입력값: {stock}"
            )

        self.id: str = id
        self.name: str = name
        self.avg_production_time: float = avg_production_time
        self.yield_rate: float = yield_rate
        self.stock: int = stock

    def __repr__(self) -> str:
        return (
            f"Sample(id={self.id!r}, name={self.name!r}, "
            f"avg_production_time={self.avg_production_time}, "
            f"yield_rate={self.yield_rate}, stock={self.stock})"
        )
