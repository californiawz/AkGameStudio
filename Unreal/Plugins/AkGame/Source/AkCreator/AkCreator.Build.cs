using UnrealBuildTool;

public class AkCreator : ModuleRules
{
    public AkCreator(ReadOnlyTargetRules Target) : base(Target)
    {
        PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
        PublicDependencyModuleNames.AddRange(new[]
        {
            "Core",
            "CoreUObject",
            "Engine",
            "AkCore",
            "AkUGCManifest",
            "AkUGCRuntime",
            "AkUGCValidation"
        });
        PrivateDependencyModuleNames.AddRange(new[]
        {
            "EnhancedInput",
            "UMG",
            "Slate",
            "SlateCore"
        });
    }
}
