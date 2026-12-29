import http from 'k6/http';
import { check } from 'k6';
export const options = { scenarios: { users: {
  executor: 'per-vu-iterations', vus: 50, iterations: 1 } } };

export default function () {
  const res = http.post('http://host.docker.internal:8000/api/generate', null, {
    headers: { Authorization: 'Bearer change-me-alice',
               'Idempotency-Key': `${Date.now()}-${__VU}` } });
  check(res, { 'job accepted': (r) => r.status === 202 });
}