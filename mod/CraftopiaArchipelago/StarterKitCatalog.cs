using System;
using System.Collections.Generic;
namespace CraftopiaArchipelago {
 public sealed class StarterKitItem {
  public readonly int ItemId,Amount; public readonly string Name;
  public StarterKitItem(int id,int amount,string name){ItemId=id;Amount=amount;Name=name;}
 }
 public static class StarterKitCatalog {
  public static readonly int[] Materials={699,700,701,702,703,683,746,695};
  public static bool IsMaterial(int id)=>Array.IndexOf(Materials,id)>=0;
  public static StarterKitItem[] Supplies(Dictionary<string,object> session){
   if(!session.TryGetValue("material_protocol",out var version)||!(version is long v)||v!=1||
      !session.TryGetValue("supply_items",out var raw)||!(raw is List<object> ids)||ids.Count>Materials.Length)
    return Array.Empty<StarterKitItem>();
   var result=new List<StarterKitItem>();var seen=new HashSet<int>();
   foreach(var entry in ids){
    if(!(entry is long id)||id<0||id>int.MaxValue||!IsMaterial((int)id)||!seen.Add((int)id))
     return Array.Empty<StarterKitItem>();
    result.Add(new StarterKitItem((int)id,3,"crafting materials"));
   }
   return result.ToArray();
  }
  public const long SkillPointReceipt=9000000000000000L;
  public static StarterKitItem[] Items(string choice) {
   switch(choice){
    case "Sword":return new[]{new StarterKitItem(44,1,"Stone One-Handed Sword")};
    case "Bow":return new[]{new StarterKitItem(92,1,"Branch Bow"),new StarterKitItem(181,30,"Branch Arrows")};
    case "Shield":return new[]{new StarterKitItem(116,1,"Wooden Shield")};
    case "Lance":return new[]{new StarterKitItem(1914,1,"Pitchfork")};
    case "SwordTwoHand":return new[]{new StarterKitItem(1702,1,"Zweihander")};
    case "Katana":return new[]{new StarterKitItem(6430,1,"Bokken")};
    case "MagicStaff":return new[]{new StarterKitItem(6392,1,"Crutch")};
    case "all_basic":var all=new List<StarterKitItem>();foreach(var c in new[]{"Sword","Bow","Shield","Lance","SwordTwoHand","Katana","MagicStaff"})all.AddRange(Items(c));return all.ToArray();
    default:return Array.Empty<StarterKitItem>();
   }
  }
 }
}
