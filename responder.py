import json
import re
import time
import sys
from dataclasses import dataclass
from tarfile import LENGTH_NAME

import meshtastic
import meshtastic.serial_interface
from pubsub import pub




def on_receive(packet, interface):
    decoded = packet.get("decoded", {})
    portnum = decoded.get("portnum")
    if portnum != "TEXT_MESSAGE_APP":
        return

    text = decoded.get("text", {})
    if not text:
        return

    print(f"Received this text {text}")

    if "test" not in text.lower():
        return

    
    print("A test message. Sending reply.")

    if packet.get("to") == interface.myInfo.my_node_num:
        interface.sendText(
                "Received in Karori",
                destinationId=packet["from"]
        )
    else:
        interface.sendText(
                "Received in Karori",
                channelIndex=packet["channel"]
        )

def on_connection(interface, topic=pub.AUTO_TOPIC):
    print(f"Conneced to device: {interface.myInfo}")


if __name__ == "__main__":
    try:
        pub.subscribe(on_receive, "meshtastic.receive")
        pub.subscribe(on_connection, "meshtastic.connection.established")

        iface = meshtastic.serial_interface.SerialInterface()

        time.sleep(2)

        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nExiting...")
        iface.close()
