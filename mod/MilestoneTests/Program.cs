using System;
class Program {
 static void Main() {
  var era=new CraftopiaArchipelago.EraProgress();
  var msg=new System.Collections.Generic.Dictionary<string,object>();
  if(!era.Bind(msg,1) || era.Advance(0) || era.Complete(0)) throw new Exception("Legacy age mode");
  msg["era_protocol"]=1L;
  for(long target=1;target<=5;target++) {
   msg["era_target"]=target;
   for(long received=0;received<=target;received++) {
    msg["era_level"]=received;
    if(!era.Bind(msg,2) || era.Advance(-1))throw new Exception("Era schema");
    for(int age=0;age<=5;age++) {
     if(era.Advance(age)!=(age<received) || era.Complete(age)!=(received==target && age==target))
      throw new Exception("Era replay or completion error");
    }
   }
  }
  msg["era_level"]=6L;
  if(era.Bind(msg,2) || era.Bind(msg,1) || era.Advance(0))throw new Exception("Invalid age accepted");
  Console.WriteLine("Progressive era replay and bounds passed");
  var towerType=typeof(Program).Assembly.GetType("CraftopiaArchipelago.TowerIdentity");
  if(towerType==null)throw new Exception("Missing stable tower identity");
  var match=towerType.GetMethod("Matches");
  foreach(var c in new[]{new[]{3806d,-2179.257,137.47,-989.8522,1},new[]{3807d,-2179.257,137.47,-989.8522,0},new[]{3806d,-2178,137.47,-989.8522,0},new[]{3806d,double.NaN,137.47,-989.8522,0}}) {
   bool result=(bool)match.Invoke(null,new object[]{3806,-2179.257,137.47,-989.8522,(int)c[0],c[1],c[2],c[3]});
   if(result!=(c[4]==1))throw new Exception("Invalid tower identity match");
  }
  Console.WriteLine("Tower identity: 4 assertions passed");
  var type=typeof(Program).Assembly.GetType("CraftopiaArchipelago.MilestoneDecision");
  if(type==null) throw new Exception("Missing milestone decision");
  var m=type.GetMethod("Accept"); int count=0;
  foreach(var family in new[]{"tower","age","dungeon","category"}) {
   foreach(bool success in new[]{false,true}) foreach(bool loading in new[]{false,true}) foreach(bool same in new[]{false,true}) {
    var result=(bool)m.Invoke(null,new object[]{family,0,1,success,loading,same});
    if(result!=(success&&!loading&&same)) throw new Exception("Invalid acceptance "+family);
    count++;
   }
   foreach(var pair in new[]{new[]{1,1},new[]{1,0},new[]{0,2},new[]{-1,0}}) {
    if((bool)m.Invoke(null,new object[]{family,pair[0],pair[1],true,false,true})) throw new Exception("Invalid transition");count++;
   }
  }
  if((bool)m.Invoke(null,new object[]{"unknown",0,1,true,false,true})) throw new Exception("Unknown family accepted");
  Console.WriteLine("MilestoneTests: "+(count+1)+" transition assertions passed");
  var baseline=typeof(Program).Assembly.GetType("CraftopiaArchipelago.MilestoneBaseline");
  if(baseline==null)throw new Exception("Missing baseline guard");
  var check=baseline.GetMethod("Accept");
  foreach(var value in new int?[]{null,-1,0,1,3}) {
   Func<string,int?> read=k=>value;
   bool accepted=(bool)check.Invoke(null,new object[]{new[]{"milestone:tower:1:1","milestone:category:2:0"},read});
   if(accepted!=(value==0))throw new Exception("Nonfresh/unknown baseline accepted");
  }
  Func<string,int?> mixed=k=>k.Contains("category")?1:0;
  if((bool)check.Invoke(null,new object[]{new[]{"milestone:tower:1:1","milestone:category:2:0"},mixed}))throw new Exception("Claimed category accepted");
  Func<string,int?> throwing=k=>throw new Exception("read");
  if((bool)check.Invoke(null,new object[]{new[]{"x"},throwing}))throw new Exception("Reader exception accepted");
  Console.WriteLine("Milestone baseline: 7 assertions passed");
  var world = new object();
  var snapshot = new CraftopiaArchipelago.FreshWorldBaseline(world, 123, 5, 7);
  if(!snapshot.Matches(world,123,5,7,0,true))throw new Exception("Fresh matching world rejected");
  if(snapshot.Matches(new object(),123,5,7,0,true) || snapshot.Matches(world,124,5,7,0,true) ||
     snapshot.Matches(world,123,6,7,0,true) || snapshot.Matches(world,123,5,8,0,true) ||
     snapshot.Matches(world,123,5,7,1,true) || snapshot.Matches(world,123,5,7,0,false))
      throw new Exception("Changed or completed world accepted");
  Console.WriteLine("Fresh world confirmation: 7 assertions passed");
 }
}
