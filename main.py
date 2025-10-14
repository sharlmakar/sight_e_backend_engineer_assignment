import time
import logging
from shared import ScheduleProvider, DeviceController, Clock

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


def compute_targets(schedule, statuses):
    """Redistribute targets if some devices can't meet theirs."""
    potentials = {
        name: (status.potential_power_output if status else 0)
        for name, status in statuses.items()
    }

    total_sched = sum(schedule.values())
    total_potential = sum(potentials.values())

    # If total potential is 0, everything goes to 0
    if total_potential == 0:
        logging.warning("All device potentials are zero — using schedule values directly.")
        return schedule

    # Distribute schedule proportionally based on available potential
    adjusted = {}
    for n in schedule:
        share = potentials[n] / total_potential
        adjusted[n] = int(total_sched * share)
    return adjusted


def main():
    # Example schedule data
    schedule_data = [
        {"A": 100, "B": 200, "C": 300},
        {"A": 50, "B": 200, "C": 400},
    ]

    provider = ScheduleProvider(schedule_data)
    devices = {n: DeviceController(n) for n in ["A", "B", "C"]}
    latest_status = {n: None for n in devices.keys()}

    logging.info("Starting scheduler")

    try:
        while True:
            # Get current schedule
            try:
                schedule = provider.get_current_power_targets()
            except IndexError:
                logging.warning(" Time block out of range — resetting clock.")
                try:
                    Clock._current_time_block = 0  # reset internal clock counter
                    schedule = provider.get_current_power_targets()
                except Exception as e:
                    logging.error("Failed after clock reset: {0}".format(e))
                    schedule = {n: 0 for n in devices.keys()}

            logging.info("Current schedule: {}".format(schedule))

            # Read device statuses
            for n, c in devices.items():
                try:
                    latest_status[n] = c.get_device_status()
                except Exception:
                    latest_status[n] = None

            # Compute adjusted targets based on potentials
            targets = compute_targets(schedule, latest_status)
            logging.info("Adjusted targets: {}".format(targets))

            # Send new targets
            for n, c in devices.items():
                target = targets.get(n, 0)
                logging.info(f"Setting {n} target to {target}")
                try:
                    c.set_power_target(target)
                except Exception as e:
                    logging.warning(f"[{n}] Failed to set power ({e}), fallback to 0.")
                    try:
                        c.set_power_target(0)
                    except Exception:
                        pass

            time.sleep(2)

    except KeyboardInterrupt:
        logging.info("Stopped scheduler.")


if __name__ == "__main__":
    main()
