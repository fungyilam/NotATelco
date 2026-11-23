import { html } from 'lit';

const meta = {
  title: 'Wave 4/Chat Bubble',
  component: 'ods-chat-bubble',
};
export default meta;

export const Example = () => html`
  <div style="display:grid;gap:8px;width:480px"><ods-chat-bubble author="Support" time="09:41">How can we help?</ods-chat-bubble><ods-chat-bubble variant="outgoing" time="09:42">I need a new SIM.</ods-chat-bubble></div>
`;
