#!/usr/bin/python3

from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


def list_len(list1: List[Any]) -> int:
    count = 0
    for _ in list1:
        count += 1
    return count


def strlen(string: str) -> int:
    i = 0
    for _ in string:
        i += 1
    return i


def ft_split(string: str) -> str:
    i = 0
    if "," not in string:
        return ("String is not valid")
    while i < strlen(string) and string[i] != ',':
        i += 1
    return string[:i]


def get_values(data: str) -> str:
    if ":" not in data:
        return ""
    i = 0
    while i < strlen(data) and data[i] != ':':
        i += 1
    return data[i + 1:]


class DataStream(ABC):

    def __init__(self, stream_id: str) -> None:
        self.stream_id: str = stream_id
        self.datatype = "Generic"

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if not criteria:
            return data_batch
        filted_data = [data for data in data_batch if criteria in str(data)]
        return filted_data

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {"Stream ID": self.stream_id, "Type": self.datatype}


class SensorStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        DataStream.__init__(self, stream_id)
        self.type: str = "Environmental Data"
        self.datatype: str = "Sensor Data"
        self.data_processed: int = 0
        self.total_temps: float = 0.0
        self.temps_count: int = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        if not isinstance(data_batch, list):
            raise ValueError("Data batch must be a list")
        temps = [temp for temp in data_batch if "temp" in str(temp)]
        for temp in temps:
            try:
                self.total_temps += float(get_values(temp))
                self.temps_count += 1
            except Exception:
                continue
        for _ in data_batch:
            self.data_processed += 1
        if not self.temps_count:
            return f"Sensor analysis: {self.data_processed} readings "

        return f"Sensor analysis: {self.data_processed} readings " \
               f"processed, avg temp: "\
               f"{self.total_temps / self.temps_count:.2f}°C"


class TransactionStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        DataStream.__init__(self, stream_id)
        self.type: str = "Financial Data"
        self.datatype: str = "Transaction Data"
        self.data_processed: int = 0
        self.buy: int = 0
        self.sel: int = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        if not isinstance(data_batch, list):
            raise ValueError("Data batch must be a list")
        sell = 0
        buy = 0
        net_flowth = 0
        for data in data_batch:
            self.data_processed += 1
            try:
                if "sell" in str(data):
                    sell += int(get_values(data))
                if "buy" in str(data):
                    buy += int(get_values(data))
            except Exception:
                continue
        net_flowth = buy - sell
        return f"Transaction analysis: {self.data_processed}" \
               f" operations processed, net flow: {net_flowth:+} units"


class EventStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        DataStream.__init__(self, stream_id)
        self.type: str = "System Events"
        self.datatype: str = "Event Data"
        self.data_processed: int = 0
        self.errors: int = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        if not isinstance(data_batch, list):
            raise ValueError("Data batch must be a list")
        for data in data_batch:
            try:
                data = str(data)
                if "error" in data or "Error" in data:
                    self.errors += 1
                self.data_processed += 1
            except Exception:
                continue

        return (f"Event analysis: {self.data_processed} events"
                f" processed, {self.errors} error detected")


print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===")
print()

"------------------------------------------------------"
print("Initializing Sensor Stream...")
sensor_stream = SensorStream("SENSOR_001")
sensor_stream_data: List[str] = [
    "temp:23.0", "temp:22",
    "humidity:60", "humidity:65",
    "pressure:1012", "pressure:1015"
]
sensor_stats: Dict[str, Any] = sensor_stream.get_stats()
print(f"Stream ID: {sensor_stats['Stream ID']}, "
      f"Type: {sensor_stats['Type']}")
print(f"Processing sensor batch: {sensor_stream_data}")
print(sensor_stream.process_batch(sensor_stream_data))
"------------------------------------------------------"

"------------------------------------------------------"
print()
print("Initializing Transaction Stream...")
trans_stream = TransactionStream("TRANS_001")
trans_stats: Dict[str, Any] = trans_stream.get_stats()
print(f"Stream ID: {trans_stats['Stream ID']}, "
      f"Type: {trans_stats['Type']}")
financial_data: List[str] = ["buy:100", "sell:150", "buy:175", "sell:100"]
print(f"Processing transaction batch: {financial_data}")
print(trans_stream.process_batch(financial_data))
"------------------------------------------------------"

"------------------------------------------------------"
print()
print("Initializing Event Stream...")
event_stream = EventStream("EVENT_001")
event_stats: Dict[str, Any] = event_stream.get_stats()
print(f"Stream ID: {event_stats['Stream ID']}, "
      f"Type: {event_stats['Type']}")
log_data: List[str] = ["login", "error", "logout"]
print(f"Processing transaction batch: {log_data}")
print(event_stream.process_batch(log_data))
"------------------------------------------------------"

"------------------------------------------------------"
print()
print("=== Polymorphic Stream Processing ===")


class StreamProcessor:
    def __init__(self) -> None:
        self.streams: List[DataStream] = []

    def add_stream(self, stream: DataStream) -> None:
        self.streams += [stream]

    def process_all(self, master_batch: Dict[str, List[Any]]) -> None:
        for stream in self.streams:
            try:
                batch_data = master_batch[stream.stream_id]
                result: str = stream.process_batch(batch_data)
                print(f"- {stream.datatype}: {ft_split(result)}")
            except Exception as e:
                print(f"Error in {stream.stream_id}: {e}")


sensor_stream2 = SensorStream("Stream02")
trans_stream2 = TransactionStream("Trans02")
event_stream2 = EventStream("Event02")


nexus_data: Dict[str, List[str]] = {
    "Stream02": ["temp:24.5", "temp:22.0"],
    "Trans02": ["sell:100", "buy:500", "sell:200", "sell:150"],
    "Event02": ["error: critical failure", "login",
                "error: concerning situation"]
}

processor = StreamProcessor()
processor.add_stream(sensor_stream2)
processor.add_stream(trans_stream2)
processor.add_stream(event_stream2)

print("Processing mixed stream types through unified interface...\n")
print("Batch 1 Results:")
processor.process_all(nexus_data)

print()

print("Stream filtering active: High-priority data only")
sensor_filtered: List[Any] = \
    sensor_stream2.filter_data(nexus_data["Stream02"], "temp")
transaction_filtered: List[Any] = \
    trans_stream2.filter_data(nexus_data["Trans02"], "buy")

print(
    f"Filtered results: {list_len(sensor_filtered)} critical sensor alerts, "
    f"{list_len(transaction_filtered)} large transaction"
)

print()
print("All streams processed successfully. Nexus throughput optimal.")
