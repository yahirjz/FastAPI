from app import app, LibroCreate, create_libro
from fastapi.testclient import TestClient

client = TestClient(app)

print("✅ Módulo importado correctamente.")

try:
    print("🔄 Intentando crear un libro vía función directa...")
    # Prueba manual de la lógica
    libro_data = LibroCreate(
        titulo="Libro de Prueba", 
        autor="Tester", 
        genero="fantasia", 
        año_publicacion=2024
    )
    resultado = create_libro(libro_data)
    print(f"✅ Libro creado en memoria: {resultado}")

    print("🔄 Intentando crear un libro vía Cliente HTTP (Simulando Postman)...")
    response = client.post("/libros/", json={
        "titulo": "Libro HTTP",
        "autor": "Tester HTTP",
        "genero": "terror",
        "año_publicacion": 2025
    })
    
    if response.status_code == 201:
        print(f"✅ API respondió 201 Created: {response.json()}")
    else:
        print(f"❌ Error en API: {response.status_code}")
        print(f"Detalle: {response.json()}")

except Exception as e:
    print(f"❌ Excepción fatal detectada: {e}")
