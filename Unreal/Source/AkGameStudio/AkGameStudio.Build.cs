using UnrealBuildTool;

public class AkGameStudio : ModuleRules
{
    public AkGameStudio(ReadOnlyTargetRules Target) : base(Target)
    {
        PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

        PublicDependencyModuleNames.AddRange(new[]
        {
            "Core",
            "CoreUObject",
            "Engine",
            "InputCore",
            "EnhancedInput",
            "AkCore",
            "AkUGCRuntime",
            "AkOnline",
            "AkPlatform"
        });

        if (Target.Platform == UnrealTargetPlatform.Win64 && Target.Type != TargetType.Server)
        {
            PrivateDependencyModuleNames.Add("AkCreator");
        }
    }
}
