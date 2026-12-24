# 任意外角的配分比与普通二点核的谱条件

研究推导，待复核。三维最近邻 XY，$0<\beta\le\beta_c$。只用自由极限 $\pi$ 的普通二点 $G_{ij}$，以及一个待测的任意 Gibbs 态 $\eta$。下面给出[路径配分比下尾](../../../ising-to-o-n/work/lee/phase/exterior.md#配分比达到给定阈值)的一个必要条件。它不需要考察未知态的无穷路，也无需预设某条边的期望符号。

## 结论

取逐点 $0\le t_i\le1$ 且在有限集以外为一。对 $\lambda=\pi,\eta$ 记
$$
  Z_\lambda(t)=\lambda\left(\exp\left\{
      \beta\sum_{i\sim j}(\sqrt{t_i t_j}-1)s_i\cdot s_j\right\}\right),
  \qquad V(t)=\log Z_\eta(t)-\log Z_\pi(t).
$$
这里每条边计一次。$V\ge0$，关于每个 $t_i$ 不增。假设有固定的 $a_i\ge0,C<\infty$ 使得
$$
                       V(t)\le C+\sum_i a_i(1-t_i)                  \tag{1}
$$
对所有这样的 $t$ 成立。其实只需对从某对最近邻出发的普通链首次抵达另一端以前可能留下的半径平方成立。定义
$$
         B(a)=\inf_{D\text{ 有限}}\;
           \sup_{\substack{F\text{ 有限}\\ F\cap D=\varnothing}}
             \left\|(\sqrt{a_i}\,G_{ij}\sqrt{a_j})_{i,j\in F}\right\|_{2\to2}.
$$
则
$$
                    \boxed{\qquad B(a)<2\ \Longrightarrow\
                                     \eta=\pi .\qquad}               \tag{2}
$$
若只要求一对近邻上的 (1)，还使用[单键的严格性](../../../ising-to-o-n/work/ising-ii/prism/strict.md#比值的差分)。若有异态，则任意满足 (1) 的表在任何固定窗外都须给出范数至少 $2$ 的上确界。常数 $C$ 任意，不进入谱条件。

一张总是可以使用的表为
$$
 b_i=\sup_t\frac{\beta}{2}\sum_{j\sim i}\sqrt{t_j/t_i}
            \left[\pi_t(s_i\cdot s_j)-\eta_t(s_i\cdot s_j)\right],
                     \qquad 0\le b_i\le9\beta^2 .                   \tag{3}
$$
下标表示相同的有限处重加权，先取 $t_i>0$。方括号由[任意外角比较](../../../ising-to-o-n/work/continuity/order.md#正边界的极端性与四单位电荷)非负。和就是 $-\partial_{t_i}V$。给定周围自旋，置 $H_i=\beta\sum_{j\sim i}\sqrt{t_j}s_j$。单份 $\partial_{t_i}\log Z$ 是条件导数
$$
        \frac{|H_i|}{2\sqrt{t_i}}
                 \frac{I_1(\sqrt{t_i}|H_i|)}{I_0(\sqrt{t_i}|H_i|)}
$$
的平均，介于零与 $|H_i|^2/4$ 之间，后者用 Bessel 级数。故 (3) 成立，积分给出 (1)。这个上确界允许每个点取不同的删弱历史。尚未证明它足够小。

## 一份普通链上累积的测试

记 $K^\lambda_{ij}(t)=\sqrt{t_it_j}\lambda_t(s_i\cdot s_j)$。对每个点 $i$，取 $J_{ik}=\beta\mathbf1_{i\sim k}/2$，单点圆盘分部积分给
$$
 \partial_{t_i}(Z_\lambda K^\lambda_{ij})
       =\mathbf1_{i=j} Z_\lambda+
                         \sum_k J_{ik}Z_\lambda K^\lambda_{kj}.       \tag{4}
$$
$i=j$ 时直接求导。左侧括号在 $t_i=0$ 时为零。下文用到 $\pi$ 的中心化之前的点积，故 $0\le K^\pi(t)\le G$ 逐项成立。

从 $x$ 出发，在当前点 $i$ 连续消耗 $t_i$。每一段消耗的长度 $d\ell$ 用 Lebesgue 测度，随后跳到 $k$ 时乘 $J_{ik}$。在 $y$ 处还允许不跳而在一段消耗后终止。所有时刻都要求 $t\ge0$。给一条从 $x$ 到 $z$、末点以不跳终止的有限路径，将逐点累计消耗写成向量 $\ell$，上述权合计记为 $F_{xz}(d\ell)$，不含配分比。这一核只用到 $J$，包括零跳的路径。由 (4) 的正项迭代，
$$
     \int_{\ell\le t} F_{xz}(d\ell)
                  \frac{Z_\pi(t-\ell)}{Z_\pi(t)}\le K^\pi_{xz}(t).
                                                                    \tag{5}
$$
这是全格上的有限路径和，不必证明无余项。另有首次抵达版，末点不消耗，先前各次不得在末点，右端仍用同一值，但积分内要再乘 $t_z$，即抵达时的对角元素。

在 $t=\mathbf1$ 取 $x\sim y$。首次抵达版除以 $G_{xy}$ 即[自由闭迹的前缀概率](../../../ising-to-o-n/work/lee/phase/exterior.md#用自由闭迹作为参考) $\mathbb P_{xy}$，在此情形有总质量一。实际上每次出发前当前值为 $t_i$，乘上 $r^2$ 时 $d\ell=2t_i r\,dr$，径向步权相对这里多 $\sqrt{t_k/t_i}$，这个比值已由 (4) 中两端的半径吸收。总质量的结论用三维无磁化时[自由流的有限轨道](../../../ising-to-o-n/work/infrared/sharpness/orbit.md)。以下 $\ell$ 都取第一次抵达时的表。

令 $A=\operatorname{diag}(a_i)$。对任意非负表及 $m\ge1$，
$$
      \frac1{m!}\,\mathbb E_{xy}\left(\sum_i a_i\ell_i\right)^m
         \le \frac{[G(AG)^m]_{xy}}{G_{xy}}.                          \tag{6}
$$
先对有限支撑的表计算。按消耗的总时间有序地选 $m$ 处，各乘所在点的 $a_i$，即得左式。把第一处以前作为 (5) 的一段，所在点为 $z_1$，选中的一刻终止。余下部分从 $z_1$ 的这个时刻重新开始。即使几次选取在同一段停留内，也只是把该段分成几段，变量替换的 Jacobian 为一，各段都用 Lebesgue 测度。配分比逐段相消，跳步权不改。最后一段用首次抵达版，各前段放开不遇 $y$ 的限制。由后向前用 (5) 和 $K^\pi\le G$，得到
$$
     G_{xz_1}a_{z_1}G_{z_1z_2}\cdots a_{z_m}G_{z_my}
$$
的未归一上界。相加即得。一般表只需单调收敛。

由正半定性，若 $a$ 的支撑在有限集 $F$ 内，写 $\rho=\|\sqrt A G\sqrt A\|$，则
$$
               [G(AG)^m]_{xy}\le \rho^m\sqrt{G_{xx}G_{yy}}=\rho^m .
$$
确实只需在 $F\cup\{x,y\}$ 上把 $G$ 开方，在两端之间留 $(\sqrt G A\sqrt G)^m$，其底阵范数也是 $\rho$。故指数矩满足
$$
   \mathbb E_{xy}\exp\big(\lambda\sum_i a_i\ell_i\big)
        \le 1+ \frac1{G_{xy}}\frac{\lambda\rho}{1-\lambda\rho}
                 \qquad(0\le\lambda\rho<1).                          \tag{7}
$$
只要有统一范数上界就可去掉有限支撑。

## 与配分比的下尾合用

取 $B(a)<2$，选有限 $D$ 使其外全部有限阵的范数都至多某个 $\rho<2$。在 $D$ 内每一项 $\ell_i\le1$，所以由 (1)、(7) 可得
$$
                      \mathbb E_{xy}\exp[V(\mathbf1-\ell)/2]<\infty .
$$
而[配分比达到给定阈值 (7)](../../../ising-to-o-n/work/lee/phase/exterior.md#配分比达到给定阈值)给每个 $s>0$
$$
   \mathbb P_{xy}(V(\mathbf1-\ell)\ge s)
       \ge \tfrac12(1-\eta(s_x\cdot s_y)/G_{xy}) e^{-s/2}.
$$
因此 $\eta(s_x\cdot s_y)=G_{xy}$。这就证明了 (2)。

## 利用严格幂

取[磁化起点的严格幂](../xy/endpoint.md)给出的 $p>1$，于是 $G_{ij}\lesssim\langle i-j\rangle^{-p}$。下列条件中任一项都给 $B(a)=0$。

* 有 $0<\delta<p$，使得
  $$
       \lim_{L\to\infty}\sup_{z,\ r\ge1}
          \frac{\sum_{i\in(z+Q_r)\setminus Q_L}a_i}{r^{p-\delta}}=0 .
  $$
* 有 $1\le q<3/(3-p)$，使得 $\sum_i a_i^q<\infty$。

第一项以 $\sqrt{a_i}$ 为 Schur 测试向量，略去零坐标。在以 $z$ 为中心的二进壳求和，$Q_L$ 外的范数至多为条件中的上确界乘 $C\sum_{j\ge0}2^{-j\delta}$。第二项由 Hölder 推出第一项。特别是 (3) 的表若只在一条直线附近有显著值，且沿直线趋零，例如 $b_i\le c_i(1+\operatorname{dist}(i,\mathscr L))^{-2-\delta}$、$c_i\to0$，便排除不同的 Gibbs 态。这个检验要求控制有限处删弱后的亏损，不能只代入未改图上的 $D_{ij}$。
