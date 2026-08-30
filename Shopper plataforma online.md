# **SHOPPER**

## **Etapa 1 — Comparación inteligente de moda \+ Virtual Try-On**

### **1\. Resumen del proyecto**

**Shopper** es una plataforma web diseñada para simplificar el proceso de compra de moda online.

Actualmente, cuando una persona encuentra una prenda que desea comprar, suele visitar diferentes tiendas online para comparar precios, características y disponibilidad. Este proceso implica abrir múltiples ventanas o pestañas del navegador, repetir búsquedas y dedicar tiempo a identificar cuál es realmente la mejor alternativa.

Shopper busca centralizar este proceso en una única experiencia.

La plataforma permitirá al usuario ingresar el enlace de una prenda que encontró en una tienda online o describir aquello que está buscando. A partir de esta información, Shopper analizará diferentes retailers, identificará productos iguales o similares y presentará hasta cinco alternativas, priorizando la opción que represente la mejor oportunidad de compra.

Como elemento diferencial, Shopper incorporará una funcionalidad de **Virtual Try-On**, permitiendo que el usuario cargue una fotografía de cuerpo completo para visualizar cómo podría verse utilizando la prenda seleccionada.

Una vez tomada la decisión, Shopper derivará al usuario directamente al retailer correspondiente para completar la compra.

---

# **2\. Problemática**

La experiencia actual de compra de moda online presenta diferentes fricciones.

### **2.1 Comparación fragmentada**

Los usuarios que buscan comprar una prenda suelen visitar diferentes tiendas online para encontrar mejores precios o alternativas.

En una situación de compra, una persona puede abrir entre **3 y 6 ventanas o pestañas del navegador** para comparar diferentes retailers.

Esto genera:

* Mayor tiempo dedicado a la búsqueda.  
* Repetición de búsquedas.  
* Comparación manual de productos.  
* Dificultad para determinar cuál es realmente la mejor alternativa.  
* Riesgo de comprar un producto más caro sin saber que estaba disponible a menor precio en otra tienda.

### **2.2 Incertidumbre sobre cómo se verá la prenda**

Una de las principales limitaciones del ecommerce de moda es que el usuario no puede experimentar físicamente el producto antes de comprarlo.

Las fotografías de modelos, tablas de medidas y descripciones ayudan a reducir la incertidumbre, pero no responden completamente a una pregunta fundamental:

**¿Cómo me quedaría esta prenda a mí?**

### **2.3 Sensibilidad al precio**

El precio continúa siendo uno de los factores determinantes en la decisión de compra.

Un usuario puede encontrar una prenda en una tienda por S/400 y posteriormente descubrir que el mismo producto estaba disponible por S/280 en otro retailer.

Sin una herramienta de comparación, el usuario debe descubrir esta diferencia por sus propios medios.

---

# **3\. Oportunidad**

Existe una oportunidad de simplificar el proceso de compra de moda mediante una experiencia que combine tres necesidades que actualmente se encuentran separadas:

**Comparar \+ visualizar \+ comprar.**

Shopper busca convertir un proceso que actualmente puede requerir múltiples búsquedas y pestañas en una experiencia centralizada.

En lugar de que el usuario tenga que buscar en diferentes retailers:

**Shopper busca por él.**

En lugar de que tenga que comparar manualmente:

**Shopper compara las alternativas.**

En lugar de comprar sin saber completamente cómo podría verse la prenda:

**Shopper permite visualizarla mediante IA.**

Y cuando el usuario está listo para comprar:

**Shopper lo lleva directamente al retailer.**

---

# **4\. Solución propuesta**

Shopper será una plataforma web que permita al usuario encontrar y comparar prendas disponibles en diferentes retailers.

El usuario podrá iniciar la búsqueda de dos maneras:

### **Opción A — Pegar un enlace**

El usuario puede copiar el enlace de una prenda que encontró en una tienda online y pegarlo en Shopper.

Shopper analizará el producto y buscará coincidencias en otros retailers.

### **Opción B — Describir lo que busca**

El usuario podrá describir la prenda que necesita.

Por ejemplo:

“Busco un vestido negro largo para una fiesta, hasta S/350.”

Shopper interpretará la solicitud y buscará alternativas disponibles.

Para la primera versión del producto, la funcionalidad de **pegar un enlace** será el flujo prioritario, ya que permite validar de manera más controlada la capacidad de identificación, comparación y matching de productos.

---

# **5\. Experiencia de usuario**

Para explicar el funcionamiento de Shopper utilizaremos el siguiente escenario:

### **Caso de uso — Pamela**

Pamela necesita comprar un vestido.

Ingresa a su tienda habitual y encuentra un vestido que le gusta.

**Precio: S/400**

Antes de realizar la compra, Pamela recuerda que existe Shopper.

Copia el enlace del vestido y entra a Shopper.

En la página principal encuentra un buscador con el mensaje:

**“Pega aquí el link para encontrar un mejor precio.”**

También encontrará una segunda alternativa:

**“Describe aquí la prenda que buscas y te daremos alternativas.”**

Pamela pega el enlace y presiona **Buscar**.

Shopper procesa la información del producto y realiza una búsqueda entre diferentes retailers.

Por ejemplo:

* Oechsle  
* Saga Falabella  
* Ripley  
* Tienda A  
* Tienda B

Shopper identifica que el mismo vestido está disponible en diferentes tiendas.

Los resultados muestran:

**Ripley — S/280**  
 **Oechsle — S/319**  
 **Saga Falabella — S/400**  
 **Tienda A — S/425**  
 **Tienda B — S/439**

Pamela descubre que el vestido que estaba a punto de comprar por **S/400** está disponible en Ripley por **S/280**.

Shopper le permitió encontrar un ahorro potencial de:

**S/120**

sin necesidad de visitar manualmente cada una de las tiendas.

---

# **6\. Comparación inteligente**

La comparación no deberá limitarse únicamente al precio.

Shopper deberá considerar diferentes variables para determinar cuál es la mejor alternativa:

* Coincidencia del producto.  
* Precio.  
* Descuento.  
* Disponibilidad.  
* Talla.  
* Color.  
* Características.  
* Similitud visual.  
* Condiciones relevantes de compra.

El sistema mostrará un máximo de **cinco alternativas**, evitando saturar al usuario con una cantidad excesiva de resultados.

La primera alternativa deberá representar, cuando sea posible, la **mejor oportunidad de compra**.

La prioridad inicial será:

**Encontrar el mismo producto a un menor precio.**

Cuando no exista coincidencia exacta, Shopper podrá presentar productos similares, diferenciándolos claramente de aquellos que corresponden al mismo producto.

---

# **7\. Virtual Try-On**

Una vez que Pamela encuentra la alternativa que desea comprar, Shopper incorpora una segunda funcionalidad:

### **Virtual Try-On**

Al seleccionar el producto, Shopper mostrará una invitación:

**¿Te gustaría ver cómo te queda?**

**Carga una foto de cuerpo completo y pruébatelo antes de comprarlo.**

Pamela carga una fotografía de cuerpo completo.

La inteligencia artificial utilizará la fotografía y la información visual de la prenda seleccionada para generar una representación de Pamela utilizando el producto.

El objetivo es reducir la incertidumbre antes de la compra y ayudar al usuario a tomar una decisión con mayor confianza.

---

# **8\. Conversión**

Después de visualizar el resultado, Pamela podrá continuar con su compra.

La pantalla mostrará:

**¿Te gusta cómo te queda?**

Y un CTA:

**Continuar tu compra en Ripley →**

Al hacer clic, Pamela será redirigida al retailer donde podrá completar la compra.

Shopper no gestionará inicialmente:

* Checkout.  
* Pagos.  
* Despacho.  
* Devoluciones.  
* Atención postventa.

La función de Shopper en esta etapa será:

**Descubrir → Comparar → Recomendar → Visualizar → Derivar.**

---

# **9\. Alcance de la Etapa 1**

La primera etapa estará enfocada exclusivamente en validar el núcleo de la propuesta de valor.

### **El MVP deberá permitir:**

1. Ingresar a Shopper.  
2. Pegar el enlace de un producto.  
3. Identificar la prenda.  
4. Buscar el producto en diferentes retailers.  
5. Comparar alternativas.  
6. Mostrar hasta cinco resultados.  
7. Priorizar la mejor oportunidad de compra.  
8. Seleccionar un producto.  
9. Realizar un Virtual Try-On.  
10. Redirigir al retailer seleccionado.

### **Fuera del alcance inicial**

Para mantener el MVP enfocado, no se contemplará inicialmente:

* Marketplace propio.  
* Carrito de compra.  
* Sistema de pagos.  
* Gestión logística.  
* Gestión de devoluciones.  
* Cuenta de usuario avanzada.  
* Programa de fidelización.  
* Suscripciones.  
* Publicidad.  
* Integración comercial profunda con retailers.

Estas funcionalidades podrán evaluarse en etapas posteriores.

---

# **10\. Propuesta de valor**

La propuesta de valor de Shopper puede resumirse en:

### **“Encuentra dónde comprarlo mejor y pruébatelo antes de comprar.”**

Shopper busca ahorrar al usuario dos recursos fundamentales:

**Tiempo**  
 Evita que tenga que visitar múltiples tiendas para comparar.

**Dinero**  
 Identifica oportunidades de compra más económicas.

Y agrega un tercer elemento:

**Confianza**  
 Permite visualizar cómo podría verse la prenda antes de tomar la decisión.

---

# **11\. Flujo principal**

La experiencia completa de la Etapa 1 puede resumirse en:

**PRODUCTO**

↓

**Pegar enlace / describir producto**

↓

**SHOPPER IDENTIFICA LA PRENDA**

↓

**BUSCA EN DIFERENTES RETAILERS**

↓

**COMPARA Y ORDENA**

↓

**5 ALTERNATIVAS**

↓

**USUARIO SELECCIONA UNA**

↓

**VIRTUAL TRY-ON**

↓

**USUARIO DECIDE COMPRAR**

↓

**CONTINUAR COMPRA EN RETAILER**

---

# **12\. Objetivo del MVP**

El objetivo principal de esta primera etapa no es construir una plataforma de ecommerce completa.

Es validar una hipótesis:

**¿Los usuarios están dispuestos a utilizar una plataforma que encuentre mejores precios de prendas online y les permita visualizar cómo podrían quedarles antes de comprar?**

Si la respuesta es positiva, Shopper podrá evolucionar hacia una plataforma mucho más amplia de descubrimiento y compra de moda.

La Etapa 1 representa, por lo tanto, el primer paso para construir una plataforma capaz de convertirse en un **comparador inteligente de moda**, donde la inteligencia artificial no solo encuentre productos, sino que ayude al usuario a decidir qué comprar.

---

## **13\. Visión de evolución**

Aunque la primera etapa será deliberadamente limitada, el concepto puede evolucionar posteriormente hacia una experiencia mucho más completa:

**Etapa 1**  
 Comparación \+ Virtual Try-On.

**Etapa 2**  
 Búsqueda inteligente por texto, imagen y preferencias.

**Etapa 3**  
 Recomendaciones personalizadas según usuario, estilo, presupuesto y contexto.

**Etapa 4**  
 Integración profunda con retailers y disponibilidad en tiempo real.

**Etapa 5**  
 Shopper como plataforma integral de descubrimiento de moda.

La visión de largo plazo es que el usuario no tenga que preguntarse:

**”¿En qué tienda venden esto?”**

sino simplemente:

**“Quiero esto.”**

Y Shopper se encargue de encontrarlo, compararlo, mostrárselo y llevarlo hasta el lugar donde pueda comprarlo en las mejores condiciones.

