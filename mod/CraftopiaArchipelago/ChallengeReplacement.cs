using System;
namespace CraftopiaArchipelago {
 public enum ChallengeAction { Vanilla, Wait, Replace }
 public static class ChallengeReplacement {
  public static ChallengeAction Decide(bool selected,bool ready,bool recorded,Func<bool> persist) {
   if(!selected)return ChallengeAction.Vanilla;
   if(!ready)return ChallengeAction.Wait;
   return recorded || persist() ? ChallengeAction.Replace : ChallengeAction.Wait;
  }
 }
}
