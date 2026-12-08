using UnrealBuildTool;

public class AkGameStudioEditorTarget : TargetRules
{
    public AkGameStudioEditorTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.V7;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
        ExtraModuleNames.Add("AkGameStudio");
    }
}
