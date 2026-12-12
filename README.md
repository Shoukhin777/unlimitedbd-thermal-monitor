# UnlimitedBD Thermal Monitor

Created and owned by Shoukhin.

Read local Linux thermal-zone sensor observations and evaluate them against an explicit operator-specified temperature policy.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the fixture example. For Linux live sensor readings use python tool.py example.json --live; this retains only the supplied temperature thresholds and replaces the synthetic sensors with available local thermal zones. No live configuration is changed.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Temperature observations in integer millidegrees Celsius; an explicit warning and critical threshold. Optional local Linux thermal-zone collector.

Output: Per-sensor status, aggregate worst status and unavailable sensor count.

Limitations: Linux thermal-zone sensor read only; sensor type labels and units depend on kernel/driver. Windows and unsupported systems return unavailable. No CPU throttling, fan control, shutdown, hardware modification or safety certification. Thresholds are caller-selected, not hardware recommendations.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Thermal #Linux #Temperature #HardwareMonitoring #Diagnostics #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
