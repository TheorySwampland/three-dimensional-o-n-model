# 留下标量排斥的磁树公式

**研究推导，待复核。** 为[定层刚度等式](alloy.md)保留一份高频规范涨落。先把它和标量一起积分。与[未加磁涨落的占时方程](clamp.md)相比，要把标记的一枚圈换成一棵树。树只连接磁相互作用，所有站点占时相加后仍保留原有的标量排斥。

## 参数与路线

取三维边长 $n$ 的偶环面、站点作用 $S_{b,m}$ 如[条件和读数](clamp.md#条件和读数)。$m\ge0$ 是任意实站表，$g$ 是格点电荷，$\lambda=\kappa g^2$，$\kappa>0$ 固定。$G_*$ 为无限格无质量 Green 对角。固定 $0<\eta<(8\kappa+1)G_*$，假设
$$
        \nu=-a g^2,\qquad 0\le a\le (8\kappa+1)G_*-\eta .           \tag{1}
$$
正的 $\nu$ 可按 $a=0$ 并入 $m$。取[有限程角协方差](../gauge/bridge.md#每条边的有限程协方差)
$$
         C=(1-\delta_0)C_R,\qquad C_R=\tfrac1{12}\sum_{j=0}^{R-1}
                    (I-\mathcal L/12)^j,\qquad c_R=C(0,0),
$$
$\mathcal L$ 为普通正格 Laplace，三个键方向各自作用。先取 $R$ 充分大，再固定充分小的 $0<\delta_0<1$，使 $G_*-c_R<\eta/16$。$B$ 是协方差 $C$ 的实键高斯。在真实圆周键 $b$ 上置
$$
       Z_R(b,m)=\mathbb E_B\int e^{-S_{b+gB,m}(\phi)}d\phi,\qquad
       u_x(b,m)=-\partial_{m_x}\log Z_R(b,m).
$$
各常数可依赖 $\kappa,\eta,R$ 及后续确定的参数。先选完固定参数再令 $g$ 充分小，最后对每个这样的 $g$ 取 $n$ 充分大。证明顺序如下。

1. 本页得到精确的树占时方程及真实 $u$ 的局部下界。
2. [树的标记与分段](spine.md)确定延拓至任意实曲率时的求和顺序。[相位与高斯的两种估计](mist.md)保留规范自能的首阶系数，同时给短叶和大角处的抵消。
3. [短叶求和](leaf.md)先于其余树的求和。[主树估计](trunk.md)处理占时、端点和不良位置，由此得到[全部树的压缩性](canopy.md)。
4. [恢复真实 Maxwell 律](alloy.md)先对剩余面高斯使用带权压缩，再恢复原真空磁通与全部周期。

## 只拆开磁相互作用

每条有根有向闭路 $\gamma$ 有 $l\ge1$ 步，起点 $x_0$。用普通等概率游走和独立率三指数时间 $s_i$，站点占时为 $L^\gamma$，总时间 $T^\gamma$，有向键次数差 $j_\gamma$。闭路测度为
$$
     \int d\zeta(\gamma)\,F
       =\sum_{l\ge1}\frac1l\sum_{x_0}
           \mathbb E_{x_0}[\mathbf1_{\{S_l=x_0\}}F(\gamma)] .
$$
记 $Q_{ij}=(j_{\gamma_i},Cj_{\gamma_j})$。按[停留时间表示](hop.md#每次访问附一段停留时间)，每站另有一份独立率三的无步总时间 $s$。设 $L$ 为无步和所有有步的占时总表。在忽略共同常数后，配分可按有步圈数 $k$ 除以 $k!$ 求和，被积函数为
$$
    e^{-(\nu+m,L)-\lambda\|L\|^2}\,
        e^{i\sum_i(\vartheta_i)}\,
                  e^{-(g^2/2)\sum_{ij}Q_{ij}},\qquad
                  \vartheta_i=(j_{\gamma_i},b).
$$
记 $\nu$ 在配对中为常数站表。只把最后一项展成森林。对编号集的一片森林 $\mathcal F$，每条树边 $e$ 赋独立 $t_e\in[0,1]$，令 $M_{ii}=1$，同树异点 $M_{ij}$ 为树路上最小的 $t_e$，异树取零。它半正定，因为等于保留 $t_e\ge r$ 后各连通分量的全一块阵对 $0\le r\le1$ 的积分。精确地
$$
       e^{-g^2\sum_{ij}Q_{ij}/2}
         =\sum_{\mathcal F}\int_{[0,1]^{\mathcal F}}
               \prod_{ij\in\mathcal F}(-g^2 Q_{ij})
                  e^{-g^2\sum_{ij}M_{ij}Q_{ij}/2}\,dt .            \tag{2}
$$
给出有限维验证。对所有非对角变量 $z_{ij}$ 的光滑函数，先从它们全一同时降到全零，每一次微分选出一条边及其时刻 $t$。把已连通两端间的变量冻结在该时刻，其余跨当前分量的变量从 $t$ 继续一起降到零。每次降到零的边界项停止递归，一次新微分只连两分量。这样按严格递减时刻依次选边，对每片森林的可能次序合并即为整个立方。停止时冻结值就是上述 $M$。对指数代入即可。

在固定 $g,n$，(2) 后仍可逐项绝对积分。设 $l_{\rm tot}$ 是有步总长度。$|Q_{ij}|\le C_R' l_i l_j$，剩余指数至多一。森林和的绝对代价至多 $C_{g,R}^{l_{\rm tot}} l_{\rm tot}^{k}$ 乘 $\prod_i l_i$，可给每个分量选一根接到新顶点，再用带权树计数。具体对顶点权 $w_0=1,w_i=l_i$，树边积 $w_i w_j$ 的和为 $\prod_i w_i(\sum_iw_i)^{k-1}$，依次删最小编号叶得到长 $k-1$ 的编码，每个点在编码中出现次数为度数减一。除 $k!$ 后 $l_{\rm tot}^{k}/k!\le e^{l_{\rm tot}}$，$\prod_i l_i$ 也由各圈 $1/l_i$ 抵消。根位置及长度分拆在固定体积下只再付指数。另一方面令 $T$ 为有步总时间，$\|L\|^2\ge T^2/n^3$。吸收负质量时留一半四次项，按 $T$ 的 Gamma 密度，剩余比值至多 $(C_{g,n}/\sqrt{l_{\rm tot}})^{l_{\rm tot}}$，例如直接积 $T^{l_{\rm tot}-1}e^{-\lambda T^2/(2n^3)}$。故可重排及插入固定阶时间矩。这个论证不用森林展开在无限体积的绝对收敛。

## 积回未标记的部分

定义 $W(L,m;v)$ 同[标记一次访问](clamp.md#标记一次访问)。现在 $L$ 在每份 $W$ 中只取**被标记树**的总占时、$T$ 取它的总时间。令 $\zeta_x^*$ 由 $\zeta$ 限起点 $x$，并把 $1/l$ 换成 $s_0$。则
$$
 \begin{aligned}
  u_x(b,m)
   &=\int_0^\infty e^{-3s} W(s\delta_x,m;u)\,ds\\
   &\quad+\sum_{k\ge1}\frac1{(k-1)!}
         \sum_{\mathcal T}\int d\zeta_x^*(\gamma_1)
                          \prod_{i=2}^k d\zeta(\gamma_i)
                 \int_{[0,1]^{\mathcal T}}\prod_{ij\in\mathcal T}
                                  (-g^2 Q_{ij})\,dt\\
   &\hspace{45mm}{}\cdot e^{-g^2\sum_{ij}M_{ij}Q_{ij}/2}
                  \cos\left(\sum_i\vartheta_i\right) W(L,m;u) .
 \end{aligned}                                                     \tag{3}
$$
内层积分读至最后一行。和只取顶点 $1,\ldots,k$ 上以 $1$ 为根的树。确实对 $m_x$ 求导，标记有步圈的一次访问时，包含这条圈的森林分量给所列树，访问移到起点消去其 $1/l$。其余分量与无步时间仍按原配分展开，只有标量交叉项把质量改为 $m+2\lambda L$。配分之比就是 $W$ 最后一项，因为
$$
 \frac{Z_R(b,m+2\lambda L)}{Z_R(b,m)}
       =\exp\left[-2\lambda\int_0^1
                    (L,u(b,m+2s\lambda L))\,ds\right].
$$
标记无步时间时同[原占时方程](clamp.md#标记一次访问)，没有磁树边。合并反向可取实部。上面选树的次序避免在具有负系数的树权上取对数。

## 实际下界与有界改写

用 $E$ 表给定 $b,m$ 下真实 $(\phi,B)$ 的期望。令 $\rho_x=|\phi_x|$。按[实背景的分部积分](../gauge/occupation.md#真实背景下的局部下界)，
$$
    \max_x E\rho_x^2\le C/g,\qquad
    \max_x E\rho_x^4\le C/g^3,\qquad
    \max_l E B_l^2\le C_R'/g .
$$
前两式沿 $\phi_x$ 缩放，用邻站二次项和 $m\ge0$。第三式沿 $C$ 的一列分部积分，额外跳跃项至多 $C_R' g(E B_l^2)^{1/2}\max_x(E\rho_x^4)^{1/2}$。真实键 $b$ 任意并不改变这些界。由此[小曲率下界 (3)](clamp.md#小曲率邻域内的确定下界)保持，取 $v$ 为固定大盒 Green 列做分部积分时，$1-\cos(b_l+g B_l)$ 的期望只多 $O_R(g)$ 及原来小量的固定倍数。

具体对充分小的 $\delta>0$，令 $X\equiv db/(2\pi)\bmod1$，取固定半径 $R_0$ 的 $r_x$ 和 $h_x(X,m)$ 如[改写的核](clamp.md#改写为有统一上界的核)。于是 $u_x(b,m)\ge h_x(X,m)$。可在 (3) 将 $W$ 换为 $W_c=W(L,m;\mathscr C v)$ 再取 $v=u$，对该解不变。对一切实 $v$ 和任意实 $X$，
$$
  0<W_c\le
      \exp\left\{(a-4\kappa G_*+4\kappa\delta)g^2 T
          -(1-C_0g^2)\kappa g^2\|L\|^2-(L,m)
                          +C_0g^2(L,r)\right\} .                   \tag{4}
$$
$C_0$ 可依赖前述固定量。后续在这个映射上求导，微分后的附加因子只读 $X,m,L$ 和 $v$，所以保留 $L$ 的一切配对依然可用。原 $b$ 只在逐圈相位中另出现。
