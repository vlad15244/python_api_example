import pytest
from unittest.mock import patch, mock_open
from abc import ABC, abstractmethod

from ..reports import (
    PerformanceReport,
    ReportFactory,
    Report
)

from ..utils import(
    FileHandler,
    CSVHandler
)

class TestReportAbstractClass:
    """Тесты для абстрактного класса Report"""

    def test_cannot_instantiate_abstract_class(self):
        with pytest.raises(TypeError):
            Report(data=[])
        print("Test done: abstract class Report cannot be implemented without implementing generate()")

class TestPerformanceReport:
    """Тесты для отчёта PerformanceReport."""

    def test_init_with_data(self):
        """ Тест корректной передачи параметров без вычесления среднего"""
        data = [{'position': 'DevOps', 'performance': 4.2}]
        report = PerformanceReport(data)
        assert report.data == data
        print("Test done: The data has been saved correctly.")        

    def test_generate_empty_data(self):
        """ Тест корректной работы с пустыми данными. Если передали пустое. получили пустое """
        report = PerformanceReport([])
        result = report.generate()
        assert result == []
        print("Test done: The output of empty data is empty")         

    def test_generate_single_item(self):
        """ Тест вычесления среднего для одной строки """
        data = [{'position': 'DevOps', 'performance': 4.2}]
        report = PerformanceReport(data)
        result = report.generate()
        assert len(result) == 1
        assert result[0]['Position'] == 'DevOps'
        assert result[0]['Average Performance'] == 4.2
        print("Test done: Successful processing of one string")  

    def test_generate_twice_item(self):
        """ Тест вычесления среднего для одной строки """
        data = [
                {'position': 'DevOps', 'performance': 4.2},
                {'position': 'DevOps', 'performance': 4.4},                
                  ]
        report = PerformanceReport(data)
        result = report.generate()
        assert len(result) == 1
        assert result[0]['Position'] == 'DevOps'
        awg = (4.2 + 4.4) / 2
        assert result[0]['Average Performance'] == pytest.approx(awg, rel=1e-2)
        print("Test done: Successful processing of twice string") 

    def test_generate_sorts_by_average_desc(self):
        """ Тест сортировки по убыванию """
        data = [
            {'position': 'DevOps', 'performance': 4.5},
            {'position': 'Java', 'performance': 4.4},
            {'position': 'Python', 'performance': 4.3},
        ]
        report = PerformanceReport(data)
        result = report.generate()

        averages = [item['Average Performance'] for item in result]
        assert averages == [4.5, 4.4, 4.3]
        print("Test done: sorted is correct") 

class TestReportFactory:
    """ Тесты фабрики отчетов performance"""

    def test_factory_initializes_with_reports_dict(self):
        """ Тест проверки отчета  """
        factory = ReportFactory()
        assert 'performance' in factory.reports
        assert factory.reports['performance'] is PerformanceReport
        print("Test passed: Factory report contains the required report")


class TestFileAbstractClass:
    """Тесты абстрактного класса File"""        
    def test_cannot_instantiate_abstract_class(self):
        with pytest.raises(TypeError):
            FileHandler(data=[])
        print("Test done: abstract class FileHandler cannot be implemented without implementing generate()")


class TestCSVHandler:
    """Тесты  класса CSVHandler"""

    def test_init(self):
        """Проверка инициализации"""
        handler = CSVHandler(["file1.csv"])
        assert handler._filepath == ["file1.csv"]
        assert handler._alldata == []  
        print("Test done: The data has been saved correctly.") 

    """ заполним на время теста данными"""
    @patch("builtins.open", new_callable=mock_open, read_data="position,performance\nDev,4.3\nQA,4.4")
    def test_handler_valid_csv(self, mock_file):
        """Обработка CSV-файла"""
        handler = CSVHandler(["data.csv"])
        handler.handler()

        expected = [
            {"position": "Dev", "performance": 4.3, "name": ""},
            {"position": "QA", "performance": 4.4, "name": ""},
        ]
        assert handler.alldata == expected
        print("Test done: The CSV file was handle correctly.")

    """ перехватим ошибки. передав некорректные данные"""
    @patch("builtins.open", new_callable=mock_open, read_data="pos,perf\nDev,90")
    def test_handler_error_(self, mock_file, capsys):
        """Файл без обязательных колонок - выводим сообщение об ошибке"""
        handler = CSVHandler(["bad.csv"])
        handler.handler()

        captured = capsys.readouterr()
        assert "Error: CSV file 'bad.csv' not contain field: position, performance." in captured.out
        assert handler.alldata == []
        print("Test done: The check for missing fields was successful.")  

    """ проверим, что файла нет"""
    @patch("builtins.open", side_effect=FileNotFoundError("No such file"))
    def test_handler_file_not_found(self, mock_file, capsys):
        """Обработка ошибки FileNotFoundError"""
        handler = CSVHandler(["missing.csv"])
        handler.handler()

        captured = capsys.readouterr()
        assert "Error: File 'missing.csv' not found." in captured.out
        assert handler.alldata == []      
        print("Test done: The CSV file location check was successful.")  
    