# 定荷柱换一条线的条件 Ising 公式

研究推导，待复核。固定 $N\ge3$，取有限零场铁磁球面图，两个不同端点 $a,b$ 在同一连通分支。写 $z=X+\mathrm iY$，$U$ 是第三根实轴。对 $q\ge1$ 置
$$
      Z_q=\langle z_a^q\bar z_b^q\rangle,\qquad
      \langle\cdot\rangle_q=Z_q^{-1}
                    \langle z_a^q\bar z_b^q(\cdot)\rangle .
$$
$\langle\cdot\rangle_0$ 即通常零场期望。$\lambda_q$ 是此读数在 $r_i=|U_i|$ 整表上的边缘。它是正概率。给定表后的 $U$ 号是零场铁磁 Ising，键强 $J_e r_i r_j$。记 $C_r(i,j)$ 为该号图的二点，$K_e(r)=r_i r_j C_r(i,j)$，允许 $i=j$。定义
$$
       D_{ij}^q=\langle X_i X_j-U_i U_j\rangle_q,\qquad
       d_i^q=D_{ii}^q .
$$
同层极限的 $d_i^q$ 即[定荷态的正交轴差](rotation.md)。

## 相邻荷的两份记录

成立
$$
 \boxed{\quad
      Z_q/Z_{q-1}=2q\,\lambda_{q-1} K_{ab},\qquad
      d\sigma_q=\frac{K_{ab}}{\lambda_{q-1} K_{ab}}
                          \,d\lambda_{q-1}.
       \quad}                                                       \tag{1}
$$
存在 $\lambda_q$ 的样本 $r$ 与 $\sigma_q$ 的样本 $r^+$ 的耦合，满足
$$
      (r_i^+)^2=r_i^2+T_i\quad\text{同时对各点},\qquad
      T_i\ge0,\qquad \mathbb E T_i=\frac{2}{q}d_i^q .               \tag{2}
$$
$\sigma_q$ 是把 $q$ 条贯通线之一经 $U$ 轴取样所得的律，保留的其它 $q-1$ 条线仍用原荷平面。给任意原边 $e=ij$，
$$
 \boxed{\quad
      \frac2q D_{ij}^q
       =\mathbb E[K_e(r^+)-K_e(r)]
              + \int\partial_{J_e}\log C_{r^+}(a,b)\,d\sigma_q(r^+) .
       \quad}                                                       \tag{3}
$$
两项分别非负，第二项求导固定给定的整表。第一项的证明不要求 $\lambda_q$ 与 $\lambda_{q-1}$ 可单调耦合。对最近邻正方偶周期截面、固定正紧温区，在[斜率中点](null.md#荷间距与单点读数) $u_q$ 有统一上界且 $d_i^q$ 充分小的无限时间**柱极限**内，还有
$$
      \mathbb E[K_e(r^+)-K_e(r)]
                   \ge \frac{c}{q}(d_i^q+d_j^q)
                       \quad (i\ne j) .                            \tag{4}
$$
常数可依赖 $N$ 和所给的界，不依赖 $q$。这里对两头送远后的极限使用 (4)。在一般有限图上 (3) 仍成立。

## 指定一条线

先在 $XY$ 平面展角 Fourier 级数，荷标签只给端点的两个指定散度；给定各点的 $XY$ 半径和剩余坐标，角积分非负。余下作用中只有 $U$ 的号项接触这些号，因此 $\lambda_q$ 和条件号律如上。为证其余结论，使用[实色配对](../doubling/share.md#以开迹的不同访问点为权)。所有 $z_a$ 的腿只能接到 $\bar z_b$，故恰有 $q$ 条标号开迹，各给因子二。指定 $a$ 的第一枚标签，它在 $b$ 的伙伴均匀分布。要求该伙伴是第一枚，再把这对标签都改为 $U$，因子二改成一。于是
$$
       Z_q=2q\,\langle z_a^{q-1} U_a \bar z_b^{q-1}U_b\rangle .
$$
由条件号律得到 (1)。

给定全部无色配对，选择一条均匀的开迹；其余 $q-1$ 条仍取 $XY$ 块。各闭迹以平面权二、其余各轴权一独立取块。原来被选中的一条线也取 $XY$ 块，现在把它改到 $U$。对平方半径读数，只须以单点球面的 Dirichlet 律加各块的配对访问数为参数。确实给各块另乘非负整数次平方半径，只把对应块的升阶乘在原访问数后续乘，并把总参数的升阶乘放入分母。这直接由先积各块单位方向、再积平方半径得到。也适用于端点标签。

将被选一条线在 $i$ 的配对访问数先单独保留为一格 Dirichlet 参数，等于零就给确定零质量。其抽出质量即 $T_i$。原表将它并回 $XY$，新表将它并入 $U$，得到 (2) 的耦合。除指定线以外的其它线与闭迹位置在两张表间不变，这同[标记圈的整体移动](../center/erase.md#条件构造)使用相同的 Dirichlet 分割。

## 两枚观测腿

记 $\langle\cdot\rangle_+$ 为用 $z_a^{q-1} U_a \bar z_b^{q-1}U_b$ 的归一化读数。则
$$
             \langle U_i U_j\rangle_+
                  =\langle U_i U_j\rangle_q+\frac2q D_{ij}^q .
                                                                    \tag{5}
$$
为证，将 $\langle X_iX_j\rangle_q$ 展开为
$\langle z_i\bar z_j+\bar z_i z_j\rangle_q/4$。观测腿互配的部分正好是 $\langle U_iU_j\rangle_q$。其它配对必为 $i,j$ 分别接至两个不同的端点。以 $i$ 接 $a$、$j$ 接 $b$ 为例，在普通 $q$ 荷读数中可各选 $q$ 种端标签，$q-1$ 条剩余端线及两条相接线给 $2^{q+1}$，另有系数 $1/4$。在 $\langle\cdot\rangle_+$ 中必须选两枚 $U$ 端标签，只剩 $2^{q-1}$ 的收缩因子，但分母小到原来的 $1/(2q)$。合计比例为 $2/q$。反向相同。端点重叠时仍按标签计数。这给 (5)，也由 $i=j$ 得 (2) 的均值。

给定平方表，$\langle U_iU_j\rangle_+$ 是按 $r_a r_b C_r(a,b)$ 加权后，在号图中插入两枚端号时的 $U_iU_j$。它比原号图在同一表上的均值多出的正是 $\partial_{J_e}\log C_r(a,b)$。代入 (5) 得 (3)。第一项用逐点耦合及 Griffiths，第二项直接由 Griffiths。

## 对记录移动项的定量估计

在上述周期截面上取时间两端送远。有限窗内的 $r,r^+$ 边缘分别有极限。前者由第 $q$ 荷的首态给出，后者由[恰好达到奇隙的首态](rotation.md#正好达到奇隙的扇区)给出，端点在角及符号 Fourier 坐标下均与相应首态重叠非零。固定截面改变远处两头的处理不影响 $K_e$ 的极限，因为有限宽度的条件号图任一整层割在 FK 图上全闭的条件概率至少 $e^{-2\beta D}$，故远端影响一致趋零。因此 (3) 两项分别有极限，第二项可由差得到。

给定无色图，每点的半度记为 $k_i$，包括端标签。令 $T_j$ 为 (2) 一条线上抽出的质量。需要
$$
         \limsup \mathbb E [e^{k_i}T_j]\le C d_j^q/q
                          \qquad (i\sim j).                         \tag{6}
$$
此处右侧用极限值。实际上将 $i$ 的全部星边乘 $e^{1/2}$，原配分分母仍不变。由于 (5) 对任意这些星强成立，左侧的有限时间读数恰是
$$
 \frac2q\left\langle
 \left(\tfrac12|z_j|^2-U_j^2\right)
   \exp\left\{(e^{1/2}-1)\beta\sum_{k\sim i}s_i\cdot s_k\right\}
                                                    \right\rangle_q .
$$
根 $i$ 取在两端之间。送两端以后也可改用同截面、化学势 $u_q$ 的周期图再送时间周期到无穷。在有星边改动的一小段内，每个层乘子和竖边改动都保持荷，因而把偏移移至段外的局部规范正好给上式的原读数。周期长段由严格荷凸性选定同一个 $q$。在周期图用[固定窗的级数 (2)–(3)](window.md#全部次数的表示)，窗取根及全部邻点。零段项在正交平均下为零，余项中有界局部测试的总量至多是 $C(1/N-\langle U_j^2\rangle_{u_q})$。后一个括号趋于 $2d_j^q/N$。固定截面时 $u_q>0$，所以可令周期长到满足该处的非零绕段条件，得到 (6)。

记 $x=r_i^2,y=r_j^2$。号相关至少为 $\tanh(J_e\sqrt{xy})$ 且随两者不减。因此只变 $y$ 时，$K_e$ 的增加至少是 $c x$ 乘 $y$ 的增加量。两端一起变，得
$$
       K_e(r^+)-K_e(r)\ge c\,r_i^2 T_j .
$$
给定无色配对、染色及指定线后，两处的 Dirichlet 抽样独立，并且 $r_i^2$ 的条件均值至少为 $1/(N+2k_i)$。故有限柱上
$$
    \mathbb E[K_e(r^+)-K_e(r)]
          \ge c\,\mathbb E[T_j/(N+2k_i)] .
$$
用 (6) 对固定充分大的 $k_i$ 截断，丢掉的 $T_j$ 期望至多为总均值的一半。再互换两端即得 (4)。

这里换色给出的总量是 $2D_{ij}^q/q$。要比较真实温度下的两荷能量，仍有一项取自 $\lambda_q,\lambda_{q-1}$ 的记录变化。具体地两荷的标量键能差是
$$
      N(\lambda_q-\lambda_{q-1})K_e
                   +2(D_{ij}^q-D_{ij}^{q-1}).
$$
这是按 $XY$ 平面及其余 $N-2$ 根轴分开。式 (3) 控制的是 $(\sigma_q-\lambda_q)K_e$ 及条件号响应，不能将 $\sigma_q$ 换成 $\lambda_{q-1}$。
