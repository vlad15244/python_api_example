from abc import ABC, abstractmethod

class Report(ABC):
    """
        базовый класс для отчётов. - делаем абстрактным. все другие очеты являются наследником этого класса
    """
    def __init__(self, data):
        self.data = data

    @abstractmethod
    def generate(self):
        pass  

class PerformanceReport(Report):
    """
        Отчёт по средней эффективности по позициям.
    """
    def generate(self):
        if not self.data:
            return []
        
        # Группировка по позиции
        pos_data = {}
        for item in self.data:
            pos = item['position']
            if pos not in pos_data:
                pos_data[pos] = []
            pos_data[pos].append(item['performance'])
        
        # Расчёт среднего
        result = []
        for pos, perf_list in pos_data.items():
            avg = round(sum(perf_list) / len(perf_list), 2)
            result.append({'Position': pos, 'Average Performance': avg})
        
        # Сортировка по убыванию
        return sorted(result, key=lambda x: x['Average Performance'], reverse=True)



class ReportFactory:

    """
        словарь нужных отчетов, сюда можно добавить что нужно
    """
    reports = {
        'performance': PerformanceReport
    }

    def __init__(self):
        pass

    def get_report(self, report_type: str, data, **kwargs) -> Report:
        """
            Говорим какие отчеты будем формировать
        """

        if report_type not in self.reports:
            raise ValueError(f"Report time is not defined: {report_type}")
        
        return self.reports[report_type](data, **kwargs)    