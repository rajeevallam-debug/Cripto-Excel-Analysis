Attribute VB_Name = "modTimeVisibility"
Option Explicit

' ---------------------------------------------------------
' Task 1: Time-based chart visibility
' Chart shows 9:00 AM - 4:59 PM, hidden otherwise.
' ---------------------------------------------------------

Public NextRun As Date
Public TestHour As Long          ' -1 = use the real clock

Private Const SHEET_NAME As String = "Dashboard"
Private Const CHART_NAME As String = "Top10Chart"
Private Const MSG_CELL As String = "F3"
Private Const MSG_TEXT As String = "Please open in working hours (9 am to 5 pm)."

' Returns the real hour, or the test hour when testing
Private Function CurrentHour() As Long
    If TestHour >= 0 Then
        CurrentHour = TestHour
    Else
        CurrentHour = Hour(Now)
    End If
End Function

' Main macro: shows or hides the chart and refreshes the dashboard
Public Sub UpdateDashboard()
    Dim ws As Worksheet
    Dim co As ChartObject

    Set ws = ThisWorkbook.Worksheets(SHEET_NAME)
    Set co = ws.ChartObjects(CHART_NAME)

    If CurrentHour() >= 9 And CurrentHour() < 17 Then
        On Error Resume Next
        ThisWorkbook.RefreshAll          ' skipped if there are no data connections
        On Error GoTo 0
        Application.Calculate
        ws.Range(MSG_CELL).Value = ""
        co.Visible = True
    Else
        co.Visible = False
        ws.Range(MSG_CELL).Value = MSG_TEXT
    End If

    ScheduleNext
End Sub

' Re-checks every minute while the file is open
Public Sub ScheduleNext()
    NextRun = Now + TimeSerial(0, 1, 0)
    Application.OnTime NextRun, "UpdateDashboard"
End Sub

' Cancels the timer (called when the workbook closes)
Public Sub StopTimer()
    On Error Resume Next
    Application.OnTime NextRun, "UpdateDashboard", , False
End Sub

' ---------- Test macros ----------
Public Sub TestOutsideHours()
    TestHour = 20
    UpdateDashboard
End Sub

Public Sub TestInsideHours()
    TestHour = 11
    UpdateDashboard
End Sub

Public Sub UseRealClock()
    TestHour = -1
    UpdateDashboard
End Sub

' ---------- Helpers ----------
Public Sub ListCharts()
    Dim co As ChartObject
    Dim msg As String
    For Each co In ThisWorkbook.Worksheets(SHEET_NAME).ChartObjects
        msg = msg & co.Name & vbCrLf
    Next co
    MsgBox "Charts on " & SHEET_NAME & ":" & vbCrLf & msg
End Sub

Public Sub RenameChart()
    ThisWorkbook.Worksheets(SHEET_NAME).ChartObjects(1).Name = CHART_NAME
End Sub
