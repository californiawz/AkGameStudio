#pragma once

#include "CoreMinimal.h"
#include "AkUGCValidationResult.generated.h"

UENUM(BlueprintType)
enum class EAkUGCValidationVerdict : uint8
{
    Pass,
    Fail,
    Escalate
};

USTRUCT(BlueprintType)
struct AKUGCVALIDATION_API FAkUGCValidationResult
{
    GENERATED_BODY()

    UPROPERTY(BlueprintReadOnly, Category = "UGC Validation")
    EAkUGCValidationVerdict Verdict = EAkUGCValidationVerdict::Fail;

    UPROPERTY(BlueprintReadOnly, Category = "UGC Validation")
    TArray<FString> Errors;

    UPROPERTY(BlueprintReadOnly, Category = "UGC Validation")
    TArray<FString> Warnings;
};
