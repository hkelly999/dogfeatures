using System;
using System.Collections.Generic;

namespace SkynetDogs.Features
{
    public static class Features_M27_StructuralStatePack
    {
        public static void ComputeM27StructuralStatePack(List<Runner> runners)
        {
            if (runners == null || runners.Count == 0) return;
            foreach (var r in runners)
            {
                if (r == null) continue;
                double slope10 = Nz(r.ImprovementSlopeLast10);
                double slope5 = Nz(r.ShortTermTrendLast5);
                double accel = Nz(r.TrendAccelerationIndex);
                double volatility = Nz(r.PerformanceVolatilityLast10);
                double breakout = Nz(r.BreakoutProbabilityIndex);
                double decline = Nz(r.DeclineRiskScore);
                double fatigue = Nz(r.FatigueRiskIndex);
                double freshness = Nz(r.DaysBreakRating);

                r.ImprovingState = (slope10 > 0.15 && slope5 > 0.10 && accel >= 0) ? 1 : 0;
                r.RegressingState = (slope10 < -0.15 && slope5 < -0.10) ? 1 : 0;
                r.VolatileState = (volatility > 0.50) ? 1 : 0;
                r.StableEliteState = (breakout > 0.40 && volatility < 0.20 && decline < 0.10) ? 1 : 0;
                r.StableWeakState = (decline > 0.40 && volatility < 0.20) ? 1 : 0;
                r.BounceRisk = (slope5 < slope10 && accel < -0.10) ? 1 : 0;
                r.FreshnessRebound = (freshness > 0.25 && breakout > 0.20) ? 1 : 0;
                r.OverRacingFatigueRisk = (fatigue > 0.40 && slope5 < 0) ? 1 : 0;
                r.TrendPersistence = 0.60 * slope10 + 0.40 * slope5;
                r.StateChangeIntensity = System.Math.Abs(accel) + volatility + decline;
            }
        }
        private static double Nz(double value) => (double.IsNaN(value) || double.IsInfinity(value)) ? 0.0 : value;
    }
}
