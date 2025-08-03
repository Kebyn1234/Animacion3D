# 📝 Instrucciones Paso a Paso para Crear y Probar el Sistema

## 🚨 PASO 1: Crear el archivo test_prototype.py

1. **Abre un editor de texto** (Notepad, VSCode, o cualquier editor)
2. **Copia TODO el código** que está en `CODIGO_PARA_CREAR_ARCHIVOS.md` bajo la sección "📄 Archivo: `test_prototype.py`"
3. **Pega el código** en el editor
4. **Guarda el archivo** como `test_prototype.py` en tu carpeta actual (`C:\Users\user\Desktop\Nueva carpeta (16)`)

## 🚨 PASO 2: Crear el archivo steve_test.json

1. **Abre un nuevo archivo** en tu editor de texto
2. **Copia el código JSON** que está en `CODIGO_PARA_CREAR_ARCHIVOS.md` bajo la sección "📄 Archivo: `steve_test.json`"
3. **Pega el código** en el editor
4. **Guarda el archivo** como `steve_test.json` en la misma carpeta

## 🚨 PASO 3: Crear el archivo creeper_test.json

1. **Abre un nuevo archivo** en tu editor de texto
2. **Copia el código JSON** que está en `CODIGO_PARA_CREAR_ARCHIVOS.md` bajo la sección "📄 Archivo: `creeper_test.json`"
3. **Pega el código** en el editor
4. **Guarda el archivo** como `creeper_test.json` en la misma carpeta

## 🚨 PASO 4: Verificar que los archivos existen

Ejecuta este comando para verificar:
```bash
dir *.py *.json
```

Deberías ver:
```
test_prototype.py
steve_test.json
creeper_test.json
```

## 🚨 PASO 5: Ejecutar el prototipo

```bash
python test_prototype.py
```

## 🎮 PASO 6: Probar el sistema

1. **Se abrirá una ventana** con la interfaz gráfica
2. **Clic en "🔍 Seleccionar Estructura JSON"**
3. **Selecciona `steve_test.json`** → Verás "✅ Steve (humanoid)"
4. **Escribe "caminar"** en el campo comando
5. **Clic en "🎬 GENERAR"** → IA genera animación específica para Steve
6. **Califica con estrellas** y clic "📚 ENTRENAR IA"
7. **Clic "📤 EXPORTAR A MINE-IMATOR"** → Genera archivo para Mine-imator

## 🔄 PASO 7: Probar con Creeper

1. **Clic en "🔍 Seleccionar Estructura JSON"** otra vez
2. **Selecciona `creeper_test.json`** → Verás "✅ Creeper (unique)"
3. **Escribe "caminar"** 
4. **Clic en "🎬 GENERAR"** → Observa movimiento DIFERENTE (más rígido)
5. **Compara** cómo la IA adapta el movimiento según el personaje

## 📁 ARCHIVOS QUE SE CREARÁN AUTOMÁTICAMENTE

El programa creará una carpeta `exports/` con archivos como:
- `Steve_caminar_mineimator.json`
- `Creeper_caminar_mineimator.json`

Estos archivos contienen las coordenadas exactas para importar en Mine-imator.

## 🎯 LO QUE VERÁS FUNCIONANDO

### **Diferencias IA Visibles:**
- **Steve**: Movimiento fluido, brazos y piernas coordinados
- **Creeper**: Movimiento rígido, mecánico, menos fluido

### **Aprendizaje IA:**
- Califica 5⭐ → Factor de aprendizaje sube
- Califica 1⭐ → Factor de aprendizaje baja
- IA recuerda tus preferencias

### **Exportación Real:**
- Archivos JSON con datos frame por frame
- Listos para importar en Mine-imator
- Coordenadas exactas de rotación por parte

## 🚨 SI HAY ERRORES

### Error: "No module named 'tkinter'"
```bash
# En Windows, tkinter viene incluido, pero si falla:
pip install tk
```

### Error: "No such file or directory"
- Verifica que guardaste los archivos con los nombres exactos
- Verifica que estás en la carpeta correcta

### Error al abrir archivos JSON
- Verifica que copiaste el JSON completo
- Verifica que no hay caracteres extra al inicio/final

## 🎉 RESULTADO ESPERADO

Cuando funcione correctamente verás:
1. ✅ Ventana gráfica se abre
2. ✅ Puedes cargar personajes diferentes
3. ✅ IA genera animaciones adaptadas
4. ✅ Sistema aprende de tu feedback
5. ✅ Exporta archivos para Mine-imator

¡Este es tu prototipo funcional que demuestra cómo el sistema completo transformará tu trabajo!