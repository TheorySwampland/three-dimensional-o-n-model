# 大横截面上两窗的分区只需一刀

**研究推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$。以下用[矩形镜像](../drift/box.md)的 $X_R,a_R,D_R,\mu_{xy},M,\sigma$，其中 $M$ 是全格普通桥的访问集。沿 $R^{-\sigma}D_R\to0$ 的格距列，取规范二点位移测度收敛的子列，记[磁谱](../drift/top.md)
$$
 C(dx)=c_0\delta_0(dx)+\int_{[0,\infty)}
              \frac{e^{-m|x|}}{4\pi|x|}\,d\nu(m)\,dx,\qquad
 \int \frac{d\nu(m)}{1+m^2}<\infty .
$$
不要求 $c_0=0$，也不要求 $\nu$ 总质量有限。

令 $d=1/6$，固定任意非负非零 $g\in C_c^\infty((0,d))$，令 $h(t)=2g(1-t), f=g-h$。取
$$
 Q=\{u\in\mathbb Z^2: |u|_\infty\le LR\},\qquad
 A=\{1,\ldots,R-1\}\times Q,\qquad N=R X_R |Q|.
$$
窗 $j=g,h,f$ 在 $A$ 上读作 $j(x_1/R)$，以外为零。$G^B$ 为自由子图二点，在图外延零。另记
$$
    U^B(i,j)=\sum_{x,y} i(x)j(y)\mu_{xy}\{M\subset B\}.
$$

## 格点与剩余条件

有两个分区极大值
$$
 \mathcal G=\max_{D\subseteq A}
     [G^D(g,g)+G^{A\setminus D}(h,h)],\qquad
 \mathcal U=\max_{D\subseteq A}
     [U^D(g,g)+U^{A\setminus D}(h,h)] .
$$
由[有限图最佳分区](../kelvin/bond.md)，$G^A(f,f)\le\mathcal G$。本页证明
$$
 \boxed{\quad
 |\operatorname{supp}\nu|>1
  \quad\Longrightarrow\quad
 \liminf_{L\to\infty}\liminf_{R\to\infty}
        [G^A(f,f)-\mathcal U]/N >0 .
 \quad}                                                        \tag{1}
$$
因此只要对这两窗证明 $(\mathcal G-\mathcal U)/N$ 的迭代下极限为零，即有至多单质量。甚至可在 $\mathcal U$ 中任由两块互斥集伸至 $A^{+o(R)}$。这项自由图与留域比较尚缺，已有[任意域外扩比较](../drift/domain.md)若同时用于两块，扩大后的两域可能重叠。

## 全格路径的共同横移

对法向开区间 $I$ 定义
$$
 W_I(j)=|Q|\sum_{k,l=1}^{R-1} j(k/R)j(l/R)
      \sum_{|w|_\infty\le 2LR}
       \mu_{(k,0),(l,w)}\{M\subset (RI)\times\mathbb Z^2\}.
$$
置 $I_*=(0,1)$。记 $S$ 为 $[dR,(1-d)R]$ 中全部整数。对充分大的 $R$，
$$
 \begin{aligned}
 \mathcal U \le \max\big\{&
       W_{(0,\min S/R)}(g)+W_{I_*}(h),\quad
       W_{I_*}(g)+W_{(\max S/R,1)}(h),\\
    & \max_{k,k+1\in S}
           [W_{(0,(k+1)/R)}(g)+W_{(k/R,1)}(h)]\big\}.
 \end{aligned}                                                    \tag{2}
$$

事实上，固定分区，记 $p_k=|D\cap(\{k\}\times Q)|/|Q|$。固定两端的高度与切向相对位移，取从第一端切向原点出发的一条步列。共同横移后留在 $D$ 的次数至多为
$$
 |Q|\min_{k\in P}p_k=|Q|\int_0^1
          \mathbf1_{\{P\subseteq B_t\}}\,dt,
 \qquad B_t=\{k:p_k>t\},
$$
其中 $P$ 是步列经过的全部高度，先限于留在原法向带内的步列。每一层只选步列的一枚点就有这个上界。另一块的上界用同一个 $t$ 和 $B_t^c$。全格步列权在共同横移下不变，故可先按步列求和再对 $t$ 积分。

若 $S$ 全在 $B_t^c$ 或全在 $B_t$，分别得到 (2) 首行的两个数。否则，若有相邻 $k\in B_t,k+1\in B_t^c$ 在 $S$ 内，则前一窗的路径不能到 $k+1$，后一窗的路径不能到 $k$。若仅有反向转变，前一窗已不能到 $k$，后一窗已不能到 $k+1$，仍有同一上界。这里仅用最近邻步列必过中间层。故每个 $t$ 的上界都不超过 (2) 右端。两块伸至 $A^{+o(R)}$ 时以稍大的切向盒计算 $p_k$，$|Q|$ 只改 $1+o(1)$ 因子，外壁也只动 $o(R)$，论证不变。

## 过格距及放开横截面

对有限开区间 $I$ 记 $D_m^I$ 为 $-\partial_t^2+m^2$ 的 Dirichlet 逆，写
$$
      V_I(j)=c_0\int_I j^2+
                \int \langle j,D_m^I j\rangle\,d\nu(m) .
$$
对 (2) 每个区间的收敛列 $I_R\to I$，有
$$
 \limsup_{R\to\infty} W_{I_R}(j)/N \le V_I(j),\qquad
 \lim_{L\to\infty}\lim_{R\to\infty}G^A(f,f)/N= V_{I_*}(f).
                                                                    \tag{3}
$$
第一式固定 $L$，上界与 $L$ 无关。由[矩形镜像及重合端](../drift/box.md)，固定横向截断的极限是原接触系数和各质量 Dirichlet Green 核的积分。对 $W$ 的第一端切向取零只用横向平移不变性。对 $G^A$ 靠近切向边界的两端，可先去掉宽度 $\epsilon R$ 的边条，误差按 $N$ 归一后为 $O_L(\epsilon)$，由全格行和界 $X_{C_LR}\lesssim_L X_R$ 即得。锐截断同理可逼近，紧支的法向窗距相关两壁始终有固定正距离。

说明核的辨认。单一质量在矩形中的奇反射和等于 Dirichlet Green 核，可从各坐标的一维吸收热核相乘后对时间积分得到，或用零边值和衰减的唯一性。对质量积分与[逐对壁镜像和 (2)](../drift/box.md)交换时，内一层的 Dirichlet 核非负，该文单壁差的求和上界使各层积分绝对可和，逐层归纳即可。放开两条切向坐标后对切向位移积分，正得到 $D_m^I$，因为两条整线热核积分均为一。固定截断时对非负窗放大即给第一式。对第二式，矩形核受同法向无限带的核支配；把第一端限制在距侧壁至少 $b$ 的连续内区，平移后由切向半径 $b$ 的小盒核从下逼近无限带核，再令 $L\to\infty,b\to\infty$。可分别用于 $g,g$、$h,h$ 和 $g,h$，所有积分有限，因为 $\|D_m^I\|\lesssim_I(1+m^2)^{-1}$。这也处理了零质量与无限总谱。

## 同一刀不能同时最优

缩写 $D=D_m^{I_*}$，令 $s_m(u)=\sinh(mu)/m$，$s_0(u)=u$，$A_m=\int g(t)s_m(t)\,dt>0$。则
$$
      D(t,u)=\frac{s_m(t)s_m(1-u)}{s_m(1)}\quad(t\le u),\qquad
      \langle g,Dh\rangle=\frac{2 A_m^2}{s_m(1)} .
$$
在 $c\in[d,1-d]$ 处切开，两侧之和的核为 $D-D(\cdot,c)D(c,\cdot)/D(c,c)$。因此
$$
 \begin{aligned}
 V_{I_*}(f)-V_{(0,c)}(g)-V_{(c,1)}(h)
   =\int\frac{A_m^2}{s_m(1)}
     \frac{[s_m(1-c)-2s_m(c)]^2}{s_m(c)s_m(1-c)}\,d\nu(m).
 \end{aligned}                                                     \tag{4}
$$
若 $c\ge1/2$，平方内严格负。若 $c<1/2$，$s_m(1-c)/s_m(c)$ 随 $m\ge0$ 严格递增，由 $u\coth u$ 递增可见。故两个不同质量不能同时取零。右边在紧区间上一致有正下界，可用 Fatou 和紧性。

只切前一窗而保留后一窗整带时，$V_{I_*}(f)-V_{(0,d)}(g)-V_{I_*}(h)$ 为
$$
        \int \frac{A_m^2}{s_m(1)}
                 \left[\frac{s_m(1-d)}{s_m(d)}-4\right]d\nu(m).
$$
方括号至少为一。只切后一窗的式子把比值再乘四，同样严格正。所有比较的接触项恰好消去。将 (2) 最大项沿子列取收敛的切点，再用 (3) 和这些一致正差即证 (1)。
