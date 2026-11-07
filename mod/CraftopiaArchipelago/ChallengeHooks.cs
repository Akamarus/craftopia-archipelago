using System;
using System.Collections.Generic;
using System.IO;
using System.Reflection;
using HarmonyLib;
using Oc.Item;
using Oc.Item.UI;
namespace CraftopiaArchipelago {
 internal static class ChallengeHooks {
  internal static bool Installed {get;private set;}
  static bool requested;
  static string identity;
  static readonly HashSet<int> selectedIds=new HashSet<int>();
  static readonly Dictionary<int,UnityEngine.Vector3> positions=new Dictionary<int,UnityEngine.Vector3>();
  static readonly HashSet<int> recorded=new HashSet<int>();
  [ThreadStatic] static bool replacing;
  static string BindingPath(int character)=>Path.Combine(UserStorage.Root,"craftopia-challenge-character-"+character+".bound");
  internal static bool HasCharacterBinding(int character)=>character!=0 && SoulOrbCharacterBinding.RequiresSession(BindingPath(character));
  internal static bool MatchesCharacterBinding(int character)=>character!=0 && requested && SoulOrbCharacterBinding.Matches(BindingPath(character),identity);
  internal static bool MarkCharacter(int character)=>character!=0 && requested && SoulOrbCharacterBinding.Mark(BindingPath(character),identity);
  internal static void Bind(Dictionary<string,object> m) {
   requested=m!=null && MiniJson.GetString(m,"milestone_catalog")==MilestoneSession.ChallengeCatalog && MiniJson.GetLong(m,"slate_protocol")==1;
   selectedIds.Clear();
   if(requested && m.TryGetValue("milestone_locations",out var mapping) && mapping is Dictionary<string,object> locations)
    foreach(var k in locations.Keys) {var parts=k.Split(':');if(parts.Length==4 && parts[1]=="challenge" && int.TryParse(parts[2],out var id))selectedIds.Add(id);}
   var ids=new List<int>(selectedIds);ids.Sort();
   string next=requested ? MiniJson.Stringify(new Dictionary<string,object>{{"seed",MiniJson.GetString(m,"seed_name")},{"slot",MiniJson.GetString(m,"slot")},{"epoch",MiniJson.GetLong(m,"epoch")},{"challenges",ids}}) : null;
   if(identity!=next)recorded.Clear();
   identity=next;
  }
  internal static void Install(Harmony harmony) {
   using(var stream=Assembly.GetExecutingAssembly().GetManifestResourceStream(MilestoneSession.ChallengeCatalog+".json"))
   using(var reader=new StreamReader(stream)) {
    var data=MiniJson.ParseObject(reader.ReadToEnd());
    foreach(Dictionary<string,object> row in (List<object>)data["locations"]) {
     if((string)row["family"]!="challenge")continue;
     var p=(Dictionary<string,object>)row["position"];
     positions.Add((int)(long)row["source_id"],new UnityEngine.Vector3(Convert.ToSingle(p["x"]),Convert.ToSingle(p["y"]),Convert.ToSingle(p["z"])));
    }
   }
   var clear=AccessTools.Method(typeof(Oc.OcBldg_ChallengeStarter),"OnClearChallenge",new[]{typeof(int)});
   var take=AccessTools.Method(typeof(OcItemUI_InventoryMng),"TryTakeItem",new[]{typeof(OcItem),typeof(int),typeof(OcItemUI_InventoryMng.ItemTakeTrigger)});
   if(clear==null || take==null)throw new MissingMethodException("Challenge reward boundaries");
   harmony.Patch(clear,prefix:new HarmonyMethod(typeof(ChallengeHooks),nameof(Begin)),finalizer:new HarmonyMethod(typeof(ChallengeHooks),nameof(End)));
   harmony.Patch(take,prefix:new HarmonyMethod(typeof(ChallengeHooks),nameof(Take)));
   Installed=true;
  }
  static bool Begin(int __0,out bool __state) {
   __state=replacing;
   try {
    int character=Plugin.GetCharacterGuid();

    var starter=Oc.OcInstallObjMng.Inst.GetChallengeStarter(__0);
    if(starter==null || starter.ChallengeData==null)return false;
    int id=starter.ChallengeData.ID;
    if(!positions.TryGetValue(id,out var p) || UnityEngine.Vector3.Distance(p,starter.transform.position)>2f)return true;
    if(HasCharacterBinding(character) && (!Plugin.IsSessionBound() || !MatchesCharacterBinding(character))) {
     var saved=MiniJson.ParseObject(File.ReadAllText(BindingPath(character)));
     if(!(saved["challenges"] is List<object> ids))return Wait(__0);
     if(ids.Contains((long)id))return Wait(__0);
     return true;
    }
    if(!Plugin.IsSessionBound() || !requested)return true;
    bool selected=MilestoneSession.Selected(MilestoneSession.Key("challenge",id,0));
    if(!selected)return true;
    // IDs are reused in later regions: require the audited physical starter too.
    var action=ChallengeReplacement.Decide(true,MilestoneSession.SameWorld(Oc.Maps.OcWorldManager.Inst?.CurrentWorld,character,MilestoneSession.Epoch) && SlateRuntime.ReadyForChecks && MatchesCharacterBinding(character),recorded.Contains(id),()=>MilestoneSession.TryComplete("challenge",id,0));
    if(action==ChallengeAction.Wait)return Wait(__0);
    recorded.Add(id);replacing=true;Plugin.StatusDisplay?.Transition("challenge",null);return true;
   } catch {return Wait(__0);}
  }
  static bool Wait(int guid) {
   try {Oc.OcBldg_ChallengeStarter.OnFailChallenge(guid);}catch {}
   Plugin.StatusDisplay?.Transition("challenge","Challenge reward waiting for a verified Archipelago session; reconnect before retrying.");return false;}
  static bool Take(OcItem __0,int __1,OcItemUI_InventoryMng.ItemTakeTrigger __2) => !(replacing && __0!=null && __0.Id==2402 && __2==OcItemUI_InventoryMng.ItemTakeTrigger.Reward);
  static Exception End(Exception __exception,bool __state) {replacing=__state;return __exception;}
 }
}
