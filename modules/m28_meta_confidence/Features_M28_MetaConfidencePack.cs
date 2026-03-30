using System;
using System.Collections.Generic;

namespace SkynetDogs.Features
{
    public static class Features_M28_MetaConfidencePack
    {
        public static void ComputeM28MetaConfidencePack(List<Runner> runners)
        {
            if (runners == null || runners.Count == 0) return;
            foreach (var r in runners)
            {
                if (r == null) continue;

                double stdPctRank = Nz(r.stdPctRank);
                double numTop1 = Nz(r.numTop1);
                double numTop3 = Nz(r.numTop3);
                double avgEntropy = Nz(r.avgEntropy);
                double clarityRatio = Nz(r.clarityRatio);
                double missingness = Nz(r.MissingnessBurdenRaw);
                double featureComplete = Nz(r.FeatureCompletenessRaw);
                double coverage = Nz(r.CoverageScoreRaw);

                r.PredictionStability = System.Math.Exp(-System.Math.Abs(stdPctRank));
                r.ModelAgreementStrength = (numTop1 + 0.5 * numTop3) / 12.0;
                r.FeatureCompleteness = featureComplete;
                r.CoverageScore = coverage;
                r.OutOfDomainRace = (coverage < 0.50 || featureComplete < 0.70) ? 1 : 0;
                r.MissingnessBurden = missingness;

                double rawConfidence =
                    0.30 * r.PredictionStability +
                    0.25 * r.ModelAgreementStrength +
                    0.20 * (1.0 - avgEntropy) +
                    0.15 * clarityRatio +
                    0.10 * featureComplete -
                    0.20 * missingness;

                r.InputReliabilityScore = rawConfidence;
                r.SpecialistAgreementIndex = r.ModelAgreementStrength;
                r.DistributionShiftFlag = (stdPctRank > 0.60 || avgEntropy > 0.75) ? 1 : 0;
                r.ConfidenceCalibrationBucket =
                    rawConfidence > 0.70 ? 3 :
                    rawConfidence > 0.45 ? 2 :
                    rawConfidence > 0.20 ? 1 : 0;
            }
        }
        private static double Nz(double value) => (double.IsNaN(value) || double.IsInfinity(value)) ? 0.0 : value;
    }
}
