# M25 Composite Pace Structure - Integration Command Pack
Copy-Item "S:\Modelling\Docs\Mick\Features_M25_CompositePaceStructure.cs" `
          "C:\SkynetDogs\src\Features\Features_M25_CompositePaceStructure.cs" -Force

# Add M25 AFTER:
# M1 / M2 / M3 / M8 / M15 / M16 / M17 / M18 / M19 / M20

dotnet build C:\SkynetDogs\SkynetDogs.sln -c Release

dotnet run --project C:\SkynetDogs\SkynetDogs.csproj -- `
  --mode backfill --module M25 --date-from 2025-01-01 --date-to 2025-01-07 --sample-races 50

dotnet run --project C:\SkynetDogs\SkynetDogs.csproj -- `
  --mode backfill --module M25 --date-from 2020-01-01 --date-to 2026-12-31

dotnet run --project C:\SkynetDogs\SkynetDogs.csproj -- `
  --mode train --config configs\train_v1_1.json --enable-module M25

dotnet run --project C:\SkynetDogs\SkynetDogs.csproj -- `
  --mode evaluate --baseline run_v1_1_baseline --candidate run_v1_1_plus_m25
