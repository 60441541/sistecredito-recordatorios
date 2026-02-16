import traceback

with open("log.txt", "a", encoding="utf-8") as log:
    log.write("\n\n--- EJECUCION NUEVA ---\n")

try:

    print("INICIANDO SCRIPT...")

    import json
    from datetime import datetime
    from twilio.rest import Client
    import os
    from dotenv import load_dotenv

    # ======================
    # CARGAR VARIABLES
    # ======================
    load_dotenv()

    ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
    AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")

    client = Client(ACCOUNT_SID, AUTH_TOKEN)

    FROM_WHATSAPP = "whatsapp:+14155238886"  # Sandbox Twilio
    DIAS_ANTES = 1  # 1 día antes

    print("TWILIO CONECTADO")

    # ======================
    # CARGAR PAGOS
    # ======================
    with open("pagos.json", "r", encoding="utf-8") as f:
        pagos = json.load(f)

    hoy = datetime.now().date()

    print("HOY ES:", hoy)

    # ======================
    # PROCESAR PAGOS
    # ======================
    for pago in pagos:

        print("LEYENDO PAGO:", pago["empresa"])

        fecha_pago = datetime.strptime(
            pago["proximo_pago"],
            "%Y-%m-%d"
        ).date()

        dias_restantes = (fecha_pago - hoy).days

        print("DIAS RESTANTES:", dias_restantes)

        # 🔥 MODO PRUEBA
        if dias_restantes == 1:

            mensaje = (
                "📌 *Recordatorio de pago – Sistecrédito*\n\n"
                f"👤 Cliente: {pago['cliente']}\n"
                f"🏪 Comercio: {pago['empresa']}\n"
                f"💳 Cuota: {pago['cuota_actual']} de {pago['total_cuotas']}\n"
                f"💰 Valor mínimo: ${pago['valor_minimo']}\n"
                f"📅 Próximo pago: {fecha_pago.strftime('%d/%m/%Y')}\n\n"
                "⚠️ Evita recargos pagando a tiempo."
            )

            for numero in pago["notificar_a"]:
                msg = client.messages.create(
                    body=mensaje,
                    from_=FROM_WHATSAPP,
                    to=numero
                )
                print("MENSAJE ENVIADO A:", numero)

    print("FINALIZADO")

except Exception as e:
    with open("log.txt", "a", encoding="utf-8") as log:
            log.write("ERROR:\n")
            log.write(traceback.format_exc())

