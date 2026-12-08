#pragma once

#include "CoreMinimal.h"
#include "UObject/SoftObjectPath.h"
#include "AkUGCPackageManifest.generated.h"

USTRUCT(BlueprintType)
struct AKUGCMANIFEST_API FAkUGCPackageManifest
{
    GENERATED_BODY()

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "UGC")
    FGuid PackageId;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "UGC")
    FString Version = TEXT("0.1.0");

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "UGC", meta = (ClampMin = "1"))
    int32 SchemaVersion = 1;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "UGC")
    FSoftObjectPath EntryWorld;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "UGC")
    TArray<FName> RequestedCapabilities;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "UGC", meta = (ClampMin = "1"))
    int32 MaxPlayers = 4;

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "UGC")
    FName NetworkMode = TEXT("DedicatedServer");

    UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "UGC", meta = (ClampMin = "0"))
    int64 MaxDownloadBytes = 0;
};
