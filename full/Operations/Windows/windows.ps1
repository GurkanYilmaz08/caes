param([ValidateSet('status','register','remove')][string]$Mode='status',[string]$ConfirmOwner='')
$ErrorActionPreference='Stop'
$root=Split-Path $PSScriptRoot
$spec=Join-Path $PSScriptRoot 'window.json'
$owner=Join-Path $PSScriptRoot 'owned.json'
$inputData=Get-Content -Raw -LiteralPath $spec | ConvertFrom-Json -DateKind String
$identity=[Security.Principal.WindowsIdentity]::GetCurrent()
if(([Security.Principal.WindowsPrincipal]::new($identity)).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)){throw 'Standard user required'}
if((Get-TimeZone).Id -ne 'Turkey Standard Time'){throw 'Istanbul local time required'}
$svc=New-Object -ComObject Schedule.Service
$svc.Connect()
$folder=$svc.GetFolder('\')
$python=(Get-Command python.exe -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
$runner=Join-Path $PSScriptRoot 'period.py'
$kinds=@('daily','weekly','monthly')
$prefix='CAES-1.4-'+$inputData.id+'-'
function Get-CaesXmlDigest($item){
 [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($item.Xml)))
}
function Get-CaesArguments($key){
 '-I -B -S "'+$runner+'" '+$key
}
if($Mode -eq 'register'){
 if($ConfirmOwner -cne $inputData.id -or (Test-Path $owner)){throw 'not approved or already registered'}
 if([datetimeoffset]::Parse($inputData.tests.daily) -le [datetimeoffset]::Now.AddSeconds(5)){throw 'test window expired'}
 if(@($folder.GetTasks(1)|Where-Object {$_.Name -like 'CAES*'}).Count){throw 'existing CAES tasks, stop'}
 foreach($p in $inputData.pins.PSObject.Properties){
  if((Get-FileHash -LiteralPath (Join-Path $root $p.Name)).Hash -ne $p.Value){throw 'source changed'}
 }
 $created=@{}
 try{
  foreach($k in $kinds){
   $name=$prefix+$k
   $def=$svc.NewTask(0)
   $def.RegistrationInfo.Description='CAES 1.4 / '+$inputData.id+' / '+$k+' / '+$inputData.end
   $def.Principal.UserId=$identity.Name
   $def.Principal.LogonType=3
   $def.Principal.RunLevel=0
   $def.Settings.WakeToRun=$false
   $def.Settings.StartWhenAvailable=($k -eq 'daily')
   $def.Settings.DisallowStartIfOnBatteries=$false
   $def.Settings.StopIfGoingOnBatteries=$false
   $def.Settings.MultipleInstances=2
   $def.Settings.ExecutionTimeLimit=if($k -eq 'daily'){'PT90S'}else{'PT120S'}
   $def.Settings.AllowDemandStart=$false
   $once=$def.Triggers.Create(1)
   $once.StartBoundary=$inputData.tests.$k
   $once.EndBoundary=[datetimeoffset]::Parse($inputData.tests.$k).AddMinutes(3).ToString('yyyy-MM-ddTHH:mm:sszzz')
   if($k -eq 'daily'){$reg=$def.Triggers.Create(2);$reg.DaysInterval=1}
   if($k -eq 'weekly'){$reg=$def.Triggers.Create(3);$reg.DaysOfWeek=2;$reg.WeeksInterval=1}
   if($k -eq 'monthly'){$reg=$def.Triggers.Create(4);$reg.DaysOfMonth=1;$reg.MonthsOfYear=4095}
   $reg.StartBoundary=$inputData.regular.$k
   $reg.EndBoundary=$inputData.end
   if($k -eq 'daily'){
    $end=$def.Triggers.Create(1)
    $end.StartBoundary=$inputData.end
    $login=$def.Triggers.Create(9)
    $login.UserId=$identity.Name
    $login.StartBoundary=$inputData.end
   }
   $action=$def.Actions.Create(0)
   $action.Path=$python
   $action.Arguments=Get-CaesArguments $k
   $action.WorkingDirectory=$root
   $task=$folder.RegisterTaskDefinition($name,$def,2,$identity.Name,$null,3)
   $created[$name]=Get-CaesXmlDigest $task
  }
  [IO.File]::WriteAllText($owner,($created|ConvertTo-Json),[Text.UTF8Encoding]::new($false))
 }catch{
  foreach($name in $created.Keys){
   if((Get-CaesXmlDigest ($folder.GetTask($name))) -eq $created[$name]){$folder.DeleteTask($name,0)}
  }
  throw
 }
}
$owned=Get-Content -LiteralPath $owner -Raw|ConvertFrom-Json
$result=foreach($k in $kinds){
 $name=$prefix+$k
 $task=$folder.GetTask($name)
 $def=$task.Definition
 $action=$def.Actions.Item(1)
 $ok=((Get-CaesXmlDigest $task) -ceq $owned.$name -and $action.Path -eq $python -and $action.Arguments -ceq (Get-CaesArguments $k) -and $def.Principal.RunLevel -eq 0 -and $def.Principal.LogonType -eq 3 -and !$def.Settings.WakeToRun -and $def.Settings.MultipleInstances -eq 2)
 if(!$ok){throw 'ownership check failed'}
 [ordered]@{task=$name;owned=$ok;enabled=$task.Enabled;state=$task.State;last=$task.LastRunTime.ToString('o');next=$task.NextRunTime.ToString('o');result=$task.LastTaskResult;triggers=$def.Triggers.Count;limit=$def.Settings.ExecutionTimeLimit;userLevel=$def.Principal.RunLevel;wake=$def.Settings.WakeToRun}
}
if($Mode -eq 'remove'){
 if($ConfirmOwner -cne $inputData.id -or ($result | Where-Object state -eq 4)){throw 'owner or state'}
 foreach($k in $kinds){
  $name=$prefix+$k
  if((Get-CaesXmlDigest ($folder.GetTask($name))) -cne $owned.$name){throw 'drift'}
  $folder.DeleteTask($name,0)
 }
 if(@($folder.GetTasks(1)|Where-Object {$_.Name -like "$prefix*"}).Count){throw 'not removed'}
 'REMOVED'
}else{$result|ConvertTo-Json -Depth 4}
