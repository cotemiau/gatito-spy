import os
import time
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.chiletrabajos.cl/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome Safari/537.36"
}


def limpiar_texto(texto: str) -> str:
    if not texto:
        return ""
    return " ".join(texto.split()).strip()


def obtener_soup(url: str) -> BeautifulSoup:
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def extraer_links_ofertas(max_ofertas: int = 12) -> list[str]:
    soup = obtener_soup(BASE_URL)
    links = []
    vistos = set()

    for a in soup.find_all("a", href=True):
        href = a.get("href", "").strip()
        href_abs = urljoin(BASE_URL, href)

        if "/trabajo/" not in href_abs:
            continue

        if href_abs in vistos:
            continue

        vistos.add(href_abs)
        links.append(href_abs)

        if len(links) >= max_ofertas:
            break

    return links


def obtener_titulo(soup: BeautifulSoup) -> str:
    for tag in ["h1", "h2"]:
        nodo = soup.find(tag)
        if nodo:
            texto = limpiar_texto(nodo.get_text())
            if texto:
                return texto
    return ""


def buscar_valor_por_label(texto: str, posibles_labels: list[str]) -> str:
    lineas = [limpiar_texto(x) for x in texto.split("\n") if limpiar_texto(x)]

    for i, linea in enumerate(lineas):
        linea_lower = linea.lower()
        for label in posibles_labels:
            if label.lower() in linea_lower:
                if i + 1 < len(lineas):
                    siguiente = lineas[i + 1]
                    if siguiente.lower() not in [l.lower() for l in posibles_labels]:
                        return siguiente
    return ""


def parsear_oferta(url: str) -> dict:
    soup = obtener_soup(url)
    texto = soup.get_text("\n", strip=True)

    titulo = obtener_titulo(soup)
    empresa = buscar_valor_por_label(texto, ["Buscado", "Empresa", "Compañía"])
    ciudad = buscar_valor_por_label(texto, ["Ubicación", "Ciudad", "Lugar"])
    fecha = buscar_valor_por_label(texto, ["Fecha", "Publicado", "Publicación"])
    categoria = buscar_valor_por_label(texto, ["Categoría", "Área"])
    salario = buscar_valor_por_label(texto, ["Salario", "Sueldo", "Renta"])
    tipo = buscar_valor_por_label(texto, ["Tipo", "Jornada", "Contrato"])

    return {
        "Título": titulo,
        "Empresa": empresa,
        "Ciudad": ciudad,
        "Fecha": fecha,
        "Categoría": categoria,
        "Salario": salario,
        "Tipo": tipo,
        "Link": url,
    }


def scrape_jobs(max_ofertas: int = 12) -> pd.DataFrame:
    links = extraer_links_ofertas(max_ofertas=max_ofertas)

    data = []
    for i, link in enumerate(links, start=1):
        try:
            fila = parsear_oferta(link)
            if fila["Título"]:
                data.append(fila)
            print(f"[{i}/{len(links)}] OK")
            time.sleep(0.8)
        except Exception as e:
            print(f"[{i}/{len(links)}] ERROR: {e}")

    df = pd.DataFrame(data)

    columnas = ["Título", "Empresa", "Ciudad", "Fecha", "Categoría", "Salario", "Tipo", "Link"]
    for col in columnas:
        if col not in df.columns:
            df[col] = ""

    df = df[columnas].fillna("").drop_duplicates(subset=["Link"]).reset_index(drop=True)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/jobs.csv", index=False, encoding="utf-8-sig")

    return df


if __name__ == "__main__":
    df = scrape_jobs(max_ofertas=12)
    print(df.head())
    print(f"\nSe guardaron {len(df)} ofertas en data/jobs.csv")