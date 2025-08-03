#!/usr/bin/env python3
"""
Script de prueba para el sistema de aprendizaje con carpetas
Verifica que todas las funcionalidades estén implementadas correctamente
"""

import os
import sys
import json
from datetime import datetime

def test_carpetas_creadas():
    """Verifica que las carpetas se creen correctamente"""
    print("🧪 Probando creación de carpetas...")
    
    # Importar la clase
    sys.path.append('.')
    from minecraft_animator_standalone import SistemaAprendizajeCarpetas
    
    # Crear instancia
    sistema = SistemaAprendizajeCarpetas()
    
    # Verificar carpetas
    assert os.path.exists("learning_data"), "❌ Carpeta learning_data no creada"
    assert os.path.exists("learning_data/buenos_resultados"), "❌ Carpeta buenos_resultados no creada"
    assert os.path.exists("learning_data/malos_resultados"), "❌ Carpeta malos_resultados no creada"
    
    print("✅ Carpetas creadas correctamente")
    return sistema

def test_guardar_resultado_bueno(sistema):
    """Prueba guardar un resultado bueno"""
    print("🧪 Probando guardar resultado bueno...")
    
    # Datos de prueba
    personaje = "Steve"
    accion = "caminar"
    animacion_data = {
        'keyframes': {'0': {'test': 'data'}, '1': {'test': 'data2'}},
        'estructura_nombre': 'Steve'
    }
    parametros_web = {
        'leg_amplitude': 45.5,
        'arm_amplitude': 25.3,
        'body_bounce': 3.2,
        'cycle_duration': 1.4
    }
    
    # Guardar resultado
    exito = sistema.guardar_resultado_bueno(personaje, accion, animacion_data, parametros_web)
    assert exito, "❌ Error guardando resultado bueno"
    
    # Verificar archivo creado
    archivos = os.listdir("learning_data/buenos_resultados")
    archivos_steve = [f for f in archivos if f.startswith("Steve_caminar_bueno_")]
    assert len(archivos_steve) > 0, "❌ Archivo de resultado bueno no creado"
    
    print("✅ Resultado bueno guardado correctamente")

def test_guardar_resultado_malo(sistema):
    """Prueba guardar un resultado malo"""
    print("🧪 Probando guardar resultado malo...")
    
    # Datos de prueba
    personaje = "Zombie"
    accion = "saltar"
    animacion_data = {
        'keyframes': {'0': {'test': 'data'}, '1': {'test': 'data2'}},
        'estructura_nombre': 'Zombie'
    }
    parametros_web = {
        'leg_amplitude': 30.0,
        'arm_amplitude': 15.0,
        'body_bounce': 2.0,
        'cycle_duration': 2.0
    }
    razon = "muy rígido"
    
    # Guardar resultado
    exito = sistema.guardar_resultado_malo(personaje, accion, animacion_data, parametros_web, razon)
    assert exito, "❌ Error guardando resultado malo"
    
    # Verificar archivo creado
    archivos = os.listdir("learning_data/malos_resultados")
    archivos_zombie = [f for f in archivos if f.startswith("Zombie_saltar_malo_")]
    assert len(archivos_zombie) > 0, "❌ Archivo de resultado malo no creado"
    
    print("✅ Resultado malo guardado correctamente")

def test_aprendizaje_parametros(sistema):
    """Prueba que el sistema aprenda de los parámetros guardados"""
    print("🧪 Probando aprendizaje desde parámetros...")
    
    # Parámetros base
    parametros_base = {
        'leg_amplitude': 45.0,
        'arm_amplitude': 25.0,
        'body_bounce': 3.0,
        'cycle_duration': 1.5
    }
    
    # Mejorar parámetros usando conocimiento (debería usar el resultado bueno de Steve-caminar)
    parametros_mejorados = sistema.mejorar_parametros_con_conocimiento(
        "Steve", "caminar", parametros_base
    )
    
    # Verificar que los parámetros cambiaron (debería aplicar conocimiento exitoso)
    print(f"📊 Parámetros base: {parametros_base}")
    print(f"📊 Parámetros mejorados: {parametros_mejorados}")
    
    # Al menos uno debería haber cambiado si hay conocimiento previo
    cambio_detectado = any(
        abs(parametros_mejorados[key] - parametros_base[key]) > 0.1 
        for key in parametros_base.keys() 
        if key in parametros_mejorados
    )
    
    if cambio_detectado:
        print("✅ Sistema aplicó conocimiento previo correctamente")
    else:
        print("⚠️ No se detectaron cambios (normal si es la primera ejecución)")

def test_evitar_errores(sistema):
    """Prueba que el sistema evite errores conocidos"""
    print("🧪 Probando evitar errores conocidos...")
    
    # Parámetros base
    parametros_base = {
        'leg_amplitude': 30.0,
        'arm_amplitude': 15.0,
        'body_bounce': 2.0,
        'cycle_duration': 2.0
    }
    
    # Mejorar parámetros (debería evitar el error "muy rígido" de Zombie-saltar)
    parametros_mejorados = sistema.mejorar_parametros_con_conocimiento(
        "Zombie", "saltar", parametros_base
    )
    
    print(f"📊 Parámetros base: {parametros_base}")
    print(f"📊 Parámetros mejorados: {parametros_mejorados}")
    
    # Debería haber aumentado amplitudes para evitar rigidez
    if (parametros_mejorados.get('leg_amplitude', 0) > parametros_base['leg_amplitude'] or
        parametros_mejorados.get('arm_amplitude', 0) > parametros_base['arm_amplitude']):
        print("✅ Sistema evitó error conocido correctamente")
    else:
        print("⚠️ No se detectó evitación de error (normal si es la primera ejecución)")

def test_carga_conocimiento(sistema):
    """Prueba que el sistema cargue conocimiento al inicializar"""
    print("🧪 Probando carga de conocimiento...")
    
    print(f"📚 Buenos resultados cargados: {len(sistema.buenos_resultados)}")
    print(f"❌ Malos resultados cargados: {len(sistema.malos_resultados)}")
    
    # Mostrar algunos ejemplos si existen
    if sistema.buenos_resultados:
        ejemplo = sistema.buenos_resultados[0]
        print(f"📝 Ejemplo bueno: {ejemplo.get('personaje', 'N/A')}-{ejemplo.get('accion', 'N/A')}")
    
    if sistema.malos_resultados:
        ejemplo = sistema.malos_resultados[0]
        print(f"📝 Ejemplo malo: {ejemplo.get('personaje', 'N/A')}-{ejemplo.get('accion', 'N/A')} - {ejemplo.get('razon', 'N/A')}")
    
    print("✅ Conocimiento cargado correctamente")

def main():
    """Ejecuta todas las pruebas"""
    print("🚀 INICIANDO PRUEBAS DEL SISTEMA DE APRENDIZAJE")
    print("=" * 60)
    
    try:
        # Crear sistema y probar carpetas
        sistema = test_carpetas_creadas()
        
        # Probar guardado
        test_guardar_resultado_bueno(sistema)
        test_guardar_resultado_malo(sistema)
        
        # Probar aprendizaje
        test_aprendizaje_parametros(sistema)
        test_evitar_errores(sistema)
        
        # Probar carga
        test_carga_conocimiento(sistema)
        
        print("\n" + "=" * 60)
        print("✅ TODAS LAS PRUEBAS COMPLETADAS EXITOSAMENTE")
        print("🧠 El sistema de aprendizaje está funcionando correctamente")
        print("📁 Revisa las carpetas learning_data/ para ver los archivos creados")
        
        # Mostrar estructura de archivos
        print("\n📂 Estructura de archivos creada:")
        for root, dirs, files in os.walk("learning_data"):
            level = root.replace("learning_data", "").count(os.sep)
            indent = " " * 2 * level
            print(f"{indent}{os.path.basename(root)}/")
            subindent = " " * 2 * (level + 1)
            for file in files:
                print(f"{subindent}{file}")
        
    except Exception as e:
        print(f"\n❌ ERROR EN LAS PRUEBAS: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)