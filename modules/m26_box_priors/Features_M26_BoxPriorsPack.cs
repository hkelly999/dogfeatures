using System;
using System.Collections.Generic;

namespace SkynetDogs.Features
{
    public static class Features_M26_BoxPriorsPack
    {
        public static void ComputeM26BoxPriorsPack(List<Runner> runners)
        {
            if (runners == null || runners.Count == 0) return;
            foreach (var r in runners)
            {
                if (r == null) continue;
                double trackBoxWinPrior = Nz(r.TrackBoxWinPrior);
                double trackBoxPlacePrior = Nz(r.TrackBoxPlacePrior);
                double distanceBoxPrior = Nz(r.DistanceBoxPrior);
                double gradeBoxPrior = Nz(r.GradeBoxPrior);
                double breakConsistency = Nz(r.BoxBreakConsistencyRaw);
                double crowdRisk = Nz(r.BoxCrowdingVulnerabilityRaw);
                double boxClearancePrior = Nz(r.DistanceBoxClearancePrior);

                r.TrackBoxPrior = 0.60 * trackBoxWinPrior + 0.40 * trackBoxPlacePrior;
                r.BoxHeatIndex = 0.40 * trackBoxWinPrior + 0.25 * distanceBoxPrior + 0.20 * gradeBoxPrior + 0.15 * boxClearancePrior;
                r.BoxPodiumRate = trackBoxPlacePrior;
                r.BoxBreakConsistency = breakConsistency;
                r.BoxCrowdingVulnerability = crowdRisk;
                r.M26_BoxPriorEdgeScore =
                    0.30 * r.TrackBoxPrior +
                    0.20 * r.DistanceBoxPrior +
                    0.15 * r.GradeBoxPrior +
                    0.15 * r.BoxHeatIndex +
                    0.10 * r.BoxBreakConsistency -
                    0.10 * r.BoxCrowdingVulnerability;
            }
        }
        private static double Nz(double value) => (double.IsNaN(value) || double.IsInfinity(value)) ? 0.0 : value;
    }
}
