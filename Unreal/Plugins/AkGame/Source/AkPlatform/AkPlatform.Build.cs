using UnrealBuildTool;

public class AkPlatform : ModuleRules
{
    public AkPlatform(ReadOnlyTargetRules Target) : base(Target)
    {
        PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
        PublicDependencyModuleNames.AddRange(new[]
        {
            "Core",
            "CoreUObject",
            "Engine",
            "AkCore"
        });
        PrivateDependencyModuleNames.AddRange(new[] { "ApplicationCore", "RHI" });
    }
}
