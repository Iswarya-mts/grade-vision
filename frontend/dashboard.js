async function loadDashboard() {
  const overviewResponse = await fetch("/api/overview");
  if (!overviewResponse.ok) throw new Error("Unable to load dashboard data");
  const overview = await overviewResponse.json();

  document.querySelector("#totalStudents").textContent = overview.total_students;
  document.querySelector("#averageGrade").textContent = overview.average_final_grade;
  document.querySelector("#highestGrade").textContent = overview.highest_final_grade;
  document.querySelector("#lowestGrade").textContent = overview.lowest_final_grade;

  document.querySelector("#gradesChart").src = overview.charts.grades;
  document.querySelector("#gradeDistributionChart").src = overview.charts.grade_distribution;
  document.querySelector("#genderChart").src = overview.charts.gender;
  document.querySelector("#studyTimeChart").src = overview.charts.study_time;
  document.querySelector("#absencesChart").src = overview.charts.absences;
  document.querySelector("#familySupportChart").src = overview.charts.family_support;

  const insightList = document.querySelector("#insightsList");
  overview.insights.forEach((insight) => {
    const item = document.createElement("li");
    item.textContent = insight;
    insightList.appendChild(item);
  });

  const studentResponse = await fetch("/api/students");
  if (!studentResponse.ok) throw new Error("Unable to load student records");
  const students = await studentResponse.json();
  const rows = document.querySelector("#studentRows");
  students.forEach((student) => {
    const row = document.createElement("tr");
    ["student_id", "sex", "age", "studytime", "failures", "famsup", "internet", "absences", "G1", "G2", "G3"]
      .forEach((column) => {
        const cell = document.createElement("td");
        cell.textContent = student[column];
        row.appendChild(cell);
      });
    rows.appendChild(row);
  });
}

loadDashboard().catch((error) => {
  document.querySelector("main").insertAdjacentHTML(
    "beforebegin",
    `<p style="margin:16px 5vw;color:#b91c1c">${error.message}</p>`
  );
});
