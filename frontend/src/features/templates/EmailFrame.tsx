import { useState } from "react";

type Props = { html: string; width: number | string; title: string; testId: string; fixedHeight?: number };

// Real renderer output in a sandbox: no scripts can run, same-origin only so we can measure height.
export function EmailFrame({ html, width, title, testId, fixedHeight }: Props) {
  const [height, setHeight] = useState(fixedHeight ?? 800);

  function onLoad(event: React.SyntheticEvent<HTMLIFrameElement>) {
    const doc = event.currentTarget.contentDocument;
    if (doc && fixedHeight === undefined) setHeight(doc.documentElement.scrollHeight);
  }

  return (
    <iframe
      title={title}
      data-testid={testId}
      srcDoc={html}
      sandbox="allow-same-origin"
      onLoad={onLoad}
      style={{ width, height, border: 0, display: "block" }}
    />
  );
}
