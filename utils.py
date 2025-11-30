import csv
import sys
from abc import ABC, abstractmethod

class FileHandler(ABC):
    """
        Класс для работы с файлами
    """
    def __init__(self, filepath):
        self._filepath = filepath
        self._alldata = [] 

    @abstractmethod
    def handler(self):
        pass

    @property
    @abstractmethod
    def alldata(self):
        pass 

        
class CSVHandler(FileHandler):
    """
        Класс для работы с CSV
    """

    def __init__(self, filepath):
        super().__init__(filepath)

    def handler(self):
        for file in self._filepath:
            try:
                #работа с файлами - режим чтения
                with open(file, mode='r', newline='', encoding='utf-8') as f:
                    #получаем из файла список
                    buffer = csv.DictReader(f)

                    #проверяем, что буффер содержит нужные колонки
                    if 'position' not in buffer.fieldnames or 'performance' not in buffer.fieldnames:
                        print(f"Error: CSV file '{file}' not contain field: position, performance.")
                        continue

                    #идем циклом по буфферу и формируем результаты обработки
                    for row in buffer:

                        if not row['position'] or not row['performance']:
                            continue  # пропускаем пустые значения
                        try:
                            performance = float(row['performance'])  

                            self._alldata.append({
                                'position': row['position'],
                                'performance': performance,
                                'name': row.get('name', '')
                            })

                        except ValueError:
                            continue  # пропускаем некорректный performance 
            except FileNotFoundError:
                print(f"Error: File '{file}' not found.")
            except Exception as e:
                print(f"Error reading '{file}': {e}") 
                               
    @property
    def alldata(self):
        return self._alldata





