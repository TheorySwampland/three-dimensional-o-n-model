# 大分量对角方程的加权迭代

研究推导，待复核。三维最近邻零场单位球面铁磁，$g(x)$ 为周期极限点积二点，$\beta\in\mathcal D_N$，$\beta\le N G_0$。记 $\mathcal L$ 为正格点 Laplace 算子，$G_0=(\mathcal L^{-1})_{00}$。沿用[大分量窗口](../../../ising-to-o-n/work/phase-diagram/mass.md)中的
$$
 b=\beta/N,\quad L=\log(2N),\quad \delta=N-6\beta(1-g(\mathbf e_1)),
 \qquad G=(b\mathcal L)^{-1},\quad
          \widehat{D^*}=\frac{2\widehat G}{\widehat G*\widehat G}.
$$
星号在此为对偶环面卷积，下文对格点序列用格点卷积。$b$ 在正紧区间，$0\le\delta\le2$。以下只须考虑足够大的 $N$，所有常数绝对。

## 结论

对 $a\ne0$，$g(a)\ge N^{-20}$，令 $H=\min(\sqrt N,|a|_\infty)$。有
$$
    \boxed{\qquad
     \left|\frac{\beta\mathcal L g(a)}{g(a)}
                     -(2-\delta-D^*_0)\right|
                     \le C L^{14} H^{-3/2}.
         \qquad}                                                     \tag{1}
$$
旧估计相应为 $C L^2/H$。关键是[窗口四阶估计](window.md)在两个标签都展宽到尺度 $s$ 时多给一个 $s^{-1/2}$，然后同时对未平均四阶量和对角乘子迭代。对附加长边必须记住另一端的位置。

## 有限图输入

可设 $H\ge L^9$，否则用 $|\beta\mathcal Lg(a)|\le 2g(a)$。对固定 $N,a$ 取充分大的偶环面，随后只在原点附近 $Q_{c_0 H}$ 内动边。$c_0$ 为小的绝对常数。记
$$
  r=\lfloor H/L^4\rfloor,\qquad
  d_j=1+\min(|j|_\infty,r),\qquad \phi_j=d_j^{-1/2},\qquad
  K(j)=\frac{\mathbf1_{|j|_\infty\le 4r}}{(1+|j|_\infty)^2}.
$$
格距离一律用最大范数，记 $\langle j\rangle=1+|j|_\infty$。可加非负对称边 $t_{jl}$，令
$$
 t_j=\sum_l t_{jl},\qquad \sum_j t_j\le 2M\sqrt N,\qquad
 M=\lceil 6L\rceil,\qquad
 v_j=N^{-1/2}\sum_l t_{jl}\phi_l,\qquad B_j=(K*v)_j .
$$
$t$ 只读无自环的边。由 $K\in\ell^2$ 的一致界，$\|v\|_1+\|B\|_\infty+\|K*B\|_\infty\le C L$。

在改动后的图上，$m=g_{0a}$，$w_j=g_{ja}/m$，$C_{jk}=s_j\cdot s_k$，写
$$
   R_{jk}=\frac N m\operatorname{Cov}(C_{0a},C_{jk}),\qquad
   D_j=\mathbf1_{j=0}+b\sum_{l\sim j}R_{jl},\qquad
   \delta_j=N-6\beta+\beta\sum_{l\sim j}g_{jl}.
$$
这里 $D$ 使用原图邻边。由[远腿方程的推导](../../../ising-to-o-n/work/phase-diagram/leg.md#二允许插入长边的局部方程)，保留小项得
$$
 \begin{aligned}
  b\mathcal L_j R_{jk}
      &=\mathbf1_{j=0}w_k-D_j g_{jk}-\partial_{J_{jk}}D_j
         +\frac{1-\delta_j-D_j}{N}R_{jk}+U_{jk},\\
 U_{jk}&=\sum_l\frac{t_{jl}}{N}
   \left(R_{lk}-g_{jl}R_{jk}-g_{jk}R_{jl}
           -\partial_{J_{jk}}R_{jl}-\frac{R_{jl}R_{jk}}N\right).
 \end{aligned}                                                       \tag{2}
$$
$R_{jk}=R_{kj}, R_{jj}=0$，自身边导数为零，(2) 包括 $j=k$。在未改动环面上另有 $\beta(\mathcal L g)_{0a}/g_{0a}=2-\delta_0-D_0$。

列出继承的估计，所用图的附加边总预算仍是 $O(\sqrt N L)$。放大这个预算的绝对常数只改变这些估计内的常数。由[实区间求导及扰动](../../../ising-to-o-n/work/phase-diagram/leg.md#三闭合迭代用的实区间导数估计)和[局部能量控制](../../../ising-to-o-n/work/phase-diagram/mass.md#三用可再微分的局部方程迭代)，在上述窗内
$$
 \begin{gathered}
     |R_{jk}|+|D_j|+|w_j|\le C,\quad
     |w_j-1|\le C L\langle j\rangle/H,\quad
     |g_{jk}-G(j-k)|\le C L/\sqrt N,\\
     \left\|K*\frac{1+|\delta_\cdot|}{N}\right\|_\infty
                              \le C L/\sqrt N,\qquad
     |\partial_{J_{jk}}R_{jl}|\le C L^2/\sqrt N .                  \tag{3}
 \end{gathered}
$$
卷积界沿用原估计 (7) 在截断半径 $4r$ 的证明，吸收项 $C rL/\sqrt N$ 仍趋零。无扰动图上 (3) 中的 $g-G$ 还可用 $C L N^{-3/4}$，因为非零频谱与 $G$ 的差同号，其总质量由[旧窗口 (1)](../../../ising-to-o-n/work/phase-diagram/mass.md#一结论)控制。窗外的远端 $a$ 不在 $R$ 的两个下标中出现。所有有限体初始误差可对固定 $N,a$ 取得任意小，以下均以放宽常数吸收。

最后，在本图到再加一条 $jk$ 边强 $c\sqrt N$ 的整段上，若 $|D_j-D^*_j|\le d$，则有
$$
             |\partial_{J_{jk}}D_j|\le C L^2(d+N^{-10})/\sqrt N.   \tag{4}
$$
这正是上述实区间求导估计。可以固定 $0<c\le1$。初始 $g_{0a}\ge N^{-21}$ 且附加边使它的相对改动为 $O(L/\sqrt N)$。

## 两个测试

先列出[对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md)在带权使用时的细节。在中心 $z$、截断半径 $r$ 用该文 (6) 的 $T=T^z$。有
$$
 \sum_k T_{jk} G(j-k)=\mathbf1_{j=z},\qquad
 \left|\sum_k T_{0k}-D^*_z\right|\le C r^{-2},\qquad
 |D^*_z|\le C\langle z\rangle^{-2}.
$$
$T$ 支撑在 $Q_r(z)^2$。该文 (5)–(6) 给出
$$
 |T_{jk}|\le C s^{-4}\langle j-k\rangle^{-1},\qquad
       s=1+\max(|j-z|_\infty,|k-z|_\infty).
$$
因此
$$
 \begin{gathered}
 \sum_k |T_{jk}|\le C K(j-z),\qquad
 \sum_k |T_{jk}|\phi_k\le C K(j-z)\phi_z,\\
 \sum_k |T_{0k}|\langle k\rangle\le C\phi_z,\qquad
 \sum_k |T^0_{0k}|\langle k\rangle^2\le C L .                       \tag{5}
 \end{gathered}
$$
第二式在每个 $s$ 的二进环带上用
$\sum_{|k-z|\le 2s}\langle j-k\rangle^{-1}\phi_k\le C s^2\phi_z$。若 $s\ll d_z$，则权可比，其余用两因子的平方和。后两式在 $j=0$ 的每个环带上直接求和即可。以下还用
$$
 \begin{aligned}
 \sum_j K(j-z)\phi_j &\le C r\phi_z,\\
 \sum_j K(j-z)\langle j\rangle^{-2}&\le C\phi_z,\\
 \sum_j K(j-z)\phi_j M_j' &\le C L\phi_z/\sqrt N,\quad
                          M'_j=(1+|\delta_j|)/N .                  \tag{6}
 \end{aligned}
$$
前两式分 $|j|\le |z|/2$ 及其余点直接求和，第二式也可用两次逆平方的卷积为 $O(\langle z\rangle^{-1})$。第三式在 $d_j\ge d_z/4$ 时来自 (3)。其余有 $|j-z|\ge c d_z$，在 $|j|\asymp t$ 的二进带上用 $\sum M'_j\le C t^2 L/\sqrt N$，对 $1\le t\le C d_z$ 求和。

若 $|R_{jk}|\le A(\phi_j+\phi_k)$，则
$$
           \left|\sum_{jk} T_{jk} b\mathcal L_j R_{jk}\right|
                       \le C A r^{-3/2}\le C A\phi_z/r.             \tag{7}
$$
在原测试的分部中，正好落在对角的项仍由 $R_{jj}=0$ 消失。修正项及环带上的其余项逐点至多
$$
                 C(r^{-7}+r^{-6}\langle j-k\rangle^{-1}
                                   +r^{-5}\langle j-k\rangle^{-2}).
$$
这用该文 (5) 的一阶差分及光滑截断，支撑在加宽一步的盒中。每行、每列绝对和至多 $Cr^{-4}$，而盒中 $\sum\phi_j\le C r^{5/2}$。这证明了 (7)。

第二个测试用于将窗口估计传到点上。对 $s\ge2$，存在支撑于 $Q_{s+1}(j)$ 的概率表 $p^j$，逐点至多 $C s^{-3}$，且
$$
  \left|u_j-\sum_l p^j_l u_l\right|
    \le C\sum_{l\in Q_s(j)}\langle j-l\rangle^{-1}
                                                |\mathcal L u_l| . \tag{8}
$$
取从 $j$ 出发的简单游走，均匀抽一个 $s/2$ 到 $s$ 的整数作为最大范数退出半径。用停止前格林核至多为全格格林核给 (8)。固定半径时每个出口的概率至多 $C s^{-2}$，因为走到对应面的内邻点以前不能穿过该面，杀死于此平面的半空间格林核由一次镜像相减得到，用全格格林核的一阶差分界即可。再平均半径得所要求的单点界。

只要 $s\le r$ 且整个盒在工作窗内，由 (3)
$$
                    \|p^j\|_g\le C s^{-1/2}.
$$
因此[窗口比较 (2)](window.md#结论)给出
$$
             \left|\sum_{u,v}p^j_u p^k_v R_{uv}\right|
                                 \le C s^{-1/2}.                    \tag{9}
$$
这里两盒可重叠，使用的恰是带附加边的真实测度。

## 同时缩小两类误差

取 $A=L^5,\ B=L^{10}$，$B_j$ 仍表示前面的卷积。令 $a_n\ge1$ 是使
$$
 \begin{aligned}
       |R_{jk}|&\le a_n A(\phi_j+\phi_k),\\
       |D_j-D_j^*|&\le a_n \frac B H(\phi_j+B_j)
 \end{aligned}                                                       \tag{10}
$$
成立的最小常数，要求 $\sum_j t_j\le 2(M-n)\sqrt N$，各读数下标限于 $Q_{c_0 H-3-n(4r+8)}$。附加边始终允许在原工作窗内。$0\le n\le M$，最小的盒仍含 $Q_{c_0 H/2}$。由 (3) 有 $a_0\le C N$。以下证明对充分大的 $N$，
$$
                         a_{n+1}\le\max(1,a_n/2).                   \tag{11}
$$

先由 (4)，按 (10) 界再补一条 $jk$ 边的图，得
$$
 |\partial_{J_{jk}}D_j|
      \le C a_n \frac{B L^2}{H^2}(\phi_j+\phi_k+B_j).               \tag{12}
$$
确实 $B_j$ 新增至多 $C(\phi_k+K(j-k)\phi_j)$。$N^{-10}$ 可吸收。另由 (3)、(10)，在 (2) 中有
$$
 |U_{jk}|\le C a_n A
     \left[\frac{t_j}{N}(\phi_j+\phi_k)+\frac{v_j}{\sqrt N}\right]. \tag{13}
$$
特别地，附加边若把远点 $j$ 直接连到原点，其影响可由 $v_j/\sqrt N$ 保留。仅用一个全窗上确界会丢掉这一项的位置。

### 对角乘子

以中心 $z$ 的 $T$ 对 (2) 求和，将 $-D_jg_{jk}$ 中的 $g$ 换成 $G$。这时该项给 $-D_z$，源项的 $w_k$ 换成一后给 $D_z^*+O(r^{-2})$。对所有其余项有
$$
 \begin{aligned}
 |D_z-D_z^*|\le C\Big[&
 r^{-2}+\frac{L}{H}\phi_z
       +\frac{a_n A}{r}\phi_z\\
 &+\frac{L}{H}\left(\phi_z+
                     \frac{a_n B}{H}(r\phi_z+L)\right)\\
 &+\frac{a_n B L^2}{H^2}(r\phi_z+L)
       +\frac{a_n A}{H}(L\phi_z+B_z)\Big].                          \tag{14}
 \end{aligned}
$$
第一行依次为系数修正、(5) 的零行和 (7)。第二行是
$\sum|T_{jk}||D_j||g_{jk}-G(j-k)|$，用 (3)、(6)、(10) 及 $\|K*B_\cdot\|_\infty\le CL$。第三行第一项由 (12) 与 (5)–(6) 得到。对带 $M'_j$ 的小项使用 (5)–(6) 及 $D_j$ 的绝对界。对 (13) 用 $\sum t_j\le C L\sqrt N$、$K(j-z)\phi_j\le C\phi_z$ 和 $B_z$ 的定义，得到第三行最后一项。

将右边除以 $a_n B(\phi_z+B_z)/H$。用 $\phi_z\ge c r^{-1/2}$，各项均为 $o(1)$。其中 $AH/(rB)=O(L^{-1})$，$L^2 r/H=O(L^{-2})$，$L^3/(H\phi_z)=O(L/\sqrt H)$。这给下一步的第二行估计。

### 未平均的读数

令 $d=\min(d_j,d_k)$。若 $d\le 4L^8$，(3) 直接给下一步第一行估计，因为 $A/\sqrt d\ge L/2$。否则取 $s=\lfloor d/L^8\rfloor$，在 $j,k$ 两端依次用 (8)。两个移动窗内的对应权与各自中心的权可比，且都不碰原点。在 (9) 中的主项至多为 $C L^4 d^{-1/2}$。下面固定另一个点 $k'$，它是 $k$ 或其移动窗内任一点，估计第一个点作平均的误差，另一端完全一样。

记 $P_s(j-l)=\langle j-l\rangle^{-1}\mathbf1_{|j-l|\le s}$。有
$$
 \sum_l P_s(j-l)\le C s^2,\quad
 \sum_l P_s(j-l)g_{lk'}\le C s,\quad
 P_s*M'\le C s L/\sqrt N,\quad
 P_s*B_\cdot\le C s L.
$$
第二项用 (3) 后对两个一次倒数用 Cauchy，后两项用 $P_s\le Cs K$。在已移动的位置 $l$，(10) 给出
$$
            |D_l|\le C d^{-2}
                     +a_n\frac B H(d^{-1/2}+B_l)
$$
（把固定比较常数吸收在整体常数里）。对 $B_l$ 与 $g_{lk'}$ 的乘积保留两个衰减因子。有
$$
   \sum_l P_s(j-l)B_l g_{lk'}\le C L .
$$
确实，$g_{lk'}\le C\langle l-k'\rangle^{-1}+CL/\sqrt N$。对第一项展开 $B=K*v$，固定 $v$ 的位置，三个核的 Hölder 指数分别取 $4,2,4$，每个范数都一致有界，再用 $\|v\|_1\le C L$。对其余项用 $P_s*B_\cdot\le C sL$ 即可。因此由 (2)、(8)、(12)–(13)，一次平均的误差至多
$$
 C\left[\frac{s}{d^2}
      +\frac{a_n B}{H}\big(s d^{-1/2}+L\big)
      +\frac{a_n B L^2}{H^2}\big(s^2 d^{-1/2}+sL\big)
      +\frac{a_n A}{H}\big(s L d^{-1/2}+L\big)\right].
$$

除以 $a_n A d^{-1/2}$，由
$$
 s/H\le C L^{-12},\qquad
            \frac{B L\sqrt d}{AH}\le C L^4/\sqrt H=o(1)
$$
可见所有项都为 $o(1)$。主项除后为 $O(L^{-1})$。这给下一步第一行估计，完成 (11)。由于 $2^M\ge N^3$，前一步 $n=M-1$ 时已经有 $a_{M-1}=1$。

## 未扰动图上的原点

现在只看未改动环面并以 $z=0$ 取测试。须再利用两处未扰动的信息，不能把 (14) 直接代在原点。

第一，$T^0_{0k}$ 关于 $k$ 偶对称，截断函数也取偶。于是只须估 $w_k+w_{-k}-2$。在极限图上由[旧窗口第二节](../../../ising-to-o-n/work/phase-diagram/mass.md#二远端附近的相对变化)，$g$ 在 $a$ 的小固定比例 $H$ 邻域里至多为 $C g(a)$，且 $|\mathcal Lg|\le 2g/\beta$。由此
$$
              |w_k+w_{-k}-2|\le C L |k|^2/H^2\qquad(|k|\le r).       \tag{15}
$$
具体地，在 $a$ 附近截断成支撑半径为小固定比例 $H$ 的函数，写成全格格林核与截断后 Laplace 项的卷积。二阶差分落在格林核上时，主项用 $\sum_{|j|\le C H}\langle j\rangle^{-3}\le C L$，所费至多 $C Lg(a)/N$。交换子支撑在截断环带，截断一、二阶差分至多 $C/H,C/H^2$，$g$ 的一阶差分至多 $Cg(a)/H$，故交换子项至多 $Cg(a)/H^2$。在稍小的盒中对任意两个坐标差分都有此界，逐步累加得到 (15)。有限体取足够大即可保留此界。由 (5) 零行的总误差至多 $C L^2/H^2$。

第二，$B_j=0$，$\delta_j$ 在未扰动图上一致有界。$g-G$ 现在用 $C L N^{-3/4}$。用 $a_{M-1}=1$，重复 (14) 的求和，并在需要处使用
$$
  \sum_{j,k}|T^0_{jk}|(\phi_j+\phi_k)\le C\sqrt r,\qquad
  \sum_{j,k}|T^0_{jk}||D_j|\le C(1+B\sqrt r/H).
$$
第一式来自 (5) 和 $K(j)\phi_j$ 的求和，第二式再用 (10)。特别在 (12) 的求导中，仍然保留为新增 $jk$ 边支付的 $\phi_k$。得到
$$
 \begin{aligned}
 |D_0-D_0^*|\le C\Big[
     r^{-2}+L^2/H^2+A r^{-3/2}
    +L N^{-3/4}(1+B\sqrt r/H)
    +B L^2\sqrt r/H^2+A\sqrt r/N\Big]
             \le C L^{14} H^{-3/2}.
 \end{aligned}
$$
代回 (2) 后的原点恒等式，取体积极限即得 (1)。
