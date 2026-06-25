import httpx

BASE_URL = "http://localhost:8001"

def test_flujo_reserva_y_total_recaudado():
    # zona General: 3 asientos x 50.000 = 150.000
    payload = {"cliente_email": "sistema@correo.com", "zona": "General", "cantidad": 3}

    post_response = httpx.post(f"{BASE_URL}/reservas/sistema-evento-xyz", json=payload)
    assert post_response.status_code == 201

    get_response = httpx.get(f"{BASE_URL}/reservas/sistema-evento-xyz/resumen")
    assert get_response.status_code == 200

    data = get_response.json()
    assert data["total_recaudado"] == 150000
