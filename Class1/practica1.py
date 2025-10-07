# --- Importar las bibliotecas necesarias ---
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

# --- 1. CONFIGURACIÓN INICIAL (¡PERSONALIZA ESTO!) ---
USUARIO = "paulpw"
CONTRASENA = "Abc.123"
RUTA_EXCEL_ENTRADA = "C:/Downloads/Fleet september 31 original.xlsx"
RUTA_EXCEL_SALIDA = "C:/Downloads/Fleet september 31 nuevo.xlsx"
NOMBRE_COLUMNA_UNIDAD = "Nickname" # Nombre de la columna con las unidades en tu Excel

# La URL de la página donde está la lista de todos los carros para buscar
# (la de tu 3ra captura de pantalla)
CARS_PAGE_URL = "https://oneswitch.rently.com.ar/Cars" # ¡VERIFICA ESTA URL!

# --- 2. LOGIN E INICIO ---
driver = webdriver.Chrome()
# The URL from your screenshot
driver.get("https://oneswitch.rently.com.ar/Account/Login?ReturnUrl=%2FDashboard") 
driver.maximize_window()

try:
    wait = WebDriverWait(driver, 20)
    
    # Proceso de Login
    # Based on your screenshot, these are the most likely selectors.
    # Use your browser's "Inspect" tool to confirm the exact 'id' or 'name'.
    
    # The ID for the "User" field is likely "User" or "Username"
    campo_usuario = wait.until(EC.presence_of_element_located((By.ID, "User")))
    
    # The ID for the "Password" field is almost always "Password"
    campo_contrasena = driver.find_element(By.ID, "Password")
    
    # The button can be found by its text
    boton_login = driver.find_element(By.XPATH, "//button[text()='Log in']")

    campo_usuario.send_keys(USUARIO)
    campo_contrasena.send_keys(CONTRASENA)
    boton_login.click()
    print("Login attempt submitted...")

    # --- 3. LEER EXCEL Y PROCESAR CADA UNIDAD ---
    df_unidades = pd.read_excel(RUTA_EXCEL_ENTRADA)
    lista_de_resultados = []

    for index, fila in df_unidades.iterrows():
        numero_unidad = str(fila[NOMBRE_COLUMNA_UNIDAD]) # Convertimos a string por si acaso
        print(f"\n--- Procesando unidad: {numero_unidad} ---")

        try:
            # 1. NAVEGAR a la página de búsqueda de carros
            driver.get(CARS_PAGE_URL)
            
            # 2. BUSCAR la unidad
            selector_barra_busqueda = (By.XPATH, "//input[contains(@placeholder, 'Search')]") # Ejemplo
            barra_busqueda = wait.until(EC.element_to_be_clickable(selector_barra_busqueda))
            barra_busqueda.clear()
            barra_busqueda.send_keys(numero_unidad)
            barra_busqueda.send_keys(Keys.RETURN)
            print(f"Buscando '{numero_unidad}'...")
            time.sleep(3) # Pausa para que la búsqueda se complete

            # 3. HACER CLIC en el resultado
            # Este selector busca la primera fila (tr[1]) y el segundo campo (td[2]), que parece ser la placa
            selector_resultado = (By.XPATH, "//tbody/tr[1]/td[2]") # ¡EJEMPLO! Puede ser td[1] si es el Nickname
            resultado_clic = wait.until(EC.element_to_be_clickable(selector_resultado))
            print("Resultado encontrado, haciendo clic...")
            resultado_clic.click()

            # 4. HACER CLIC en la pestaña "Bookings"
            selector_bookings_tab = (By.LINK_TEXT, "Bookings") # Este suele funcionar bien si el texto es "Bookings"
            bookings_tab = wait.until(EC.element_to_be_clickable(selector_bookings_tab))
            print("Navegando a la pestaña 'Bookings'...")
            bookings_tab.click()

            # 5. EXTRAER DATOS de la primera fila de la tabla de bookings
            # Esperamos a que la primera fila de la tabla de bookings esté visible
            wait.until(EC.presence_of_element_located((By.XPATH, "//tbody/tr[1]")))
            
            # ¡IMPORTANTE! Debes ajustar los números de 'td[X]' según la posición de la columna que quieres
            cliente = driver.find_element(By.XPATH, "//tbody/tr[1]/td[4]").text
            fecha_pickup = driver.find_element(By.XPATH, "//tbody/tr[1]/td[2]").text
            fecha_dropoff = driver.find_element(By.XPATH, "//tbody/tr[1]/td[3]").text
            status = driver.find_element(By.XPATH, "//tbody/tr[1]/td[7]").text
            
            print(f"Datos extraídos: Cliente: {cliente}, Estado: {status}")
            
            resultado = {
                "Unidad": numero_unidad,
                "Último Cliente": cliente,
                "Fecha Pick Up": fecha_pickup,
                "Fecha Drop Off": fecha_dropoff,
                "Estado de la Renta": status,
                "Observaciones": "Encontrado"
            }

        except Exception as e:
            print(f"ERROR: No se pudo procesar la unidad {numero_unidad}. Puede que no se encontrara o un selector falló.")
            resultado = {
                "Unidad": numero_unidad,
                "Último Cliente": "N/A",
                "Fecha Pick Up": "N/A",
                "Fecha Drop Off": "N/A",
                "Estado de la Renta": "No encontrado",
                "Observaciones": "Error en el proceso."
            }
        
        lista_de_resultados.append(resultado)

    # --- 4. GUARDAR LOS RESULTADOS ---
    print("\nProceso completado. Guardando resultados en Excel...")
    df_resultados = pd.DataFrame(lista_de_resultados)
    df_resultados.to_excel(RUTA_EXCEL_SALIDA, index=False)
    print(f"¡Éxito! Reporte guardado en: {RUTA_EXCEL_SALIDA}")

finally:
    driver.quit()