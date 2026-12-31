local Config = require("../src/shared/Config")
local RoundState = require("../src/shared/RoundState")

local state = RoundState.new(Config)
assert(state.phase == "Intermission", "round should start in intermission")
assert(
    state.remainingSeconds == Config.IntermissionSeconds,
    "intermission duration should be loaded"
)
assert(state.roundNumber == 0, "round counter should start at zero")

local active = RoundState.advance(state, Config)
assert(active.phase == "Active", "intermission should advance to active")
assert(active.remainingSeconds == Config.RoundDurationSeconds, "active duration should be loaded")
assert(active.roundNumber == 1, "round counter should increment once")
assert(state.phase == "Intermission", "transition must not mutate previous state")

local nextIntermission = RoundState.advance(active, Config)
assert(nextIntermission.phase == "Intermission", "active should advance to intermission")
assert(
    nextIntermission.remainingSeconds == Config.IntermissionSeconds,
    "intermission duration should reset"
)
assert(nextIntermission.roundNumber == 1, "round counter should remain stable at round end")

local ok = pcall(function()
    RoundState.new({ RoundDurationSeconds = 0, IntermissionSeconds = 15 })
end)
assert(not ok, "invalid round duration must be rejected")

print("RoundState tests passed")
