# 有时间厚度的磁壳与整片外部乘子交换

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。假设非零全格距磁场极限和一圈的[低能板界 (H)](time.md)，只用该取向以其横轴为时间。设 $A$ 为真整层正转移，$H=-\log A$，$P_E=\mathbf1_{[0,E]}(H)$。用[径向磁壳](dress.md)及最内球，记
$$
       w=16M,\qquad S=B_w(V_M),\qquad
       U_b=P_{8/b}\,e^{wH}S e^{wH}\,P_{8/b}.
$$
$V_M$ 是跨多层的真实插入。指数正号只在指明的低能段上使用，撤去空转移后以壳心为共同时间零。磁单位仍记为 $c_M$，即 [壳定义](dress.md)中的 $a_M$。

取 $D$ 为外部磁准备的留白尺度，$\mu=M/D\to0$，$0<\eta<1/16$ 固定。取
$$
       d=1005\,2^j\asymp D\mu^{5/9},\qquad
       b=d\mu^\eta,\qquad Q=P_{4/b}.
$$
整数舍入取最近下邻，故 $M\asymp d\mu^{4/9}$，$d\gtrsim\mu^{-4/9}$，$b\gtrsim d^{\,1-9\eta/4}$。对任意时间零面上仅依赖 $Q_{2d}^{\rm sp}$ 外自旋的有界乘子 $Y$，定义
$$
     Y_b=\int k(s/b)e^{\mathrm i sH}Y e^{-\mathrm i sH}\,\frac{ds}{b},
           \qquad
     \chi(\omega)=\int k(t)e^{\mathrm i t\omega}\,dt .
$$
$\chi$ 为固定光滑函数，支在 $(-1,1)$。$Q_{2d}^{\rm sp}$ 表示空间方窗。则对每个 $N>0$，
$$
 \boxed{\quad
       \|Q[U_b,Y_b]Q\|\le C_{N,\eta,\chi}\mu^N\|Y\| .
 \quad}                                                             \tag{1}
$$
另有
$$
                \|U_b\|\le C,\qquad
                \|U_b\mathbf1\|\le C (M/b)^{5/2} .                   \tag{2}
$$
第一式来自[壳的粗板界 (6)](cut.md#一圈和任意方向的磁腿)，第二式先给一侧补 $\lfloor b\rfloor$ 步，再用[单壳真空向量 (2)](edge.md#两个不同法向的资料)。撤去这些转移的代价是固定常数。以下设 $\|Y\|\le1$。$Y_b$ 最多转移 $1/b$ 的能量，见[实时间能带](../../ising-iii/band.md#固定能量转移)。因此在 (1) 左侧，各项的中间截断可换成任意 $\ge5/b$ 的值。

需要处理两种宽度。固定充分小的 $\delta>0$，可依赖 $N$。若 $\mu<d^{-\delta}$，用薄板的复时间插值。另一区间 $\mu\ge d^{-\delta}$ 中，$M$ 相对于 $d$ 不一定有严格幂次的缩小，必须避免把未归一化磁壳的上确界乘在时间滤波尾上。

## 厚度有严格幂次余量

此时 $w\le C d^{1-4\delta/9}$。先对每个固定壳位置分开读时间零的一圈与这一枚磁腿，二者分别是中层乘子和一侧经典记录。按[带记录插值 (2)–(3)](../action/moving.md#几何)，再乘回系数并按壳求和，得到 $|z|\le c_0 d$ 上的全纯算子 $F(z)$，范数至多 $C d^{C'}$。在实部正负两侧各一个固定比例内盘上，误差至多 $e^{-c d}$，对应公式是
$$
 \begin{aligned}
  F_+(z)&=A^{d-z-w} S A^{z-w}Y A^d,\\
  F_-(z)&=A^d Y A^{-z-w} S A^{d+z-w}.
 \end{aligned}                                                       \tag{3}
$$
原文外侧板的额外厚度在此填空转移。上确界只多 $C M^3/c_M$，是固定多项式，正由本段的幂次余量允许。正负半边分别在 $\pm\Re z>w$ 有 (3) 的有界全纯表达。在以 $\Re z=\pm w$ 为直边的半盘中挖去上述内盘，由两常数定理在
$$
        \Re z=\pm b,\qquad|\Im z|\le c_1d
$$
有 $\|F-F_\pm\|\le C d^{C'}e^{-c_2 b}$，$c_1$ 固定充分小。确实内盘的调和测度在这些点至少为 $c b/d$，用[半盘估计](time.md#等时间处的一条复直线)即可。$\mu$ 充分小时 $w\ll b\ll d$。

将 $F$ 两端分别乘 $Q e^{(d-z)H}, e^{(d+z)H}Q$，得到 $G(z)$。在 $|\Re z|\le b,|\Im z|\le c_1 d$，费用至多 $C e^{C d/b}$。写 $S^\circ=e^{wH} S e^{wH}$，此记号仅用于两端均截能或由相邻热段抵消正幂的表达式。在两竖边上相应近似式为
$$
                  Q S^\circ e^{-zH}Y e^{zH}Q,\qquad
                  Q e^{-zH}Y e^{zH} S^\circ Q.                       \tag{4}
$$
对 $|s|\le c_1d/2$，以
$$
                 \frac1{2\sqrt\pi b}
                  \exp\!\left(\frac{(z+\mathrm i s)^2}{4 b^2}\right)
$$
乘 $G(z)$，沿矩形积分。两横边及将 (4) 在竖边补至无穷远的费用至多
$C d^{C'} e^{C d/b-c(d/b)^2}$，长边误差至多 $C d^{C'} e^{C d/b-c b}$。因 $d/b=\mu^{-\eta}$、$d\le\mu^{-1/\delta}$ 且 $b\gg d/b$，这些代价均可取为 $\mu$ 的任意幂。

竖直积分的谱乘子把 $Y$ 换成
$$
           Y_b^G(s)=\int_{\mathbb R}
               e^{-t^2/(4b^2)} e^{\mathrm i(s+t)H}Y e^{-\mathrm i(s+t)H}
                                    \frac{dt}{2\sqrt\pi b}.
$$
具体先在 (4) 的中间谱把能量截到 $A_0/b$。有限能量时移动积分线到虚轴即得此式。撤去截断的误差在两条原竖线上由 $e^{-(b-w)A_0/b}$ 及 (2) 之前的 $\|S\|\le C$ 控制。取 $A_0=\mu^{-\eta}$，既有任意幂小的误差，又有 $A_0 w/b\le C$。所以 $U_b'$ 表示把 $U_b$ 两端截断换成 $P_{A_0/b}$ 时，$\|U_b'\|\le C$ 且
$$
                    \|Q[U_b',Y_b^G(s)]Q\|\le C_L\mu^L
                              \qquad(L>0).
$$
用 $\chi(\omega)e^{\omega^2}$ 的逆 Fourier 核在 $s/b$ 上再平均即得 $Y_b$。在 $|s|>c_1d/2$ 的尾上使用两个算子的一致范数即可。最后恢复 $U_b$ 的截断，得到 (1)。

## 接近同一尺度时逐枚交换

现在 $\mu\ge d^{-\delta}$。取整数 $J>N+1$，令 $\delta(J+4/9)<1/16$。删去壳上第三坐标绝对值 $\tau<\mu^J M$ 的项，其数目至多 $C\mu^J M^3$，因 $\mu^J M\gtrsim d^{15/16}$。由[互离乘子 (1)](cut.md)，每项连同一圈而未除磁单位时，压到两端 $P_{8/b}$ 的代价至多 $C M^{-3}c_M$。确实两点距离与 $M$ 可比，外能量 $O(1/b)\ll1/M$，撤去空步数至多 $2w$。故整个删去部分在 (1) 中只付 $C\mu^J$。以下有
$$
                  d^{15/16}\lesssim\tau\le M\ll b .                 \tag{5}
$$

写 $W=X(0)$，$Z=s_y^i$ 表示把壳上一条磁腿沿时间移到零层，只保留它的空间坐标。对一个次序，撤去空步后是 $W A^\tau Z e^{\tau H}$。另一次序取伴随即可。在 (1) 的两端 $Q$ 内有恒等式
$$
 \begin{split}
 Q[W A^\tau Z e^{\tau H},Y_b]Q
    &=Q[W,Y_b] A^\tau Z e^{\tau H}Q\\
    &\quad+Q W A^\tau [Z,\widetilde Y_b] e^{\tau H}Q,\\
                 \widetilde Y_b&=e^{\tau H}Y_b e^{-\tau H}.
 \end{split}                                                        \tag{6}
$$
最后一个算子仍以频率滤波定义，乘子为 $e^{\tau\omega/b}\chi(\omega)$，有共同紧支及一致的任意阶导数界。带宽使 (6) 中不受热步抵消的正幂只在 $5/b$ 以内。

以下分别估计这两种滤波。令 $K_b$ 表示相应的时间核，乘一个固定光滑截断 $\rho(s/d)$，在零邻域为一，支在 $|s|<c_3d$。写两部分所得算子为 $Y_{\rm in},Y_{\rm tail}$。

**近段。** 对 $B=W$ 或 $Z$，
$$
          \|P_\lambda [B,Y_{\rm in}]P_\lambda\|\le C_L d^{-L},
                     \qquad\lambda=d^{-3/4},\quad L>0 .             \tag{7}
$$
用[短实时间的滤波 (1)](../intersect/local.md#从高斯滤波恢复短时间试验)或[方窗外部交换](../action/unit.md#原格结论)。中心与外部的距离为固定正比例 $d$，因为 $M/d\to0$。将 $B$ 在实时间上先按 $d^{5/8}$ 的宽度滤波，取紧支光滑谱窗在零邻域为一。记 $\alpha_s(B)=e^{\mathrm i sH} B e^{-\mathrm i sH}$。那么 $\alpha_{-s}(B)$ 的这一滤波与 $Y$ 的交换子在两端任一充分小的固定能带内为 $O_L(d^{-L})$，对 $|s|\le c_3d$ 一致。用它替换
$$
       \int K_b(s)\rho(s/d)
            P_\lambda\,\alpha_s\big([\alpha_{-s}(B),Y]\big)
                 P_\lambda\,ds
$$
中内层的 $\alpha_{-s}(B)$。替换误差可将卷积移到外层的核和两个低能酉上。这个算子值测试的 $l$ 阶导数的积分范数至多 $C_l(b^{-1}+d^{-1}+\lambda)^l$。滤波核除零次外各矩为零，故 Taylor 余项代价
$C_l[d^{5/8}(b^{-1}+d^{-1}+\lambda)]^l$ 为任意幂小，证明 (7)。在 (6) 里的 $A^\tau$ 紧靠交换子的另一端；由 (5)，那里超过 $\lambda$ 的部分为 $O(e^{-c d^{3/16}})$。所以近段按壳求和再除以 $c_M$ 仍为任意幂小，这里只须支付 $d$ 的固定多项式。

**远尾。** 此处不能将 $M^3/c_M$ 直接乘进尾界。以
$\Pi_j=\mathbf1_{\{j\le\tau H<j+1\}}$ 分带。对任意 $l,L$，
$$
 \begin{aligned}
       \|\Pi_j Y_{\rm tail}\Pi_k\|
                       &\le C_{l,L}\mu^L(1+|j-k|)^{-l},\\
       \|\Pi_j W\Pi_k\|&\le C(1+j+k)^3\tau^{-3},\\
       \|\Pi_j Z\Pi_k\|&\le C(1+j+k)^2 c_\tau .                     \tag{8}
 \end{aligned}
$$
第一行用 $d/b=\mu^{-\eta}$ 和核的一致 Schwartz 界，$m$ 阶导数的积分范数至多 $C_{m,L} b^{-m}\mu^L$。两端酉先去掉 $j/\tau,k/\tau$ 的相位，再按残余频差 $(j-k)/\tau$ 分部积分，因 $\tau/b\le1$ 即得。后两行用 (H)、[单磁腿板界 (3)](../action/transfer.md#不用物理能带宽度依赖的常数)及两尺度比较撤去热步。在 $Q$ 上可取 $j=0$。展开 (6)，一处中间指标有 $e^{-j}$，另一指标或者由 $Y_{\rm tail}$ 接到外端，或者由它接到已有指数的这一带。取 $l$ 足够大求和，得到
$$
                  C_L\mu^L \tau^{-3} c_\tau
                   \le C_L'\mu^{L-5J} M^{-3} c_M .
$$
最后用 $\tau\ge\mu^J M$ 及 $c_\tau/c_M\le (M/\tau)^{3/2}$。按每个壳的 $O(M^3)$ 枚位置加和并除 $c_M$，选 $L> N+5J$ 即得 (1)。

这个交换式只需整个外部有界乘子的一次任意频率窗，未在高能上给时间厚块的无截断逆转移定义。
