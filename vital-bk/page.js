"use strict";

new Chart("timeplot", {
  type: "line",
  data: {
    labels: dates,
    datasets: [{ 
      data: num_people,
      borderColor: "red",
      fill: false
    }]
  },
  options: {
    legend: {display: false}
  }
});
