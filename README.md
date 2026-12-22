# Clash of Clans Web Platform

## Descripción del proyecto

Desarrollo e implementación de una plataforma web estática utilizando **GitHub Pages**, integrada con la API de Clash of Clans para la obtención, procesamiento y visualización de datos en tiempo real del clan.

El proyecto utiliza un flujo automatizado de extracción y actualización de información mediante **Python y GitHub Actions**, permitiendo consultar estadísticas, integrantes y resultados competitivos sin necesidad de mantener un servidor backend permanente.

## Arquitectura y tecnologías

- **Frontend:** HTML5, CSS3 y JavaScript.
- **Procesamiento de datos:** Python.
- **Integración de API:** Clash of Clans API mediante RoyaleAPI Proxy.
- **Automatización:** GitHub Actions.
- **Despliegue:** GitHub Pages.
- **Formato de intercambio de datos:** JSON.

## Funcionalidades

- Consulta automatizada de información del clan.
- Obtención y visualización de integrantes.
- Sistema de clasificación y puntuación de desempeño individual.
- Consulta de guerras actuales.
- Procesamiento y visualización del historial de guerras.
- Estadísticas competitivas del clan.
- Sección de noticias y novedades.

## Flujo de funcionamiento

1. Python realiza solicitudes a la API de Clash of Clans.
2. Los datos obtenidos se procesan y almacenan en archivos JSON.
3. GitHub Actions automatiza la ejecución del proceso de actualización.
4. GitHub Pages publica los archivos del sitio web.
5. JavaScript consume los datos JSON y genera dinámicamente la interfaz.

## Acceso a la plataforma

**Sitio web:** [GOLDEN BOYS](https://nakamura-v.github.io/clash-of-clans-pages/)

**Clan:** GOLDEN BOYS

**Etiqueta:** `#2CJ9C0JPQ`

## Estado del desarrollo

Proyecto en evolución, con futuras implementaciones orientadas a ampliar las capacidades de análisis estadístico, seguimiento histórico de jugadores y visualización de métricas competitivas.

---

*Desarrollado como proyecto independiente de integración de servicios API, automatización de procesos y desarrollo web.*
