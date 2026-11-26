using System.Reflection;
using UnityEngine;

namespace KSPCurriculum
{
    /// <summary>
    /// Runs once when KSP reaches the main menu. For now it only proves the mod
    /// loaded (build -> deploy -> load pipeline check). Curriculum setup will
    /// start from here.
    /// </summary>
    [KSPAddon(KSPAddon.Startup.MainMenu, once: true)]
    public class CurriculumBootstrap : MonoBehaviour
    {
        private void Start()
        {
            var version = Assembly.GetExecutingAssembly().GetName().Version;
            Log.Info($"loaded v{version} on KSP {Versioning.GetVersionString()}");
        }
    }
}
