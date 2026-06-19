import json
import pyttsx3
import paho.mqtt.client as mqtt

last_status = ""
last_reason = ""


def speak(text):
    try:
        engine = pyttsx3.init()

        engine.setProperty(
            "rate",
            140
        )

        engine.say(text)

        engine.runAndWait()

        engine.stop()

    except Exception as e:
        print("Speech Error:", e)


def on_message(client, userdata, msg):

    global last_status
    global last_reason

    try:

        data = json.loads(
            msg.payload.decode()
        )

        status = data.get(
            "env_status",
            "NORMAL"
        )

        reason = data.get(
            "reason",
            "SAFE"
        )

        print("\n====================")
        print("Status :", status)
        print("Reason :", reason)
        print("====================")

        # Ignore only if BOTH are unchanged

        if (
            status == last_status and
            reason == last_reason
        ):
            return

        last_status = status
        last_reason = reason

        if status == "CAUTION":

            speak(
                f"Warning. Environment caution. {reason}"
            )

        elif status == "DANGER":

            speak(
                f"Danger detected. {reason}. Please check immediately."
            )

    except Exception as e:

        print(
            "Error:",
            e
        )


client = mqtt.Client()

client.on_message = on_message

client.connect(
    "localhost",
    1883,
    60
)

client.subscribe(
    "factory/prediction"
)

print("Voice Alert Ready")

client.loop_forever()