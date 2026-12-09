## GUÍA TÉCNICA DE EXCEPCIONES GLOBALES EN FORMATO DE WHATSAPP

Este manual técnico de base de conocimiento previene que el GEM cometa los errores de marcado internacional más comunes que invalidan los enlaces de la API de WhatsApp.

## 1. Regla General de Oro

La API de WhatsApp exige que todos los números telefónicos sigan el formato internacional estándar E.164. **No deben contener**:

* Símbolos más (`+`)
* Guiones (`-`)
* Espacios en blanco
* Paréntesis o corchetes
* Ceros iniciales que sirvan como códigos de acceso local o de larga distancia.

## 2. Excepciones Críticas por Países

### **A. Argentina (Prefijo internacional +54)**

* **Regla Local:** Los números móviles tienen el prefijo local "15" antes del número de abonado (ej. 11 15-5555-1234).
* **Excepción WhatsApp:** Se debe agregar obligatoriamente un **"9"** entre el indicativo del país (`54`) y el código de área (ej. `11`). Además, **se debe remover** por completo el prefijo local "15".
* **Fórmula de conversión:** 54 + 9 + Código de Área (sin 0) + Número (sin 15).
* *Correcto:* 5491155551234
* *Incorrecto:* 54111555551234

### **B. México (Prefijo internacional +52)**

* **Regla Local / WhatsApp:** WhatsApp requiere que todos los números de México incluyan un **"1"** después del prefijo del país (`52`).
* **Fórmula de conversión:** 52 + 1 + Número de 10 dígitos.
* *Correcto:* 5215512345678
* *Incorrecto:* 525512345678

### **C. Brasil (Prefijo internacional +55)**

* **Regla Local:** Los números móviles de Brasil requieren un dígito adicional, un **"9"**, después del código de área (DDD) de 2 dígitos.
* **Fórmula de conversión:** 55 + DDD (ej. 11) + 9 + Número de 8 dígitos.
* *Correcto:* 5511987654321

### **D. Países de la Unión Europea (Francia +33, Reino Unido +44, Alemania +49)**

* **Regla Local:** Los números de teléfono móvil y fijo locales suelen iniciar con un "0" de marcado nacional (ej. 06 1234 5678 en Francia o 07123 456789 en el Reino Unido).
* **Excepción WhatsApp:** Este "0" inicial se debe **eliminar por completo** al pasar al formato internacional.
* **Fórmula de conversión:** [Prefijo País] + [Número de teléfono SIN el cero inicial].
* *Francia Correcto:* 33612345678 (No 330612345678).
* *Reino Unido Correcto:* 447123456789 (No 4407123456789).
