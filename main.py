import time
import logging
from shared import ScheduleProvider, DeviceController

# Configure logging for clear console output
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


def main():
    """Part 1 — read the schedule every 2s, send power targets, and log device statuses every 10s."""

    # Sample schedule: 2 time blocks, 3 devices
    schedule_data = [
        {"A": 100, "B": 200, "C": 300},
        {"A": 50, "B": 100, "C": 150},
    ]

    # Create shared.py helpers
    provider = ScheduleProvider(schedule_data)
    devices = {name: DeviceController(name) for name in ["A", "B", "C"]}

    logging.info("Starting scheduler...")

    start_time = time.time()

    try:
        while True:
            # --- Get current schedule ---
            try:
                schedule = provider.get_current_power_targets()
            except Exception as e:
                logging.warning(f"Failed to read schedule: {e}")
                schedule = {n: 0 for n in devices.keys()}

            # --- Set power targets ---
            for name, controller in devices.items():
                target = schedule.get(name, 0)
                try:
                    controller.set_power_target(target)
                except Exception as e:
                    logging.warning(f"[{name}] failed to set target ({e}). Fallback to 0.")
                    try:
                        controller.set_power_target(0)
                    except Exception:
                        pass

            # --- Log statuses every 10s ---
            elapsed = time.time() - start_time
            if int(elapsed) % 10 == 0:
                statuses = {}
                for name, controller in devices.items():
                    try:
                        status = controller.get_device_status()
                        statuses[name] = (
                            status.current_power_output,
                            status.potential_power_output,
                        )
                    except Exception as e:
                        statuses[name] = None
                logging.info(f"Device statuses: {statuses}")

            # Wait 2s before next schedule update
            time.sleep(2)

    except KeyboardInterrupt:
        logging.info("Stopped scheduler.")


if __name__ == "__main__":
    main()
