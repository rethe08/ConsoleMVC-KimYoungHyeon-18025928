"""SampleController - 반도체 시료(Sample) 비즈니스 로직 계층.

Controller 계층은 비즈니스 로직만 담당한다.
View 레이어를 import 하거나 직접 호출하지 않는다.
"""

from model.sample import Sample


class SampleController:
    """인메모리 저장소를 사용하는 Sample 관리 컨트롤러.

    내부 저장소는 dict 형태 ``{ id: Sample }`` 로 유지하며,
    등록 순서를 보존하기 위해 삽입 순서를 유지하는 dict(Python 3.7+)를 사용한다.
    """

    def __init__(self) -> None:
        self._store: dict[str, Sample] = {}

    def add_sample(
        self,
        id: str,
        name: str,
        avg_production_time: float,
        yield_rate: float,
        stock: int,
    ) -> Sample:
        """시료를 저장소에 추가하고 추가된 Sample 인스턴스를 반환한다.

        Args:
            id: 시료 고유 ID.
            name: 시료 이름.
            avg_production_time: 평균 생산시간 (min/ea). 양수여야 한다.
            yield_rate: 수율. 0.0 이상 1.0 이하여야 한다.
            stock: 현재 재고 수량. 0 이상이어야 한다.

        Returns:
            저장소에 추가된 Sample 인스턴스.

        Raises:
            ValueError: 동일한 id 가 이미 존재하는 경우.
            ValueError: Sample 생성자 유효성 검증 실패 시
                (yield_rate 범위 초과, avg_production_time <= 0, stock < 0).
        """
        if id in self._store:
            raise ValueError(f"이미 존재하는 ID 입니다: {id}")

        sample = Sample(
            id=id,
            name=name,
            avg_production_time=avg_production_time,
            yield_rate=yield_rate,
            stock=stock,
        )
        self._store[id] = sample
        return sample

    def get_all_samples(self) -> list[Sample]:
        """저장된 모든 Sample 을 등록 순서대로 반환한다.

        Returns:
            등록 순서가 유지된 Sample 목록.
            저장소가 비어 있으면 빈 리스트를 반환한다.
        """
        return list(self._store.values())

    def search_sample_by_name(self, keyword: str) -> list[Sample]:
        """name 필드에 keyword 가 포함된 Sample 목록을 반환한다.

        대소문자를 구분하지 않는다.

        Args:
            keyword: 검색할 문자열.

        Returns:
            keyword 를 포함하는 Sample 목록.
            일치하는 항목이 없으면 빈 리스트를 반환한다.
        """
        lower_keyword = keyword.lower()
        return [
            sample
            for sample in self._store.values()
            if lower_keyword in sample.name.lower()
        ]
