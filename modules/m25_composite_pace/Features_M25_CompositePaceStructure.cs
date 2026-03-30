using System;
using System.Collections.Generic;

namespace SkynetDogs.Features
{
    public static class Features_M25_CompositePaceStructure
    {
        public static void ComputeM25CompositePaceStructure(List<Runner> runners)
        {
            if (runners == null || runners.Count == 0) return;

            foreach (var r in runners)
            {
                if (r == null) continue;

                double earlyEma5       = Nz(r.EarlySpeedEMA5_RaceRel);
                double lateEma5        = Nz(r.LateSpeedEMA5_RaceRel);
                double overallEma5     = Nz(r.OverallSpeedEMA5_RaceRel);

                double earlyCons       = Nz(r.EarlySpeedConsistency_HistZ);
                double lateCons        = Nz(r.LateSpeedConsistency_HistZ);
                double overallCons     = Nz(r.OverallSpeedConsistency_HistZ);

                double earlyStd10      = Nz(r.EarlySpeedStd10_HistZ);
                double lateStd10       = Nz(r.LateSpeedStd10_HistZ);
                double overallStd10    = Nz(r.OverallSpeedStd10_HistZ);

                double leadProb        = Nz(r.LeadProbability_RaceRel);
                double earlyControl    = Nz(r.EarlyControlIndex_RaceRel);
                double pacePressure    = Nz(r.PacePressure_RaceRel);
                double leaderVuln      = Nz(r.LeaderVulnerability_RaceRel);
                double chaosResilience = Nz(r.ChaosResilienceIndex_RaceRel);

                double eClamp = Clamp(earlyEma5, -3.0, 3.0);
                double lClamp = Clamp(lateEma5, -3.0, 3.0);
                double oClamp = Clamp(overallEma5, -3.0, 3.0);

                r.EarlyLateBalanceScore = earlyEma5 - lateEma5;
                r.PaceSymmetryIndex = Math.Exp(-Math.Abs(r.EarlyLateBalanceScore));

                double expE = Math.Exp(eClamp);
                double expL = Math.Exp(lClamp);
                double expO = Math.Exp(oClamp);
                double denomELO = expE + expL + expO + 1e-9;
                double pE = expE / denomELO;
                double pL = expL / denomELO;
                double pO = expO / denomELO;

                r.EnergyDistributionEntropy = -(pE * SafeLog(pE) + pL * SafeLog(pL) + pO * SafeLog(pO));

                double denomEL = expE + expL + 1e-9;
                r.EarlyEnergyShare = expE / denomEL;
                r.LateEnergyShare  = expL / denomEL;

                r.LeadHoldScore =
                      0.40 * leadProb
                    + 0.25 * earlyControl
                    + 0.20 * earlyCons
                    + 0.15 * overallCons
                    - 0.20 * pacePressure
                    - 0.15 * leaderVuln;

                r.SettleSwoopScore =
                      0.40 * lateEma5
                    + 0.20 * lateCons
                    + 0.20 * chaosResilience
                    + 0.20 * leaderVuln
                    - 0.20 * leadProb;

                r.PaceShapeDependencyScore = Math.Abs(r.LeadHoldScore - r.SettleSwoopScore);

                double earlyFragility = Math.Max(0.0, r.EarlyLateBalanceScore);
                r.PressureConversionIndex = overallEma5 - (pacePressure * earlyFragility) + chaosResilience;

                r.EarlyToOverallConversion = overallEma5 - earlyEma5;
                r.LateToOverallConversion = overallEma5 - lateEma5;

                double convEarly = Math.Exp(-Math.Abs(r.EarlyToOverallConversion));
                double convLate  = Math.Exp(-Math.Abs(r.LateToOverallConversion));
                r.PaceConversionEfficiency = 0.5 * convEarly + 0.5 * convLate;

                r.OverRaceVulnerabilityFlag =
                    (earlyEma5 > 0.75 && lateEma5 < -0.25 &&
                     r.EarlyToOverallConversion < -0.50 &&
                     (pacePressure > 0.25 || earlyCons < -0.25)) ? 1 : 0;

                r.BreakVarianceScore = earlyStd10;
                r.PaceVarianceComposite = 0.40 * earlyStd10 + 0.30 * lateStd10 + 0.30 * overallStd10;

                double depRobust = Math.Exp(-Math.Abs(r.PaceShapeDependencyScore));
                r.PaceRobustnessScore =
                      0.25 * earlyCons
                    + 0.25 * lateCons
                    + 0.20 * overallCons
                    + 0.15 * chaosResilience
                    + 0.15 * depRobust;

                r.SectionalSignatureCluster = AssignSectionalCluster(r);

                r.CompositePaceEdgeScore =
                      0.20 * r.LeadHoldScore
                    + 0.20 * r.SettleSwoopScore
                    + 0.20 * r.PaceRobustnessScore
                    + 0.15 * r.PaceConversionEfficiency
                    + 0.15 * r.PressureConversionIndex
                    + 0.10 * overallEma5;
            }
        }

        private static int AssignSectionalCluster(Runner r)
        {
            if (r.PaceRobustnessScore > 0.50 && Math.Abs(r.EarlyLateBalanceScore) < 0.20 && r.CompositePaceEdgeScore > 0.25) return 0;
            if (r.EarlyLateBalanceScore > 0.40 && r.LeadHoldScore > r.SettleSwoopScore) return 1;
            if (r.EarlyLateBalanceScore < -0.40 && r.SettleSwoopScore > r.LeadHoldScore) return 2;
            if (r.PaceVarianceComposite > 0.50 || r.PaceShapeDependencyScore > 0.75) return 3;
            if (r.CompositePaceEdgeScore < -0.25 && r.PaceRobustnessScore < 0.00) return 4;
            return 5;
        }

        private static double Nz(double value) => (double.IsNaN(value) || double.IsInfinity(value)) ? 0.0 : value;
        private static double Clamp(double x, double lo, double hi) => x < lo ? lo : (x > hi ? hi : x);
        private static double SafeLog(double x) => Math.Log(Math.Max(x, 1e-9));
    }
}
