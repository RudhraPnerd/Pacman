from helpers.load.types.customization_catalogs.load_upgrades_jsons import load_modifiers

def get_equipped_ids(save):
    data = save.get_upgrades()
    return [uid for uid in data["equipped"] if uid is not None]

def apply_upgrades(configs, save, pacman, ghosts):
    equipped = get_equipped_ids(save)
    modifiers = load_modifiers()
    for uid in equipped:
        if uid == "extra_life":
            modifiers["extra_lives"] += 1

        elif uid == "longer_power":
            modifiers["frightened_multiplier"] = 1.5

        elif uid == "ghost_bounty":
            modifiers["ghost_score_multiplier"] = 1.5

        elif uid == "speed_boost":
            modifiers["pacman_speed_multiplier"] = 1.25
            if hasattr(pacman, "speed"):
                pacman.speed = int(pacman.speed * 1.25)

        elif uid == "slow_ghosts":
            modifiers["ghost_speed_multiplier"] = 0.8
            for ghost in ghosts:
                for mode in ghost.speeds:
                    ghost.speeds[mode] = max(1, int(ghost.speeds[mode] * 0.8))

        elif uid == "starting_power":
            modifiers["start_powered"] = True

    return modifiers