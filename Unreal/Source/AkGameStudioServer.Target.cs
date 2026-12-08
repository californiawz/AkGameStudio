using UnrealBuildTool;

public class AkGameStudioServerTarget : TargetRules
{
    public AkGameStudioServerTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Server;
        DefaultBuildSettings = BuildSettingsVersion.V7;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
        GlobalDefinitions.Add("AK_DEDICATED_SERVER=1");
        ExtraModuleNames.Add("AkGameStudio");
    }
}
