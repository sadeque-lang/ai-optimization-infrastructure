-- Server bootstrap. Keep economy, inventory, progression and rewards server-authoritative.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared:WaitForChild("Config"))
local RoundState = require(Shared:WaitForChild("RoundState"))

local initialRoundState = RoundState.new(Config)
print(
    string.format(
        "Server booted; phase: %s; remaining: %d seconds",
        initialRoundState.phase,
        initialRoundState.remainingSeconds
    )
)

-- Create remotes explicitly and validate every client payload in server handlers.
-- Never trust client-supplied currency, rewards, damage, ownership or progression.
