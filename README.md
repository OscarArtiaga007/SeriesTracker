# SeriesTracker

Buenas Pedro, este es mi proyecto de Python, lo he llamado SeriesTracker ya que básicamente es un gestor de series que te permite llevar el control de estas.

El usuario puede insertar series con sus respectivos atributos, puede buscar una serie, puede modificar una serie, puede eleminar una serie y puede listar todas las series. Todo está dividido en bloques modulares para que se puedan reutilizar

Los registros se almacenan en una lista principal (`series = []`) compuesta por diccionarios con la siguiente estructura:

```python
{
    "titulo": "Breaking Bad",
    "genero": "Drama",
    "estado": "Completada",
    "nota": 10
}
