using UnrealBuildTool;

public class AkUGCValidation : ModuleRules
{
    public AkUGCValidation(ReadOnlyTargetRules Target) : base(Target)
    {
        PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
        PublicDependencyModuleNames.AddRange(new[]
        {
            "Core",
            "CoreUObject",
            "AkCore",
            "AkUGCManifest"
        });
        PrivateDependencyModuleNames.AddRange(new[] { "Engine", "AssetRegistry", "Projects" });
    }
}
