# 每枚宏观圈经过的格点有同一份停留时间分布

**研究推导，待复核。** [全部真空圈的实际范围](../plateau/range.md)已在原图上给出每点带有界标记的结论，无需 W。[真空圈的实际像](../saturation/loop/range.md)另描述曲线极限的支撑。这里用两点 Schur 补给出一份变换域的证明，并将结论传到磁极点的增边图和未增边图的普通磁桥。每枚圈在一个点经过许多次也只计一次，读出本圈在该点的总实际时间。窗平均的极限分布是 $\operatorname{Beta}(1,N/2)$。

## 有限图

有限铁磁单位球面图，$N\ge2$，$\kappa=N/2$。假设每行边强和至多 $D$，允许非负自边，作用按 $\sum_{ij}J_{ij}s_i\cdot s_j/2$ 计。采用[真空圈强度和实际时间](../arrival/law.md)的单位。对每枚圈 $\gamma$ 记
$$
        T_i^\gamma=\text{该圈在点 }i\text{ 的全部实际时间},\qquad
        I_i^\gamma=\mathbf1_{\{\gamma\text{ 用过边并到过 }i\}} .
$$
自边也计为边。无边的零步圈全部 $I_i^\gamma=0$，仍保留其 $T$。写
$$
     K_{ij}=\langle z_i^2\bar z_j^2\rangle,\qquad
     z_i=s_i^1+\mathrm i s_i^2,\qquad
        \nu_\kappa(ds)=\kappa(1-s)^{\kappa-1}\,ds\quad(0<s<1).
$$
给非负点权 $H$ 及实多项式 $f$，置
$$
     Z_\gamma(f)=\sum_i H_i\left[
        I_i^\gamma f(T_i^\gamma)
            -(\kappa+1)T_i^\gamma\int f\,d\nu_\kappa\right].
$$
有仅依赖 $N,D,f$ 的常数，使
$$
 \boxed{\qquad
         \mathbb E\sum_\gamma Z_\gamma(f)^2
               \le C\sum_{ij} H_i H_j K_{ij}^{3/2}.
          \qquad}                                                    \tag{1}
$$
同一估计允许实权 $H$，将右端换成绝对值权。特别对 $f=1$，读的是[对角标记页](mark.md)出现的同一标定常数，这里对每一枚原真空圈单独成立。

也可直接取[两个点之间只有一枚共同访问时](../plateau/range.md#两个点之间只有一枚共同访问时)的有限图证明。它在 $\epsilon=1/4$ 时仍逐点给出 (1)，因这里只要 $H_4^{3/4}\le H_2^{3/2}$，不需在全格求和。点上全部边重数的固定阶矩由加倍这些边的强度控制，只用行和上界。故 (1) 的 $f$ 可换成逐点不同、绝对值至多一的 Borel 函数，甚至可按所引页保留该点整张降序时间表的读数并改用相应的系数。下述变换域计算保留了未取绝对值的乘子。

## 一枚圈的两处足迹

沿用[额外圈的变换](mark.md#额外圈)，置 $L=\operatorname{diag}(m)-J$，$A=L^{-1}$，总半径平方 $r$，核 $e^{-m\cdot r/2}$。以下 $\longleftrightarrow$ 表乘径向配分后作变换，再除去 $\det L^{-\kappa}$。固定 $i\ne j$，写
$$
        u=A_{ii},\quad v=A_{jj},\quad w=A_{ij},\quad
        p=w^2/(uv),\quad F=-\log(1-p).
$$
一枚圈同时经过两点的强度由两次容斥得到，命中一点而在另一点计时则只须删去前一点。于是
$$
 \begin{aligned}
   \mathbb E\sum_\gamma I_i^\gamma I_j^\gamma&\longleftrightarrow
                                                       \kappa F,\\
   \mathbb E\sum_\gamma I_i^\gamma T_j^\gamma&\longleftrightarrow
                                            2\kappa w^2/u,\\
   \mathbb E\sum_\gamma T_i^\gamma T_j^\gamma&\longleftrightarrow
                                            4\kappa w^2 .
 \end{aligned}                                                       \tag{2}
$$
确实第一式取 $\log\det L$ 及删点后的行列式的交错和，用逆阵主子式公式即可。第二式是 $2\kappa$ 乘 $A_{jj}$ 在删去 $i$ 以后的下降量。第三式是[同圈两时间](mark.md#二点的计算)。

取回 $r=\mathbf1$ 前，在第二行先乘 $r_i$，即对完整变换用 $-2\partial_{m_i}$，得
$$
       \mathbb E\sum_\gamma I_i^\gamma T_j^\gamma
            =(\kappa+1)\mathbb E\sum_\gamma T_i^\gamma T_j^\gamma
                         \qquad(r=\mathbf1).                        \tag{3}
$$
对第一行同理乘 $r_i r_j$。用
$\partial_{m_i} F=-w^2/v,\ \partial_{m_i}\partial_{m_j} F=w^2$，相减可知
$$
       \mathbb E\sum_\gamma
             (I_i^\gamma-(\kappa+1)T_i^\gamma)
             (I_j^\gamma-(\kappa+1)T_j^\gamma)
$$
在单位半径的值，等于下列乘子乘真空配分后逆变换在该处的值，再除以原径向配分，
$$
           4\kappa\left[
                  (\kappa^2uv+\kappa w^2)F-\kappa^2 w^2\right].     \tag{4}
$$
$F$ 的一次项恰被扣除。余下部分在 $p$ 的级数中非负，至多为常数乘
$$
                uv\,\frac{p^2}{1-p}
                          =\frac{w^4}{uv-w^2}.                     \tag{5}
$$
这里可以逐项比较逆变换。下面同时给出 (5) 中额外分母的估计。

## 两点 Schur 补和本点边数

消去 $i,j$ 以外的点，余下矩阵为
$$
     \begin{pmatrix}m_i-b_i&-\sigma\\-\sigma&m_j-b_j\end{pmatrix},
          \quad \Delta=(m_i-b_i)(m_j-b_j)-\sigma^2 .
$$
这里 $b_i,b_j,\sigma$ 与 $m_i,m_j$ 无关，都是边强和其它 $m_k^{-1}$ 的非负幂级数。具体地若 $C=V\setminus\{i,j\}$，则
$$
    \sigma=J_{ij}+J_{i,C} L_{C,C}^{-1} J_{C,j},\qquad
    b_i=J_{ii}+J_{i,C} L_{C,C}^{-1} J_{C,i},
$$
$b_j$ 类同。因而
$$
        p=\frac{\sigma^2}{(m_i-b_i)(m_j-b_j)},\quad
       uv-w^2=\Delta^{-1},\quad w=\sigma/\Delta.
$$
故 $p$ 与 $uv$ 有非负幂级数，$\det L^{-\kappa}$ 提出每点 $m_k^{-\kappa}$ 后也有。各项的逆变换非负，在半径紧盒上的收敛同[擦环展开](erasure.md#避开硬点的擦环)。

(5) 与 $w^4$ 分别乘 $\det L^{-\kappa}$，提出同一个 $\det(L_{C,C})^{-\kappa}$ 后，分别是
$$
              \sigma^4\Delta^{-\kappa-3},\qquad
              \sigma^4\Delta^{-\kappa-4}.
$$
对 $\sigma^4\Delta^{-\alpha}$ 按 $\sigma^2$ 展开，在 $i,j$ 取逆变换到半径一，含 $\sigma^{4+2l}$ 的项为
$$
      e^{(b_i+b_j)/2}\,
        \frac{\sigma^{4+2l}}
             {l!\,2^{2(\alpha+l)}\Gamma(\alpha)\Gamma(\alpha+l)} .
$$
所以前后逐项之比为 $4(\kappa+3)(\kappa+3+l)$。每份 $\sigma$ 都用到一枚从 $i$ 离开的边，故 $4+2l$ 不超过该项中碰到 $i$ 的边重数。以下把自边也按一枚算入总重数 $d_i$。

而 $4!2^4 w^4$ 是 $\langle z_i^4\bar z_j^4\rangle$ 的乘子，见[两枚圈与同点四荷](mark.md#两枚圈与同点四荷)。用 $\mu$ 表此非负展开的各项权除以原真空配分后的测度。由[同点抽取](../reconnect/exchange.md#同点双抽取也只付多项式)，
$$
             \int d\mu\le C K_{ij}^2,\qquad
                   \int (1+d_i)^4\,d\mu\le C_D.
$$
后式只须将碰到 $i$ 的全部边强加倍，新真空与旧真空的配分比至多 $e^D$，新四荷矩的绝对值至多一。Hölder 给
$$
                          \int(1+d_i)\,d\mu\lesssim_D K_{ij}^{3/2}.
$$
这就把 (4) 的逆变换估到 (1) 的要求。对角 $i=j$ 直接用 $\sum_\gamma I_i^\gamma\le 2 d_i$ 及 $\sum_\gamma(T_i^\gamma)^2\le1$，原真空下 $d_i$ 的均值由同样的加倍控制，$K_{ii}$ 是固定正常数。故已证 $f=1$。

## 同圈上两个点的高次时间

取整数 $h,k\ge1$。对同一处 $i\ne j$，
$$
  \mathbb E\sum_\gamma (T_i^\gamma)^h(T_j^\gamma)^k
     \longleftrightarrow
     \kappa\, 2^{h+k} h! k!
       \sum_{l=1}^{\min(h,k)}
           \frac1l\binom{h-1}{l-1}\binom{k-1}{l-1}
                        w^{2l}u^{h-l}v^{k-l}.                       \tag{6}
$$
这是在一枚圈的对数变换中给两处分别加 $s,t$ 的标记。除去只读一点的项，生成函数为
$$
       -\kappa\log\!\left(1-
                  \frac{st w^2}{(1-su)(1-tv)}\right) .
$$
取幂级数后用的是实际时间的一半，故有 $2^{h+k}$。

在单位半径取回时，(6) 的首项可换成
$$
                   c_h c_k\,\mathbb E\sum_\gamma T_i^\gamma T_j^\gamma,
       \qquad c_h=\frac{h!}{(\kappa+2)_{h-1}}
                      =(\kappa+1)\int s^h\,d\nu_\kappa(s),
$$
其中 $(a)_n$ 为上升阶乘，费用至多 $C_{N,h,k} K_{ij}^2$。余下 $l\ge2$ 的项也至多为此费用。为核对，以下把带 $\det L^{-\kappa}$ 的乘子按非负系数比较。在 $u^p v^q w^{2l}$ 的这种变换上作 $-\partial_{m_i}$，再除去配分因子，得到
$$
     (\kappa+p+2l)u^{p+1}v^q w^{2l}
                          +q u^p v^{q-1}w^{2l+2}.
$$
对 $m_j$ 有交换公式。在 $w^2$ 上依次作 $h-1,k-1$ 次这两种操作，保留 $w^2$ 的一项恰为
$(\kappa+2)_{h-1}(\kappa+2)_{k-1}u^{h-1}v^{k-1}w^2$。逆变换在单位半径下，全部操作只多乘 $2^{2-h-k}$，给出上面的系数。余下各项与 (6) 中 $l\ge2$ 的项，先用 $w^2\le uv$ 的逐项版，即 $uv-w^2=\Delta^{-1}$ 非负展开，全部由 $C u^{h-2}v^{k-2} w^4$ 支付。在 $w^4$ 上重复求导再只保留 $w^4$ 项，这份费用在单位半径就由常数乘 $w^4$ 支付。若 $h$ 或 $k$ 为一，根本没有余项。

因此对 $f(s)=s^h$，在异点上用 (6) 的 $h,h$ 及 $h,1$ 版本，扣去 $c_h T$ 后的乘积期望绝对值至多 $C K_{ij}^2$。对角用总时间一，零步圈仅在本点。若在定义 $Z_\gamma(s^h)$ 中把 $I_i^\gamma (T_i^\gamma)^h$ 暂换成 $(T_i^\gamma)^h$，上述计算给出了 (1)。换回时只涉及无边圈，每圈支在一点，平方和费用至多 $\sum_i H_i^2$。有限次线性组合再用 Cauchy 即证 (1)。

## 通过极点和带标记的增边

沿用[所有根一起求和](mark.md#所有根一起求和)中的三维最近邻、$\beta_*$、W、任意固定有限 $N\ge3$ 及可积二荷牛顿纪录。对原图或增边图，取非负光滑紧支窗 $h$，本节将 $H$ 一并取成
$$
                         H_i=\frac{h(i/R)}{R^3 b_R}.
$$
在增边图 $J'=J+(1-\delta)\ell\ell^{\mathsf T}$ 上先固定 $0<\delta\le1$，$\ell$ 为[磁极点](../arrival/polemode.md#固定增边参数)的非负磁窗。则
$$
              \boxed{\qquad \mathbb E\sum_\gamma Z_\gamma(f)^2
                           \longrightarrow0\qquad}                  \tag{7}
$$
对任意连续实函数 $f$ 成立，先送热力学再送格距。若需再送 $\delta\downarrow0$，可以用[磁极点的权](../arrival/puncture.md#两份多项式) $\delta H/c_h$，(7) 仍成立。

说明 (1) 所需的估计。原行和有界，增边部分的行和至多 $C/(R^3 g_R)$，由[普通增长](../twoplane/regular.md#结论)有界。对固定 $\delta$，有
$$
         \sum_{ij} H_i H_j K_{ij}\le C_\delta,\qquad
                \sum_i H_i^2=O((R^3 b_R^2)^{-1})\to0 .
$$
前者是[二荷高矩](../../large-charge/tensorhardy.md#结论)和[增边权高于一次的矩](../arrival/polemode.md#固定增边参数)，后者用[可积纪录 (1)](../polar/moment.md)中 $\rho<3/2$。此处 $K$ 是当前图的矩。还需它在 $|i-j|\to\infty$ 时一致趋零，$i,j$ 在所用窗内。只须在未增边热力学态中，令 $Y=\exp((1-\delta)|X_R(f_0)|^2/2)$ 为增边权，$f_0$ 为产生 $\ell$ 的母窗。与[一处平移平均](mark.md#两枚圈与同点四荷)同理，$Y$ 有高于一次的一致矩，且对任意固定平移的一次平均差趋零。所以可将
$\langle z_i^2\bar z_j^2 Y\rangle$ 中的两个点同时在固定的小格盒 $B_m$ 上平移平均。这个平均的自旋部分绝对值至多一，二阶矩在 $|i-j|\to\infty$ 时上极限至多
$$
             \frac{C}{|B_m|^2}
               \sum_{v,w\in B_m} (1+|v-w|)^{-4}.
$$
确实两份平均展开为四个双荷。逐枚从正标签用[根式交换 (1)](../reconnect/exchange.md#结论)与空表比较，得到由普通正负配对乘积的常数倍上控。存在跨越 $i,j$ 的连接时至少有一个普通二点趋零，无跨越时用[临界上界](../../continuity/endpoint.md#定理)即得所列数值。令 $m\to\infty$，再由 Hölder 得所需的一致趋零。于是对 (1) 的右端，距离有界的部分用 $\sum H_i^2$，距离足够大的部分用 $\sup K_{ij}^{1/2}$ 乘上面的二点和，给 (7)。

最后 $\mathbb E\sum_\gamma (\sum_i H_i T_i^\gamma)^2$ 有界，因[同圈两时间](mark.md#二点的计算)与 $\sum H_i H_j K_{ij}$ 成固定比例。用 $f=1$ 的结论，$\mathbb E\sum_\gamma(\sum_i H_i I_i^\gamma)^2$ 也有界。以多项式一致逼近 $f$ 即得连续函数版本。

## 原图的普通磁桥

在同一设定下，取原图一条普通 $\ell,\ell$ 桥，按实单轴磁窗方差一，故桥总质量为一。用 $I_i$ 表桥是否经过 $i$，零步桥也计，$T_i$ 为桥在该点的实际时间。对任意连续实函数 $f$，
$$
    \boxed{\quad
     \left\|\sum_i H_i\left[I_i f(T_i)
              -(\kappa+1)T_i\int f\,d\nu_\kappa\right]\right\|_2
                                     \longrightarrow0 .
            \quad}                                                  \tag{8}
$$
取固定 $0<\tau<1$ 作增边 $\tau\ell\ell^{\mathsf T}$，给增边留边种标记。限制整张真空图恰有一枚新增边。其权为 $\kappa\tau$ 除以增边配分比，因按[增边切开 (5)](../arrival/law.md#切开新增边)恰有一枚使用新增边的圈，切开即为所需原图桥。该权至少为 $\kappa\tau(1-\tau)^\kappa$，由[磁源上界](../arrival/polemode.md#固定增边参数)。切开不增删停留，桥的足迹与刚才的圈相同。由 (7) 保留此项即得 (8)。不同的非负光滑磁端窗可以先把两窗加起来再归一，展开后用非负性，得到相应的未归一式。

对任一固定 $c>0$，(7) 允许同时在每枚 $\sum H_iT_i^\gamma\ge c$ 的圈上取足迹加权均值，以 $\sum H_i I_i^\gamma$ 归一，均值对任意预选连续 $f$ 一致依概率趋于 $\int f\,d\nu_\kappa$。确实平方和控制最大误差，先对一再对 $f$ 使用。桥上同理。这只规定所看见各点的单点经验分布，不要求沿实际路径次序独立。
