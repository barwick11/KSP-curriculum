using UnityEngine;

namespace KSPCurriculum
{
    /// <summary>
    /// One place for log output. Every line starts with the same tag so
    /// `python execution/ksp_log.py` can pull our lines out of KSP.log.
    /// </summary>
    internal static class Log
    {
        public const string Tag = "[KSPCurriculum]";

        public static void Info(string message) => Debug.Log($"{Tag} {message}");
        public static void Warn(string message) => Debug.LogWarning($"{Tag} {message}");
        public static void Error(string message) => Debug.LogError($"{Tag} {message}");
    }
}
