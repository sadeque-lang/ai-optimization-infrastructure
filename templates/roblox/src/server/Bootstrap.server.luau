-- Server bootstrap. Keep economy, inventory, progression and rewards server-authoritative.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

print(string.format("Server booted; round duration: %d seconds", Config.RoundDurationSeconds))

-- Create remotes explicitly and validate every client payload in server handlers.
-- Never trust client-supplied currency, rewards, damage, ownership or progression.
