# 在长桥中间放一面镜子

**研究推导，待复核。** 沿用[按指数率调温](inversion.md)的自由 XY。记 $m=m(\beta)$、$\xi=1/m$、$H_n=\sum_{x\in\Pi_n}G_\beta(x)$、$a=\lim e^{mn}H_n$、$g(r)=G_\beta(re_t)$。以下 $\beta<\beta_\chi$ 充分接近临界。令
$$
 D=\limsup_{k,l\to\infty}
       \frac{\sum_{u\in\Pi_{-k},v\in\Pi_l} C_\beta(2o-u-v)}
                 {H_k H_l},
 \qquad
 Y(h)=1+\sum_{1\le k\le h} k g(k).
$$
上极限要求 $\min(k,l)\to\infty$，$o$ 为原点。由[整层二荷界](plane.md)及其中的一访，
$$
             1/a\le D\lesssim (\beta_\chi-\beta)^\delta .
$$

## 原子权重与同层和

有
$$
 \boxed{\begin{aligned}
 1&\lesssim a\left[mY(h)+D\sum_{k>h}g(2k)\right]
                    &&(h\ge1),\\
 a H_0&\gtrsim \xi,\qquad \chi H_0\gtrsim \xi^2 .
 \end{aligned}}                                                     \tag{1}
$$
取 $h\to\infty$ 得第二行，因为同层方壳和位置夹逼给 $H_0\asymp Y(\infty)$，而 $a\le\chi\tanh(m/2)$。第二行及其下述直接推论都不需要二荷幂降。

证明用[折叠首次停止](../../../ising-to-o-n/work/large-charge/foldcharge.md#普通有向流与停止点)，但只用一面镜子，端点之一求和。给定 $n>h+1$，从 $o$ 到 $b\in\Pi_{2n}$ 的普通开迹，按 $\Pi_n$ 的两份独立折叠参数逐次尝试停止。停止点为 $y\in\Pi_{n-d}$，深度 $d\ge0$。所有开迹必停。记 $\vartheta$ 为该面反射。

* $0\le d\le h$ 时，首次停止质量至多
  $$
  \beta g(2d)G_\beta(y-b)
       \sum_{x\sim y,\ x_t<n}
             [G_\beta(x)-G_\beta(\vartheta x)] .
  $$
  用[浅层入步分解](../../../ising-to-o-n/work/large-charge/foldcharge.md#浅层用差分)，系数已包括两份抽样。对 $b$ 和该层 $y$ 求和，对应入步点的深度 $j=n-x_t$ 在 $d-1,d,d+1$ 中，至多六重，且 $j\ge1$。于是系数 $\beta g(2d)$ 后面的和由
  $$
      6H_{n+d}\sum_{\substack{|j-d|\le1\\ j\ge1}}
                          (H_{n-j}-H_{n+j})
  $$
  上盖。
* $d>h$ 时丢掉先前成功的条件。[深层的一访](../../../ising-to-o-n/work/large-charge/foldcharge.md#深层用荷二)给停止质量至多
  $4g(2d)C_\beta(2y-o-b)$，包含 $y=o$。对 $b,y$ 求和并平移 $-y$，即
  $$
    4g(2d)\sum_{u\in\Pi_{d-n},v\in\Pi_{n+d}} C_\beta(2o-u-v).
  $$

这两条上盖可先在关于 $\Pi_n$ 反射的同一有限盒上作三次独立实验。固定 $n$ 送盒边至无穷前，浅层每项可去掉负项并用全格两个 $G_\beta$ 支配，深层用 $C_\beta(2y-o-b)\le G_\beta(y)G_\beta(y-b)$ 支配。即使全格求和也有限，故能逐项取极限。

两部分加总后除以 $H_{2n}$，左边为一。先固定 $\beta,h$ 令 $n\to\infty$。每个浅层的差分项满足
$$
 \frac{H_{n+d}(H_{n-j}-H_{n+j})}{H_{2n}}
    \longrightarrow a e^{-md}(e^{mj}-e^{-mj})\le C a m(d+1).
$$
每个固定深层的二荷和除以 $H_{2n}$ 上极限至多 $aD$。交换无穷和可用
$$
     \frac{H_{d-n}H_{n+d}}{H_{2n}}\le H_0^2/a
$$
及 $\sum g(2d)<\infty$，只要求此处固定温度。得 (1)。

## 整个指数长度上的推论

若 $X_r=\sum_{x\in Q_r}G_{\beta_\chi}(x)\lesssim r^p$，$1<p<2$，则
$$
 \boxed{\begin{aligned}
    \chi&\gtrsim \xi^{2p/(2p-1)},\qquad
    a\gtrsim \xi^{2-p}D^{1-p},\\
    g(r)&\gtrsim_L (1+r)^{-p}
                &&(0\le r\le L\xi).
 \end{aligned}}                                                     \tag{2}
$$
可由[磁严格幂](../../../ising-to-o-n/work/large-charge/magneticpower.md)取 $p=2-\eta$，$\eta>0$。因此真实指数长度上的磁化率下界幂严格大于 $4/3$。若 $\tau=\beta_\chi-\beta$，原子权重至少为 $c\xi^\eta\tau^{-\delta(1-\eta)}$。

确实，由位置夹逼 $g(k)\lesssim \min(k^p,\chi)/k^3$，按 $k=\chi^{1/p}$ 分段给 $H_0\lesssim\chi^{1-1/p}$，由 (1) 得 $\chi$ 下界。层谱尾给 $\chi\lesssim X_{\lceil4\xi\rceil}\lesssim\xi^p$，所以 $D\xi\ge \xi/a\gtrsim\xi^{2-p}$。取 $h=\lfloor D\xi\rfloor$，用 $Y(h)\lesssim h^{p-1}$ 和 $\sum_{k>h}g(2k)\lesssim h^{p-2}$ 得 $a$ 的界。

为证位置下界，将[有限支撑软 Simon 判据 (6)–(8)](../../../ising-to-o-n/work/sector/fold.md#带参数的-simon-判据)改成
$$
    e^{-mn}\le 1-t_0+\tfrac\beta2
                       \sum_{u\sim v}F_t(0,u)(1-t_v)
             \quad(\operatorname{supp}t\subset Q_{n-1}).              \tag{3}
$$
若 $t_0>0$，把 (6) 的目标点取遍 $\Pi_N$，$N>n$，求和除以 $H_N$ 令 $N\to\infty$。每项后段的比值 $H_{N-v_t}/H_N\to e^{m v_t}\le e^{mn}$，即得 (3)。$t_0=0$ 时显然。代入[六个镜面各两份参数](../../../ising-to-o-n/work/sector/fold.md#两份同面参数)，(9) 不变，只把反射估计的左端一换成 $e^{-mn}$。令 $n=4r\le4L\xi$，由同文 (10)–(11) 及[尺度关系 (2)](../../../ising-to-o-n/work/os/reflection.md#核心尺度关系)得
$$
  r g(r)Y(r)\gtrsim_L 1,\qquad
  X_{\beta,r}:=\sum_{x\in Q_r}G_\beta(x)\gtrsim_L r^{2p/(2p-1)}
                     \quad(1\le r\le L\xi).
$$
这里 $g(1)$ 的统一下界来自单边，有限小半径由固定正耦合下界吸收。用 $Y(r)\lesssim r^{p-1}$ 即得余式。

## 对极限可见性的限制

对 $R m\to\mu>0$，(1) 给[磁单位下的底谱权重](limit.md#一个二阶矩与一个层谱检验)
$$
 \frac{R a}{X_R}\gtrsim_\mu\frac{R^2}{X_R H_0}.
$$
若在原列能证 $X_R H_0\lesssim R^2$，则磁极限非退化且 $M=\mu$。这个充分条件相当强。比如若 $X_R\gg R^{3/2}$ 且同层和与 $X_R/R$ 可比，右侧趋零。该例说明 (1) 的第二行未能决定目标极限。第一行保留了深层与浅层的分界，允许今后代入更强的普通链访问控制。
