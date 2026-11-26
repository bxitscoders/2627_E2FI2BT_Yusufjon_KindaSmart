import wifi

print("Available WiFi networks:")
for network in wifi.radio.start_scanning_networks():
    print("\t%s\t\tRSSI: %d\tChannel: %d" % (
          str(network.ssid, "utf-8"),
          network.rssi, network.channel))

wifi.radio.stop_scanning_networks()