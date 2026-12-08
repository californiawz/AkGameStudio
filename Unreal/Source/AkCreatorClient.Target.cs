using UnrealBuildTool;

public class AkCreatorClientTarget : TargetRules
{
    public AkCreatorClientTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Client;
        DefaultBuildSettings = BuildSettingsVersion.V7;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
        GlobalDefinitions.Add("AK_CREATOR_CLIENT=1");
        ExtraModuleNames.Add("AkGameStudio");
    }
}
