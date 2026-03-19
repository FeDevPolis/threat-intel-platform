from datetime import datetime

class PacketDocument:
    """
    Representa un paquete de red capturado.
    Así se va a ver cada documento en MongoDB:

    {
        "timestamp": "2026-03-18T20:00:00",
        "src_ip": "192.168.1.5",
        "dst_ip": "8.8.8.8",
        "src_port": 54321,
        "dst_port": 443,
        "protocol": "TCP",
        "size": 128,
        "flags": "S"
    }
    """

    def __init__(self, src_ip, dst_ip, protocol, size,
                 src_port=None, dst_port=None, flags=None):
        self.timestamp = datetime.utcnow()
        self.src_ip    = src_ip
        self.dst_ip    = dst_ip
        self.src_port  = src_port
        self.dst_port  = dst_port
        self.protocol  = protocol
        self.size      = size
        self.flags     = flags

    def to_dict(self):
        """Convierte el objeto a diccionario para guardarlo en MongoDB."""
        return {
            "timestamp": self.timestamp,
            "src_ip":    self.src_ip,
            "dst_ip":    self.dst_ip,
            "src_port":  self.src_port,
            "dst_port":  self.dst_port,
            "protocol":  self.protocol,
            "size":      self.size,
            "flags":     self.flags,
        }