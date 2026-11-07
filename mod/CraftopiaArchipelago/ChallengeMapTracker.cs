using System;
using System.Collections.Generic;
using System.IO;
using System.Reflection;
namespace CraftopiaArchipelago {
 internal static class ChallengeMapTracker {
  internal static readonly OrbMapState State=new OrbMapState(5000,5999);
  static Dictionary<int,OrbMarker> coordinates;
  internal static void Bind(Dictionary<string,object> m) {
   try {
    if(m==null || MiniJson.GetString(m,"milestone_catalog")!=MilestoneSession.ChallengeCatalog){State.Clear();return;}
    if(coordinates==null){
     coordinates=new Dictionary<int,OrbMarker>();
     using(var stream=Assembly.GetExecutingAssembly().GetManifestResourceStream(MilestoneSession.ChallengeCatalog+".json"))
     using(var reader=new StreamReader(stream)){
      var json=MiniJson.ParseObject(reader.ReadToEnd());
      foreach(Dictionary<string,object> row in (List<object>)json["locations"]){
       if((string)row["family"]!="challenge")continue;
       var p=(Dictionary<string,object>)row["position"];int id=checked((int)(long)row["source_id"]);
       coordinates.Add(id,new OrbMarker(id,(long)row["ap_location_id"],Convert.ToSingle(p["x"]),Convert.ToSingle(p["y"]),Convert.ToSingle(p["z"]),(string)row["ap_location_name"]));
      }
     }
    }
    var rows=new List<OrbMarker>();
    foreach(var pair in coordinates)if(MilestoneSession.Selected(MilestoneSession.Key("challenge",pair.Key,0)))rows.Add(pair.Value);
    State.ApplySession(OrbMapTracker.Identity(m),rows);Plugin.Bridge?.RestoreChallengeMapPending();
   }catch(Exception e){State.Clear();Plugin.Log?.LogWarning("[AP] Challenge map unavailable: "+e.GetType().Name);}
  }
  internal static void Snapshot(Dictionary<string,object> m){
   if(MiniJson.GetLong(m,"challenge_map_protocol")!=1)return;
   string identity=OrbMapTracker.Identity(m);State.ApplyCompleted(identity,MiniJson.GetLongList(m,"checked"));
   foreach(long id in MiniJson.GetLongList(m,"completed"))if(id>=int.MinValue&&id<=int.MaxValue)State.MarkCollected(identity,(int)id);
  }
 }
}
