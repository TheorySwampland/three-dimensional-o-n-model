# 中间正场的格距依赖检验

**条件推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$，假设[非零全格距磁极限](../normalization.md)及[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。写 $a_s^2=G_\infty(0,s e_1)$，$G_\infty$ 为零场单分量核。仍以 $L(s)=\exp(C\sqrt{\log(2+s)})$ 表示[单簇接触](touch.md)所用的次幂函数，常数可逐次加大。

设 $R\ge s\ge1$，$J=R/s$，在 $Q_{9R}$ 内格边完整。取
$$
 \begin{gathered}
 u,v\ge0,\qquad
 \operatorname{supp}u\subset Q_R,\quad
 \operatorname{supp}v\subset Q_{8R-1}^c,\qquad l=u+v,\\
 w=(s^3 a_s)^{-1}\mathbf1_{Q_{6R}\setminus Q_{2R}},\qquad
 T=K_{l+w}(u,v).
 \end{gathered}
$$
场先取有限支撑及有限强度，最后允许两端向硬钉扎取极限。则对每个固定 $k>0$ 有
$$
             \boxed{\qquad T\le C_k\big(L(s)/J\big)^k .\qquad}      \tag{1}
$$
$L$ 中常数可取成**与 $k$ 无关**。对[中间正场检验](../wall.md)的混合压强也成立，由[正场压强的曲率界](../risk/background.md)。可在任意包含 $Q_{9R}$ 的有限自由图证明，然后取极限；亦允许把外端放在 $Q_{8R}$ 的最外层而不保留更远的点。

例如，$s=\lfloor R\exp(-A\sqrt{\log R})\rfloor$，固定 $A$ 充分大，则中间场的剂量在 $1/(R^3 a_R)$ 单位下至多 $\exp(C'\sqrt{\log R})$，而 $T$ 趋零的速度快于 $\exp(-b\sqrt{\log R})$，任意 $b>0$ 均成立。这里剂量随格距增加，尚未取得先送格距再增加剂量的检验。

## 两硬端转到第二轴

用[正交场取样](orthogonal.md#测度比较)。记 $\mathbb E_\perp$ 是场项 $X_w+Y_l$ 下的平均，$N$ 是实色配对中从 $u$ 到 $v$ 的路径数。第二色 FK 切换中，把 $l$ 的场边接到同一固定正号 $\partial$，由
$$
          S=\sum_i w_i |Y_i|\mathbf1_{i\leftrightarrow\partial}
$$
读取与 $\partial$ 相接的簇。写 $D=K_{l+w}(l,w)$，$T_0=K_l(u,v)$。两者均有统一上界，这是[曲率分片](../../lee/series.md#串联与分片)及 Rayleigh 比较。$l$ 在内外两片，分别只需给靠近 $w$ 的有界片计费，其余可接到最近的隔层并钉住。

以下用到
$$
     T\le\mathbb E_\perp N,\qquad
     \mathbb E_\perp N^m\le C_m T\quad(m\in\mathbb N,\ m\ge1),
                  \qquad \mathbb E_\perp S\le C.                   \tag{2}
$$
第一、三项由[被标记的正交场路径](orthogonal.md)。估计任意阶时，可先在两端和中间场均沿第一轴的同向图中标一条贯穿，质量为 $T$。逐条再标其它互异的贯穿，在任何余振幅下，每条至多付 $T_0$，因为可先撤去 $w$，再放大两端曲率。由[指定不同开路](../arm/distinct.md)的阶乘矩展开，$m$ 次幂至多 $C_m T$。改为正交场只保留 $l$ 与 $w$ 没有配对的项，归一费用至多 $4^D$。

## 正交场中固定号簇的高矩

每一固定奇数 $n\ge3$ 有
$$
                \mathbb E_\perp S^n
                    \le \exp(C_n\sqrt{\log(2+J)}).                  \tag{3}
$$
令 $B$ 为中间场中的任意格盒，$w_B=w\mathbf1_B$，相应的 $S$ 记为 $S_B$。定义
$$
            m_B=E_\perp Y_{w_B}=E_\perp S_B .
$$
将 $B$ 分成同大小子盒，任取 $n$ 座两两不相邻的子盒 $B_j$。先得
$$
              E_\perp\prod_{j=1}^n S_{B_j}\le
                   E_\perp\prod_{j=1}^n Y_{w_{B_j}}\le C_n .       \tag{4}
$$
第一步用簇号独立，保留都通固定号的项。第二步按横色真路逐次抽取每枚显式标签，它可配到另一枚显式标签，也可配到 $l$ 场。对任一余振幅，把 $l$ 也转到第一轴后，单条受指定的路径测度至多差一因子 $4^D$。确实路径权中两个配分分别改成同向，分子只增，分母按[正交代价](orthogonal.md)支付；若连到 $l$，取走对应的一枚场副本，标记端的因子不变。于是显式标签间的路用 $4^D K_{p,l+w}(w_{B_i},w_{B_j})$ 上界，连场的路用 $4^D K_{p,l+w}(w_{B_i},l)$ 上界，其中 $p$ 是当前振幅，端标签带相应振幅。前者由[两块的标签界 (4)](touch.md#分离的场标签)一致有界，后者可由曲率单调性付 $4^D D$。

小盒 $B$ 边长至多 $s$ 时，同样有 $E_\perp S_B^n\le C_n$，这里对 $(Y_{w_B})^n$ 展开即可。显式标签间的路可付 $4^D G_\infty(w_B,w_B)\le C$，其余不变。于是按[单簇分格](touch.md#以一阶接触权归一的分格)，若 $A_m$ 表示边长 $s b^m$ 内 $E_\perp S_B^n$ 的上确界，分成 $b^3$ 块会出现系数 $b^3$。为消除此系数，需在以上两个界中保留**第一条通 $l$ 的路**。说明如下。

在每份实际配对中因 $n$ 奇，必有一枚显式标签配到 $l$，按编号并界选出一枚，先抽此路，保留实际正交图。对 $w_{B_j}$ 这一枚，精确总权就是 $m_{B_j}$。再用上段的一致方法去估计其余 $n-1$ 枚。于是 (4) 可用 $C_n\sum_j m_{B_j}$ 作右端，小盒上界也可写作 $C_n m_B$。用 $\widetilde A_m$ 表 $E_\perp S_B^n/m_B$ 的上确界，零分母作零。对边长 $sb^m$ 的母盒分格，
$$
           \widetilde A_m\le C_n b^{3(n-1)}
                          +(54n)^n\widetilde A_{m-1}.
$$
$m_B$ 对子盒可加，故无需 $b^3$ 因子。容许盒跨出场的支撑。取 $b=\lceil\exp\sqrt{\log(2+J)}\rceil$，最外盒包住全部中间场，再用 (2) 的第三项即得 (3)。

## 路径经过的每一处都有接入质量

按 $N$ 偏置并标出一条贯穿，给定该路 $\gamma$ 与余振幅。用[路径及原簇的联合律](orthogonal.md#根簇的代价)，原簇含整条 $\gamma$。若 $s$ 充分大，取 $d=\lfloor\epsilon s\rfloor$，$\epsilon>0$ 充分小固定。对路径上任一距原点在 $[3R,5R]$ 的点 $b$，有
$$
 E_\perp\big[|Y_z|\mathbf1_{z\leftrightarrow\partial}
                     \mid\text{标出的贯穿及余振幅}\big]
                    \ge a_s/L(s),\qquad z\in Q_d(b).               \tag{5}
$$
这里实际只需在 $z+Q_{C_1d}$ 内接到所选路径，$C_1$ 固定充分大。

与[给定开路后的接通 (6)](touch.md#给定一条已抽路径后的接通)相比，变化仅是局部盒内仍有纵场 $w$。在该文的孔域 $\Omega$ 内，孔处硬钉场为 $u'$，外部硬钉场为 $v'$。实际的非负横场 $l$ 位于该盒远处，撤去只降低横向绝对值和开边。故 (7) 的比较图现在取纵场 $h'=u'+v'+w|_\Omega$。由 Ward、横向核随非负场递减及钉扎单调，
$$
 K_{h'}(z,u')\ge m_z(h')-m_z(v')-m_z(w|_\Omega)
       \ge c a_d-W_{\lfloor C_1d\rfloor-2}
             -C\frac{(C_1d)^3 a_{\lfloor C_1d\rfloor}^2}{s^3 a_s}.
$$
第二个不等式首先用在孔上有一条线段投影的[正场下界](../channel/filament.md#内端有线段时的-ward-下界)，最后一项用全格普通二点求和。先选 $C_1$ 大，再选 $\epsilon$ 小，由 $a_s$ 的正规变化及 $3-2\Delta>0$，末两项之和可小于首项一半。对 $u'$ 单独计权应用[接触概率 (2)](touch.md#横向-fk-簇上的纵场权)，末边补开与该页证明相同，得 (5)。在正交图中末边使用实际余图及相应的独立补开即可，因横场只在局部盒外，绝对值及边的条件比较照旧成立。

沿路可按最大范数选 $\gtrsim R/d$ 个这样的点，使 $Q_d(b)$ 两两分离，故 (5) 给
$$
                      E_\perp[N S]\ge c J T/L(s) .                 \tag{6}
$$
对有界小 $s$，每过一层在路上选择一个点，原图该点的 $|Y|$ 条件均值有统一正下界，仍得 (6)。

最后以共轭指数 $n/(n-1),n$ 结合 (2)、(3)、(6)，$n$ 为任意固定奇数至少三，得到
$$
                 T\le C_n (L(s)/J)^n
                            \exp(C_n\sqrt{\log(2+J)}) .
$$
若 $J\ge L(s)^2$，用指数尾之外的 $J^{n/2}$ 吸收最后一因子，令 $n\ge2k$ 即可。若 $J<L(s)^2$，用 $T\le T_0$。故将原 $L$ 换成平方后得到 (1)，所选新 $L$ 不依赖 $k$。
