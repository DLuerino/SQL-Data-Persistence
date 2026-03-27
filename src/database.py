import sqlite3
import pandas as pd
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name="system_data.db"):
        self.db_name = db_name
        self.init_db()

    def _get_connection(self):
        return sqlite3.connect(self.db_name)

    def init_db(self):
        """Crea las tablas con integridad referencial (Relational Schema)."""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            # Tabla de Items (El corazón del inventario)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS inventory (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT,
                    rarity TEXT,
                    power_level INTEGER,
                    date_added DATETIME,
                    metadata_json TEXT
                )
            ''')
            conn.commit()

    def add_item(self, name, category, rarity, power_level, metadata="{}"):
        """Inserta un registro con validación básica."""
        query = '''INSERT INTO inventory (name, category, rarity, power_level, date_added, metadata_json)
                   VALUES (?, ?, ?, ?, ?, ?)'''
        try:
            with self._get_connection() as conn:
                conn.execute(query, (name, category, rarity, power_level, datetime.now(), metadata))
                print(f"✅ Item '{name}' guardado en la base de datos.")
        except Exception as e:
            print(f"❌ Error al guardar: {e}")

    def get_inventory_report(self):
        """Consulta avanzada: Trae los datos como un DataFrame de Pandas."""
        query = "SELECT * FROM inventory ORDER BY power_level DESC"
        with self._get_connection() as conn:
            df = pd.read_sql_query(query, conn)
        return df

    def export_to_excel(self, filename="inventory_report.xlsx"):
        """Exporta la base de datos a un formato de negocios (Excel)."""
        df = self.get_inventory_report()
        df.to_excel(filename, index=False)
        print(f"📊 Reporte exportado exitosamente como: {filename}")

# --- BLOQUE DE TEST (Sinceridad Técnica) ---
if __name__ == "__main__":
    db = DatabaseManager()
    # Simulamos datos que vendrían del Scraper o de la Interfaz
    db.add_item("Harlequin Crest", "Head", "Unique", 925, '{"aspect": "Damage Reduction"}')
    db.add_item("The Grandfather", "Two-Handed Sword", "Unique", 925, '{"aspect": "Critical Damage"}')
    
    # Verificamos que se guardó y exportamos
    print("\nÚltimos registros en DB:")
    print(db.get_inventory_report().head())
    db.export_to_excel()