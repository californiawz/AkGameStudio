using UnrealBuildTool;

public class AkGameStudioClientTarget : TargetRules
{
    public AkGameStudioClientTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Client;
        DefaultBuildSettings = BuildSettingsVersion.V7;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
        ExtraModuleNames.Add("AkGameStudio");
    }
}
