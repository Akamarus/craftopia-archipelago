using System;
using CraftopiaArchipelago;
class Program {
 static void Main() {
  int writes=0;
  Func<bool> record=()=>{writes++;return true;};
  if(ChallengeReplacement.Decide(false,false,false,record)!=ChallengeAction.Vanilla || writes!=0)throw new Exception("unselected");
  if(ChallengeReplacement.Decide(true,false,false,record)!=ChallengeAction.Wait || writes!=0)throw new Exception("not ready");
  if(ChallengeReplacement.Decide(true,true,false,()=>false)!=ChallengeAction.Wait)throw new Exception("journal failure");
  if(ChallengeReplacement.Decide(true,true,false,record)!=ChallengeAction.Replace || writes!=1)throw new Exception("first win");
  if(ChallengeReplacement.Decide(true,true,true,record)!=ChallengeAction.Replace || writes!=1)throw new Exception("duplicate");
  Console.WriteLine("5 challenge replacement cases passed");
 }
}
