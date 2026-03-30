// M30WeatherProvider.cs
public sealed class M30WeatherProvider : IM30WeatherProvider
{
    private readonly Dictionary<long, M30Features> _byRunId = new();

    public M30WeatherProvider(M30WeatherConfig cfg)
    {
        // TODO: load parquet with a fast columnar reader
        // Required columns:
        // RunId, RaceId, DogId, weather_adjusted_time,
        // finish_par_delta_weather_adj_gated,
        // prod_sectional_score_gated_strict,
        // prod_weather_score_core,
        // prod_straight_track_weapon_score_strict,
        // sectional_par_confidence_bucket,
        // sectional_par_confidence_weight,
        // sectional_par_distance_gap,
        // prod_flag_weather_core_top5,
        // prod_flag_straight_track_top5
    }

    public bool TryGetFeatures(long runId, out M30Features features)
        => _byRunId.TryGetValue(runId, out features!);
}