using UnrealBuildTool;

public class AkUGCRuntime : ModuleRules
{
    public AkUGCRuntime(ReadOnlyTargetRules Target) : base(Target)
    {
        PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
        PublicDependencyModuleNames.AddRange(new[]
        {
            "Core",
            "CoreUObject",
            "Engine",
            "AkCore",
            "AkUGCManifest"
        });
        PrivateDependencyModuleNames.AddRange(new[]
        {
            "GameplayAbilities",
            "GameplayTags",
            "GameplayTasks",
            "GameFeatures"
        });
    }
}
