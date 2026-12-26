# 正磁窗的二维小球概率

**原格估计，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，以复数写自旋 $z_x$ 和实双窗 $f$。取
$$
   X_L=\sum_{x\in Q_L}\mathbb E(s_0\cdot s_x),\quad
   B_L=(L^3 X_L)^{1/2},\qquad
             Z_L(f)=B_L^{-1}\sum_x\overline{f(x/L)}z_x.
$$
以下 $L$ 为正整数，$Q_L=[-L,L]^3\cap\mathbb Z^3$。允许任意有界紧支窗，其非零取值落在一只张角严格小于 $\pi/2$ 的闭锥里，且在某个开立方内 $|f|\ge c>0$。对任意实 $k\ge0$ 和任意另一有界紧支双窗 $g$，有
$$
 \boxed{\quad
      \sup_{b\in\mathbb C}
        \mathbb E\big[(1+|Z_L(g)|^k)
                 \mathbf1_{\{|Z_L(f)-b|\le\epsilon\}}\big]
                          \le C_k\epsilon^{2/3},
           \qquad 0<\epsilon\le1. \quad}                            \tag{1}
$$
常数对充分大的 $L$ 一致，只用锥角上界、立方大小、正下界、两窗上界及支撑范围。允许窗随格距变化。式 (1) **不需要标准柱曲率界**或单臂估计。方法只使用两层符号的独立性、[滑动红外上界](../../infrared/scale.md#结论与临界点)和[异组配对上界](../../os/cluster.md#结论)。不主张有内部簇或允许给定全部远自旋，那两项在另有柱曲率界时见[条件整密度](../screen/density.md)。

## 两组横截符号

设
$$
      S=\sum_{i\in I_1\cup I_2} a_i \sigma_i\in\mathbb R^2,\qquad
      D_h=\sum_{i\in I_h}\min(1,|a_i|^2/\epsilon^2).
$$
符号独立，两种取值概率各至少 $c_0>0$，两组跨组向量夹角的正弦绝对值至少 $c_0$，忽略零向量。则
$$
          \sup_b\Pr(|S-b|\le\epsilon)
                \le C(1+D_1)^{-1/2}(1+D_2)^{-1/2}.                 \tag{2}
$$
用 $\prod_{j=1}^2(\sin u_j/u_j)^2$ 的缩放上盖球指标，再作 Fourier 反演，右侧只须控制
$$
     C\int_{[-2,2]^2}
        \exp\left(-c\sum_i\sin^2(a_i\cdot v/\epsilon)\right)dv .
$$
确实每个有偏独立符号的特征函数绝对值有此上界。在 $D_h\ge1$ 的每组，按
$p_i=\min(1,|a_i|^2/\epsilon^2)/D_h$ 选一枚非零向量。两组抽选独立。由凸性，被积函数至多是各组所选因子
$\exp(-c\sin^2(a_i\cdot v/\epsilon)/p_i)$ 的乘积对抽选的均值，$D_h<1$ 的组可略去。取两枚所选向量的单位方向作坐标投影，Jacobian 下界一致。只有一组时补一条垂线。对每个投影，在固定有界区间内有
$$
        \int_{-C_0}^{C_0}e^{-c\sin^2(qt)/p}\,dt
                   \le C\sqrt p\max(1,1/q),\qquad q>0 .
$$
按 $\pi/q$ 分段，在每段用到最近零点距离的一次下界即可。取 $q=|a_i|/\epsilon$ 刚好给 $C/\sqrt{D_h}$。合并即得 (2)。

若要同时插入 $\big|\sum_i b_i\sigma_i\big|^k$，其中 $b_i$ 为任意复数，在原始公平符号下 (2) 的右端只须再乘 $C_k(\sum |b_i|^2)^{k/2}$。取 $\tau=(\sum |b_i|^2)^{1/2}$，非零时分别在实虚部用两种符号的实指数倾斜，参数 $1/\tau$。指数矩至多 $e^{1/2}$，因各点参数绝对值至多一，倾斜后两种符号概率仍有固定下界。用这四个指数控制幂即可。

## 小盒平方量

固定 $L$，可先在有限自由图内用[两色开边及独立簇符号](../screen/density.md#两批独立的簇符号)。给定两色振幅及开边，跨组独立的簇符号公平。以下只在固定有限个点上读自旋。自由耗尽时一并取这些点上的振幅和两色连通分区的联合聚点，保留独立符号表示以及所有二点、四点等式。这样不需要在无限图先定义跨无穷的簇号。

设 $1\le m\le cL$ 为整数，$c$ 足够小，在所选立方里按规则阵列放 $N=m^3$ 只边长 $\ell\asymp L/m$ 的格盒，互留与盒长可比的间距。可取相同整数边长，并令盒中心在格距 $\asymp\ell$ 的子格上。记
$$
       Y_j=\frac{L^3}{B_L \ell^3}\sum_{x\in \text{盒 }j} s_x^h,
       \qquad V=\mathbb E Y_j^2\asymp
               \frac{L^3 X_\ell}{\ell^3 X_L}\gtrsim m,              \tag{3}
$$
$h=1,2$ 任取一色。计数中同盒位移至少可取半盒，最后两式用滑动红外。在盒指标距离为 $u$ 时，同一个[两尺度点界](../../infrared/scale.md#结论与临界点)给
$$
          0\le\mathbb E Y_j Y_{j'}\le C V/(1+u).
$$
令 $\mathcal A$ 为振幅与两色连通分区，$Y_j=\sum_{i\in I_h} t_{ij}\sigma_i$，$t_{ij}\ge0$。置
$$
               S_k=\frac1N\sum_j\sum_{i\in I_h}t_{ij}^k.
$$
特别 $S_2$ 是 $N^{-1}\sum_jY_j^2$ 的条件期望。由配对界及条件期望收缩，
$$
 \begin{aligned}
       \mathbb E S_2&=V,\qquad
       \operatorname{Var} S_2
            \le\frac2{N^2}\sum_{jj'}(\mathbb E Y_jY_{j'})^2
                            \le C V^2/m^2,\\
       \|S_4\|_p&\le C_p V^2\qquad(1\le p<\infty).
 \end{aligned}                                                       \tag{4}
$$
第二行用 $\sum_i t_{ij}^4\le(\mathbb E[Y_j^2\mid\mathcal A])^2$，再用 Jensen 及同色配对。

## 大小簇的确定性分解

在 $Z_L(f)=\sum_i a_i\sigma_i$ 中，第一色的向量 $a_i$ 是 $\overline f$ 的非负组合，第二色是同类组合乘 $\mathrm i$。故满足 (2) 的角度条件。写 $A_i=|a_i|$，在每组有
$$
          A_i\ge \frac{c}{N}\sum_j t_{ij},\qquad
                W=\sum_i A_i^2=\mathbb E[|Z_L(f)|^2\mid\mathcal A].
$$
第一式来自锥内沿角平分线的正投影和所选立方上的下界，允许簇任意次离开又返回。由配对上盖及 Jensen，$W$ 的任意固定正阶矩一致有界。换成 $g$ 所得的 $W_g$ 也如此，$g$ 无角度或正性要求。

每色分别截在 $A_i=\epsilon$。大簇的数目至多 $D_h$，小簇的平方和至多 $\epsilon^2 D_h$。因此
$$
 \begin{aligned}
    S_2
        &\le
         \left(\sum_{i:\, A_i>\epsilon}\frac1N\sum_jt_{ij}\right)^{2/3}
                      S_4^{1/3}
          +\frac1N\sum_{i:\, A_i\le\epsilon}
                                    \left(\sum_jt_{ij}\right)^2\\
        &\le C(D_h W S_4)^{1/3}+C N\epsilon^2D_h .                 \tag{5}
 \end{aligned}
$$
和式只在本色取。第一项是一次与四次之间的 Hölder 插值。于是当 $S_2\ge V/2$ 时，
$$
                (1+D_h)^{-1}
                      \le C\left(\frac{WS_4}{V^3}
                                      +\frac{N\epsilon^2}{V}\right).
$$
设 $T=1+W_g^{k/2}$。在补事件用 Cauchy 和 (4)，得到
$$
       \mathbb E\frac{T}{1+D_h}
                 \le C_k\left(m^{-1}+\frac{1+N\epsilon^2}{V}\right).
                                                                    \tag{6}
$$
取 $m\asymp\epsilon^{-2/3}$ 且 $N\epsilon^2\lesssim1$。若 $\epsilon\ge L^{-3/2}$，可取整后满足 $m\le cL$，固定大 $\epsilon$ 取平凡界。由 (3)、(6)、插入权的 (2) 和跨组 Cauchy 即得 (1)。

## 单格尺度以下

仍在所选立方，取两批各有 $\asymp L^3$ 个点的子集，合起来没有相邻点。给出其余全部自旋后，两批各点独立，角密度正比于 $e^{v_x\cdot s}$，$|v_x|\le6\beta_\chi$。单点沿任意方向的特征函数在小参数 $u$ 处有 $e^{-cu^2}$ 上界，在 $u\ge c_0>0$ 处有 $\min(1-c',C u^{-1/2})$ 上界，见[单点高频估计](../screen/density.md#高频端)。这些上界用于绝对值。故任一批在 $Z_L(f)$ 中的条件二维密度上界为 $C B_L^2/L^3=C X_L$。确实以 $B_L$ 缩放 Fourier 变量后，小参数二维积分是 $O(L^{-3})$，其余部分由固定六点的衰减可积，别的点再给指数小量。

插入 $Z_L(g)$ 的矩时，将其写为给定其余自旋后的总条件均值加上两批各自的中心化波动。总条件均值的固定阶矩由 Jensen 一致有界，两批波动的条件固定阶矩由独立性及 $L^3/B_L^2\le1$ 一致有界。每一批波动单独插入时用另一批的密度界。故 (1) 的左端至多 $C_k\epsilon^2 X_L$。由 $X_L\lesssim L^2$，当 $\epsilon\le L^{-3/2}$ 时至多 $C_k\epsilon^{2/3}$，完成证明。

## 普通绝对矩的导数

由整体旋转，
$$
        M_L(f)=\mathbb E|\operatorname{Re} Z_L(f)|
                  =\frac2\pi\mathbb E|Z_L(f)|.
$$
在上述锥内的非零基窗 $f$ 上有
$$
      D M_L(f)[g]=\frac2\pi\operatorname{Re}\mathbb E
                     \frac{\overline{Z_L(f)}}{|Z_L(f)|}Z_L(g).        \tag{7}
$$
对任意有界紧支双窗 $g,h$，范数及支撑范围固定，$0<t<1$，有一致估计
$$
 \left|D M_L(f+th)[g]-D M_L(f)[g]\right|\le C t^{2/3}.              \tag{8}
$$
在可能取零的点可将单位向量约定为零并用 (7) 的右端，若 $f+th$ 有一个非零格点，单点条件密度已给通常导数。对极限也可只在两端皆合乎锥条件时读 (8)。

事实上单位向量的变化至多 $2\min(1,t|Z_L(h)|/|Z_L(f)|)$。在 $|Z_L(f)|\le t$ 用 (1)。在 $2^jt<|Z_L(f)|\le2^{j+1}t$ 用 $2^{-j}$ 乘带 $|Z_L(h)Z_L(g)|$ 权的 (1)，再求和，$|Z_L(f)|>1$ 用普通矩界。故 (8) 成立，沿直线积分给线性化余量 $O(t^{5/3})$，方向不必保锥。由 (1) 截掉零点附近及一致高矩，连续窗的聚点保留 (1)、(7)、(8) 和同一线性化余量。这些估计适用于[绝对磁化的一向比较](absolute.md)，物理窗值可限制在同一只锐角锥内，正线性组合仍保锥，两条线性独立的正色方向已够极化。
