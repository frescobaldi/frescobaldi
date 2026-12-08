=== General Preferences ===

Under *General* preferences, you can configure the main settings for the application.


== Language and Style ==

*Language* allows you to change the language of Frescobaldi's user interface. You can choose the operating system default, no translation, or another language from the dropdown list.

Under *Style*, you can choose any Qt style installed on your computer. Qt styles change the appearance of some interface components.

By default, Frescobaldi uses its own set of symbolic icons designed to work well with both light and dark themes. Uncheck "Use Symbolic Icons" if you prefer the classic colored Tango icons.


== Sessions and Files ==

In the *New document* tab, you can choose what happens when you create a new document: leave it empty (the default), insert the current LilyPond version, or use one of your custom templates.

In the *Saving* tab, you can configure saving behavior, such as remembering cursor position and bookmarks, formatting the document, or keeping a backup copy (with a `~` appended to the filename). You can also set a default folder for your LilyPond files.

In the *Sessions* tab, you can choose which session to load when Frescobaldi starts without a file argument: an empty document, the last used session, or a specific session. Note that automatic session restoration works only if you create a session and enable automatic file addition on save. See also {sessions}.


== Experimental Features ==

Under *Experimental Features*, you can enable features that are still under development and may be incomplete or unstable. See {experimental}.

#VARS
sessions help sessions
experimental help experimental_features
