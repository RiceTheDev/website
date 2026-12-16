const Webamp = window.Webamp;
const isMobile = window.matchMedia("(max-width: 768px)").matches;

const windowLayout = {
    main: {
        position: { top: 0, left: 0 }
    }
};

if (!isMobile) {
    windowLayout.playlist = {
        position: { top: 116, left: 0 }
    };
}

const webamp = new Webamp({
    initialTracks: [
        {
            metaData: {
                artist: "Webinar",
                title: "Euphoria"
            },
            url: "/assets/music/euphoria.m4a",
        },
        {
            metaData: {
                artist: "Webinar",
                title: "Sunburst"
            },

            url: "/assets/music/sunburst.m4a",
        },
        {
            metaData: {
                artist: "Webinar",
                title: "URL"
            },
            url: "/assets/music/url.m4a",
        }
    ],
    // availableSkins: [
    //     { url: "/assets/skins/Frutiger-Aero.wsz", name: "Weezer Amp" },
    // ]
    initialSkin: {
        url: "/assets/skins/Bento_Classified.wsz"
    },

    windowLayout: windowLayout
});

const container = document.getElementById("webamp-container");

webamp.renderWhenReady(container).then(() => {
    console.log("Webamp mounted:", container);

    if (isMobile) {
        webamp.store.dispatch({
            type: "CLOSE_WINDOW",
            windowId: "equalizer"
        });
    }

    const startAutoplay = () => {
        webamp.play();
        webamp.setVolume(20);

        document.removeEventListener("click", startAutoplay);
        document.removeEventListener("keydown", startAutoplay);
    };

    document.addEventListener("click", startAutoplay);
    document.addEventListener("keydown", startAutoplay);

}).catch(console.error);