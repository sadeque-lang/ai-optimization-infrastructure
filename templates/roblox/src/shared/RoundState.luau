-- Pure, deterministic round-state transitions. Server code owns the state.
local RoundState = {}

local function validateDuration(value, name)
    if type(value) ~= "number" or value < 1 or value % 1 ~= 0 then
        error(name .. " must be a positive integer", 3)
    end
end

function RoundState.new(config)
    assert(type(config) == "table", "config must be a table")
    validateDuration(config.RoundDurationSeconds, "RoundDurationSeconds")
    validateDuration(config.IntermissionSeconds, "IntermissionSeconds")

    return table.freeze({
        phase = "Intermission",
        remainingSeconds = config.IntermissionSeconds,
        roundNumber = 0,
    })
end

function RoundState.advance(state, config)
    assert(type(state) == "table", "state must be a table")
    assert(type(config) == "table", "config must be a table")
    validateDuration(config.RoundDurationSeconds, "RoundDurationSeconds")
    validateDuration(config.IntermissionSeconds, "IntermissionSeconds")

    if state.phase == "Intermission" then
        return table.freeze({
            phase = "Active",
            remainingSeconds = config.RoundDurationSeconds,
            roundNumber = state.roundNumber + 1,
        })
    end

    if state.phase == "Active" then
        return table.freeze({
            phase = "Intermission",
            remainingSeconds = config.IntermissionSeconds,
            roundNumber = state.roundNumber,
        })
    end

    error("unsupported round phase: " .. tostring(state.phase), 2)
end

return table.freeze(RoundState)
