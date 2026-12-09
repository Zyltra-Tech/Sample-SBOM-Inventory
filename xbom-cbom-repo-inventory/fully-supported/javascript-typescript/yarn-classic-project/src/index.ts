// src/index.ts
import axios from 'axios';
import chalk from 'chalk';
import dayjs from 'dayjs';
import _ from 'lodash';

export interface ReportItem {
  id: string;
  name: string;
  timestamp: string;
}

export async function fetchReport(endpoint: string): Promise<ReportItem[]> {
  const response = await axios.get(endpoint);
  const data = response.data;
  return _.map(data, (item: any) => ({
    id: item.id,
    name: _.capitalize(item.name),
    timestamp: dayjs().format('YYYY-MM-DD HH:mm:ss'),
  }));
}

console.log(chalk.green('Yarn Classic sample app loaded'));
