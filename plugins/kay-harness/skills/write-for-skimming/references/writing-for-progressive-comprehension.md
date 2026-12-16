# Writing for progressive comprehension

Imagine a colleague skims your design note, sees “Imports are now automatic” and uploads a file. Three rows fail validation. Your colleague corrects them and uploads the whole file again, duplicating 97 records. You explained how to retry on page four.

What would your colleague have needed to see on page one?

S. Keshav advises authors to expect that many readers will make only one pass. A concise, comprehensive abstract and coherent headings give those readers a chance to understand the work. A single well-chosen figure can also convey the central idea. ([Keshav, §2.1](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf))

Here’s how to apply that advice to the design note.

## Put the consequence in the title and opening

“Import improvements” tells readers the subject. **“Imports save valid rows and leave rejected rows for you to correct”** tells them what will happen to their data.

Use the opening to answer the question the title raises. What should someone do when only part of a file goes through?

> Keep the original file until every row is accounted for. The importer saves valid rows immediately and returns a file containing the rejected rows and a reason for each rejection. Correct and resubmit only those rows. Uploading the whole file again will duplicate the rows already saved.

A reader who stops here can handle a partial import. A reader responsible for maintaining the importer will need more detail.

## Make the headings useful on their own

Read just the headings in order. Can you follow a file through the process? Can you find the part you’d need if something went wrong?

| Original heading | Revised heading                                          |
| ---------------- | -------------------------------------------------------- |
| Validation       | Which rows the importer rejects                          |
| Processing       | When valid rows become permanent                         |
| Error handling   | How to correct and retry rejected rows                   |
| Limitations      | Why uploading the original file twice creates duplicates |

Under each heading, give the details a reader would need to check the claim or carry out the action. Under “How to correct and retry rejected rows,” show one rejected row, the reason it failed and the corrected row ready for upload.

## Test what survives a quick read

If the split between saved and rejected rows is hard to picture, show both outcomes in one figure. Put the retry instruction on the branch it belongs to.

```text
100 rows uploaded
├── 97 rows saved
└──  3 rows rejected ──► Correct and resubmit these 3 rows
```

Give someone the title, opening, headings, figure and conclusion. Hide the body and ask, “You uploaded 100 rows and three failed. What do you upload next?”

If they say “all 100,” find the first place the summary led them astray. Revise that passage and try again. When they say “the three corrected rows, because the other 97 are already saved,” the short version has done its job.

## References

- S. Keshav. [How to Read a Paper](https://svr-sk818-web.cl.cam.ac.uk/keshav/papers/07/paper-reading.pdf). February 17, 2016 revision.
