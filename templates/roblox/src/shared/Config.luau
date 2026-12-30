-- Shared, non-secret game configuration.
local Config = {
    RoundDurationSeconds = 180,
    IntermissionSeconds = 15,
    MaxPlayers = 6,
}

return table.freeze(Config)
