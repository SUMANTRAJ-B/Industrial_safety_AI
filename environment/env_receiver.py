import json
import joblib
import paho.mqtt.client as mqtt

# Load trained Random Forest model
env_model = joblib.load("environment_rf.pkl")


def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())

        # Extract values from ESP32 JSON
        gas = data.get("gas_ppm", 0)
        flame = data.get("flame", 0)
        temp = data.get("temp", 0)
        humidity = data.get("humidity", 0)
        dust = data.get("dust", 0)


        # Random Forest confidence only

        try:
            confidence = max(
                env_model.predict_proba(
                    [[gas, flame, temp, humidity, dust]]
                )[0]
            ) * 100
        except:
            confidence = 100

        # -----------------------------------
        # RULE-BASED DECISION
        # -----------------------------------

        if flame == 0:
            prediction = "DANGER"
            reason = "FIRE"

        elif gas >= 2000:
            prediction = "DANGER"
            reason = "GAS_LEAK"

        elif dust >= 2500:
            prediction = "DANGER"
            reason = "AIR_HAZARD"

        elif gas >= 1500:
            prediction = "CAUTION"
            reason = "HIGH_GAS"

        elif dust >= 1700:
            prediction = "CAUTION"
            reason = "HIGH_DUST"

        else:
            prediction = "NORMAL"
            reason = "SAFE"

        print("\n==============================")

        print("SENSOR DATA RECEIVED")
        print("==============================")
        print(f"Gas PPM      : {gas}")
        print(f"Flame        : {flame}")
        print(f"Temperature  : {temp} °C")
        print(f"Humidity     : {humidity} %")
        print(f"Dust         : {dust}")
        print(f"AI Confidence: {confidence:.2f}%")
        print(f"AI Reason    : {reason}")

        # Build response for ESP32
        response = {
            "env_status": prediction,
            "reason": reason,
            "confidence": round(confidence, 2),

            "gas": gas,
            "dust": dust,
            "temp": temp,
            "humidity": humidity,

            "factory_status": prediction
        }

        # Send prediction back to ESP32
        client.publish(
            "factory/prediction",
            json.dumps(response)
        )

        print("Prediction sent back to ESP32")

    except Exception as e:
        print("ERROR:", e)


client = mqtt.Client()

client.on_message = on_message

client.connect("localhost", 1883, 60)

client.subscribe("environment/env_sensors")

print("====================================")
print(" AI Receiver + Random Forest Ready ")
print("====================================")

client.loop_forever()