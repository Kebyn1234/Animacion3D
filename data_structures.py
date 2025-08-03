#!/usr/bin/env python3
"""
Estructuras de datos para el sistema de animación
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple, Any, Optional
import json

@dataclass
class SkeletonPoint:
    """Representa un punto del esqueleto"""
    name: str
    x: float
    y: float
    z: float
    point_type: str  # "pivot" o "bend"
    parent: Optional[str] = None
    children: List[str] = None
    
    def __post_init__(self):
        if self.children is None:
            self.children = []

@dataclass
class SkeletonConnection:
    """Representa una conexión entre dos puntos"""
    parent: str
    child: str
    connection_type: str = "bone"  # "bone", "manual", "auto"

class SkeletonStructure:
    """Maneja la estructura completa del esqueleto"""
    
    def __init__(self):
        self.points: Dict[str, SkeletonPoint] = {}
        self.connections: List[SkeletonConnection] = []
        self.manual_connections: List[SkeletonConnection] = []
        
    def add_point(self, point: SkeletonPoint):
        """Agrega un punto al esqueleto"""
        self.points[point.name] = point
        
    def add_connection(self, parent: str, child: str, connection_type: str = "auto"):
        """Agrega una conexión entre dos puntos"""
        connection = SkeletonConnection(parent, child, connection_type)
        if connection_type == "manual":
            self.manual_connections.append(connection)
        else:
            self.connections.append(connection)
            
    def get_all_connections(self) -> List[SkeletonConnection]:
        """Obtiene todas las conexiones (automáticas y manuales)"""
        return self.connections + self.manual_connections
        
    def remove_connection(self, parent: str, child: str):
        """Elimina una conexión específica"""
        self.connections = [c for c in self.connections if not (c.parent == parent and c.child == child)]
        self.manual_connections = [c for c in self.manual_connections if not (c.parent == parent and c.child == child)]
        
    def clear_manual_connections(self):
        """Limpia todas las conexiones manuales"""
        self.manual_connections.clear()
        
    def to_dict(self) -> Dict[str, Any]:
        """Convierte la estructura a diccionario para guardar"""
        return {
            "points": {name: {
                "x": point.x, "y": point.y, "z": point.z,
                "type": point.point_type, "parent": point.parent,
                "children": point.children
            } for name, point in self.points.items()},
            "connections": [(c.parent, c.child, c.connection_type) for c in self.get_all_connections()]
        }
        
    def from_dict(self, data: Dict[str, Any]):
        """Carga la estructura desde un diccionario"""
        self.points.clear()
        self.connections.clear()
        self.manual_connections.clear()
        
        # Cargar puntos
        for name, point_data in data.get("points", {}).items():
            point = SkeletonPoint(
                name=name,
                x=point_data["x"],
                y=point_data["y"], 
                z=point_data["z"],
                point_type=point_data["type"],
                parent=point_data.get("parent"),
                children=point_data.get("children", [])
            )
            self.add_point(point)
            
        # Cargar conexiones
        for parent, child, conn_type in data.get("connections", []):
            self.add_connection(parent, child, conn_type)
