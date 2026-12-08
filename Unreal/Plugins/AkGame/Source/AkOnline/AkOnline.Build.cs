using UnrealBuildTool;

public class AkOnline : ModuleRules
{
    public AkOnline(ReadOnlyTargetRules Target) : base(Target)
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
            "HTTP",
            "Json",
            "JsonUtilities",
            "Networking",
            "Sockets"
        });
    }
}
