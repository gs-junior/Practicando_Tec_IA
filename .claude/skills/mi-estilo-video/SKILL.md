---
name: mi-estilo-video
description: Estilo de edición personal para los vídeos del usuario (subtítulos, ritmo, transiciones y textos). Úsala siempre que haya que editar un vídeo de "Editor IA/brutos" o cuando el usuario diga "edita con mi skill" o "apúntalo en mi skill".
---

# Mi estilo de vídeo

> ⚠️ PLANTILLA — aún sin rellenar. Se completa en el paso 3 analizando los vídeos de
> `Editor IA/referencias/` según lo que el usuario diga que le gusta de cada uno.

## Espacio de trabajo
- `Editor IA/brutos/` → grabaciones originales (no se modifican nunca)
- `Editor IA/referencias/` → vídeos de referencia de estilo
- `Editor IA/exportados/` → vídeos finales y previews
- `Editor IA/temporales/` → archivos intermedios; **vaciar al terminar cada edición**

## Formato
- Resolución / formato: _(pendiente)_
- FPS: _(pendiente)_

## Subtítulos (de la referencia: _pendiente_)
- Tipografía, tamaño, color, contorno/sombra: _(pendiente)_
- Posición y palabras por línea: _(pendiente)_
- Animación / palabra resaltada: _(pendiente)_

## Ritmo (de la referencia: _pendiente_)
- Duración media de plano: _(pendiente)_
- Margen tras cortar silencios: _(pendiente)_
- Zooms / cortes de cámara: _(pendiente)_

## Transiciones (de la referencia: _pendiente_)
- _(pendiente)_

## Textos y rótulos (de la referencia: _pendiente_)
- _(pendiente)_

## Flujo de edición
1. Transcribir el bruto: `python3 "Editor IA/herramientas/scripts/transcribir.py" <bruto>` (Whisper, palabras con tiempos).
2. Comparar con el guion: detectar tomas repetidas y quedarse con la **última toma completa** de cada frase.
3. Quitar silencios (auto-editor o cortes por tiempos de palabra), respetando el margen del apartado Ritmo.
4. **Antes de renderizar**: enseñar al usuario unos fotogramas clave (`hyperframes snapshot` / ffmpeg) y esperar su OK.
5. Preview de 15 s en `exportados/` → si da el OK, render completo.
6. Vaciar `temporales/`.

## Herramientas
- ffmpeg, faster-whisper (modelo `small`, español), auto-editor
- HyperFrames (`hyperframes`, HTML → vídeo) — prueba en `Editor IA/herramientas/prueba-hyperframes`
- Remotion 4 (React → vídeo) — prueba en `Editor IA/herramientas/prueba-remotion`
  (usa el Chrome local, ver `remotion.config.ts`)

## Aprendizajes (correcciones del usuario)
Cada vez que el usuario diga "apúntalo en mi skill", añadir aquí una línea con fecha y la regla.
- _(todavía ninguna)_
