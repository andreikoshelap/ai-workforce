param($n,$pages)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$sf=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
$pdf=[Windows.Data.Pdf.PdfDocument,Windows.Data.Pdf,ContentType=WindowsRuntime]
function Await-Result($op,$t){
$method=[System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {$_.Name -eq 'AsTask' -and $_.IsGenericMethod -and $_.GetParameters().Count -eq 1 -and $_.GetGenericArguments().Count -eq 1} | Select-Object -First 1
$method.MakeGenericMethod($t).Invoke($null,@($op)).GetAwaiter().GetResult()
}
$f=Await-Result ($sf::GetFileFromPathAsync((Resolve-Path "runs/japan-2026-001/08-targeted-discovery-i001-a002/sources/R$n.bin").Path)) $sf
$doc=Await-Result ($pdf::LoadFromFileAsync($f)) $pdf
$doc.PageCount
foreach($k in $pages.Split(',')){
$page=$doc.GetPage([int]$k-1)
$s=New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
$action=[System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {$_.Name -eq 'AsTask' -and !$_.IsGenericMethod -and $_.GetParameters().Count -eq 1} | Select-Object -First 1
$action.Invoke($null,@($page.RenderToStreamAsync($s))).GetAwaiter().GetResult()
$s.Seek(0)
$out=[IO.File]::Open("$PSScriptRoot\r$n-$k.png",'CreateNew')
[System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($s).CopyTo($out)
$out.Close()
$page.Dispose()
}
