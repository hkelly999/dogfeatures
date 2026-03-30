// IM30WeatherProvider.cs
public interface IM30WeatherProvider
{
    // Return a per-runner feature object keyed by RunId (preferred), else by RaceId+DogId
    bool TryGetFeatures(long runId, out M30Features features);
}

// M30Features.cs
public sealed class M30Features
{
    public long RunId { get; set; }
    public long RaceId { get; set; }
    public long DogId { get; set; }

    // Core
    public float WeatherAdjustedTime { get; set; }
    public float FinishParDeltaGated { get; set; }
    public float SectionalScoreStrict { get; set; }
    public float WeatherScoreCore { get; set; }
    public float StraightWeaponStrict { get; set; }

    // Confidence
    public string SectionalConfidenceBucket { get; set; } = "";
    public float SectionalConfidenceWeight { get; set; }
    public float SectionalDistanceGap { get; set; }

    // Flags
    public bool ProdFlagWeatherCoreTop5 { get; set; }
    public bool ProdFlagStraightTop5 { get; set; }
}

// M30WeatherConfig.cs
public sealed class M30WeatherConfig
{
    public string FinalPackParquetPath { get; set; } =
        @"S:\Modelling\Features\M30D\FinalPack_CAPFixed\m30d_final_production_feature_pack_v2.parquet";

    public string M30FParquetPath { get; set; } =
        @"S:\Modelling\Features\M30F\m30f_next_start_interactions.parquet";
}