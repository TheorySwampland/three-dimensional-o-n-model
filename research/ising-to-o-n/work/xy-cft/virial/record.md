# 超一次增长纪录上的非高斯正下密度

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$，不设有序阈值与之相等。设
$$
 \begin{gathered}
 G(x)=\langle z_0\bar z_x\rangle,\quad X_s=\sum_{x\in Q_s}G(x),
 \quad R_j=2^j,\quad x_j=\log_2 X_{R_j},\quad y_j=x_j-x_{j-1},\\
 S_j=\sum_{x\in Q_{R_j}}z_x,\qquad
          d_j=1-\frac{\langle|S_j|^4\rangle}
                           {2\langle|S_j|^2\rangle^2}.
 \end{gathered}
$$
存在 $\eta,\epsilon,c>0$，使
$$
 \boxed{\quad
  \liminf_{n\to\infty} \frac1n
    \#\{1\le j\le n:\ d_j\ge\epsilon,\quad
                x_j-x_i\ge(1+\eta)(j-i)\ \ (0\le i\le j)\}\ge c .
       \quad}                                                        \tag{1}
$$
这里的内尺度一直到一格，四点下界与回看长度无关。对比[固定长度的回看 (2)](../../non-gaussianity/recurrence/window.md)，以下把[弱端自选集合](adaptive.md)放回同一条首越预算。最后一节说明原格单层的结论。

## 长段只需一个历史量

固定 $0<\alpha<1/4$，写
$$
       D_j=\max_{0\le i\le j}\{(1+\alpha)(j-i)-(x_j-x_i)\}.
$$
按[磁场律的平移表](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)，补入紧化到 $[0,\infty]$ 的 $D$，保留 $y$、磁场律及全矩。取末端 $n$ 为 $5/4$ 纪录的任意前缀序列，每个前缀在 $1,\ldots,n$ 上均匀取根，令 $\nu$ 是任一平移经验极限。$\lambda$ 为 $y_0$ 关于不变事件族的条件均值，$0\le\lambda\le2$，$\mathcal P$ 为零号磁场非高斯的事件，$I=\{D_0=\infty\}$。两事件平移不变。由 $D_n=0$ 和[有界增量的积分公式 (3)](../../non-gaussianity/selection/power.md#三个最大值逃向无穷时的均值)得
$$
       \int_I(1-\lambda)\,d\nu=-\alpha\nu(I),\qquad
                 \lambda\ge1+\alpha\quad\text{在 }I^c\text{ 上}.      \tag{2}
$$
后式由 $D_0$ 对任意有限回看的下界除以该长度并取向后遍历平均。

在 $H=I^c\cap\mathcal P^c$ 的典型表上可以逐段使用[长段保留率 (2)](../../non-gaussianity/selection/shift.md#从极限表回到有限段)。具体说，先限 $D_0<C$，给定 $\tau>0$，选择小振幅及足够大固定长度 $k$。根在该表足够小开邻域内，指标和此前入盒段数超过固定门槛，则本段保留率 $\mathcal R$ 满足
$$
       -\log_2\mathcal R\ge (x_j-x_{j-k})/2-\tau k .                    \tag{3}
$$
门槛可依赖邻域，长度和振幅只用 $C,\alpha,\tau$ 及固定几何。说明如何替换该证明中对过去三项常数的要求。

* 在任一格点列上趋于这样的表就有 $D_j\le C+1$，因而[普通历史 (1)](adaptive.md)以 $\eta=\alpha$ 成立，整数半径由二进单调性补齐。对固定 $3-\alpha<\rho<3$，有[真二荷合格性](../winding/record.md#两方向的纪录传递)、外尺度的固定倍数比较和 $g_l/g_R\lesssim(R/l)^{2-\alpha}$。$g_l$ 是 $G$ 的轴值。取共同分离极限时 $G_{\rm lim}(t)\lesssim t^{-(2-\alpha)}$，指数严格小于二。极限表上磁高斯给所有固定倍率的磁 Wick 收敛，见[固定窗口](../../non-gaussianity/selection/prefix.md#固定窗口)。故可用[宽指数磁链](../../non-gaussianity/branch/range.md)。
* 在完整倍率趋于无穷的内盒，用[停后小集 (2)](adaptive.md)代替[单列停后估计](../../non-gaussianity/radius/adaptive.md)。实际端点的高次可积性及[换端 (6)](../../non-gaussianity/radius/source.md#一访及停后的一枚标记)只用该式、合格性和磁链。原格近链分格取大奇数 $m$ 满足 $m(3-\rho)>3+\rho$，小胞最大时间取[单列准备 (5)](../../non-gaussianity/radius/bound.md#小胞最大时间)。于是保留纯二荷、消去末标记及[弱端完整倍率时间律](../../non-gaussianity/radius/README.md#完整倍率趋于无穷)都同[原长段的代入](../../non-gaussianity/selection/shift.md#一个极限表上的条件)。短偶极的单臂倍率只在原来的停后小集证明中使用，新的代入没有这个输入。
* [两次返回](../../non-gaussianity/selection/shift.md#内层补偿改用同一张表的复返)均在补过 $D$ 的表上取。每个固定返回 $d_i$ 及其次返回 $u_l$，在先取 $l$、再取 $i$、最后取原列根的次序中，$d_iR,u_l d_iR$ 处的 $D$ 可用 $C+2,C+3$，故上述所有输入仍成立。这给出[固定完整倍率的终点补偿](../../non-gaussianity/radius/local.md#先共同放大再对终点求和)。当前段固定几何的完整倍率可按窗口预先选择，见[小集中的局部缩尺](adaptive.md#完整倍率可先选定)。格点分格与平滑换端的指数取 $\rho$ 和三之间。其余步骤只用两端固定倍率比较、极限磁链、壳矩、实际端权归一及当前窗口的 Wick 收敛。追溯早先段只用各自的普通固定倍比较。

由此按原文取开邻域即得 (3)。这里仅在 $H$ 的返回表上使用高斯的极限论证，未假定全格距的任何 Wick 反设。

## 在互不相交的两类表上付费

有与 $\alpha$、经验极限无关的 $a>0$ 使
$$
        \nu(\mathcal P\cap\{y_0>1/2\})\ge a .
$$
可直接用[半次以上的纪录 (1)](../../non-gaussianity/selection/record.md#只在超过半次幂的普通纪录上检测四点)，那里 $y_j\ge\sigma>1/2$，固定亏损给一枚固定光滑磁窗的严格亏损下界。两项闭条件传给 $\nu$ 即得。也可用[非高斯指数频率 (2)](../../non-gaussianity/recurrence/strict.md)在 $\mathcal P\cap\{\lambda>1\}$ 上积分 $y_0-1$。

在 $y_j>1/2$ 的指标，外半壳质量及轴向对数凸性给 $g_{R_j}\gtrsim X_{R_j}/R_j^3$。对 $\mathcal P\cap\{y_0>1/2\}$ 使用[一次倾斜的短段 (3)](../../non-gaussianity/recurrence/repeat.md#一段的结论)。具体地，先固定几何及小振幅 $\theta$，使每次波给[首越高度](../../non-gaussianity/growth/height.md#按尺度加入波)的 $\log_2 U$ 费用至多固定代价 $c_0$ 的一半。再定短段试验所需的 $l,m$。取固定 $k_0\ge 2l$ 充分大，在 $[-k_0+l,0]$ 要求至少 $ml$ 个 $y>1/2$ 的指标，仍保留上述集合至少 $a/2$ 的概率。事实上任一同长度区间内，满足 $y>1/2$ 但回看该长度时次数不足的指标至多是最初 $ml$ 个，按平稳性即可。由零号开始倒选，能选到 $m$ 个间距至少 $l$ 的指标。取该事件的紧子集 $T'$，$\nu(T')\ge a/4$。

按[长短段合用](../../non-gaussianity/recurrence/strict.md#将正的净代价加回)给 (3) 的长段和上述短段作同一次高度筛选。说明净代价对 $\alpha$ 的一致性。短段前留固定 $J_0$，用高度的二阶导数递推使此前波对本段梯度变化的影响小于短段门槛。短段后的长段预留 $J$ 可在选长段振幅后增大。取 $H$ 内紧集 $H'$，要求 $D_0<C$ 及 (3) 可用，遗漏质量任意小。$H'$ 与 $T'$ 的所有整数平移都互不相交，因高斯性在伸缩下不变。固定长段的参数及长度后，取两类开邻域，要求偏移绝对值不超过 $k+k_0+J+J_0$ 时仍不交，并使各自的有限指标条件及 (3) 有效。用[分别选余数类](../../non-gaussianity/selection/terminal.md#在等于一的部分还可收取短段代价)，长段取模 $k$ 的总增幅最大类，短段取模 $k_0+J_0$ 的段数最大类。故短段的每单位净代价可取
$$
                c_2=c_0 a/(8(k_0+J_0))>0,
$$
与 $\alpha,C$ 及长段参数无关。对长段先送前缀长度，继而送 $k$，最后送单位误差、遗漏量至零，正如[保留率求和](../../non-gaussianity/selection/shift.md#从极限表回到有限段)。[首越质量 (4)](../../non-gaussianity/growth/height.md#一项筛选)给总费用上界，得到
$$
       0\ge\int(1-\lambda)\,d\nu+
                 \tfrac12\int_H\lambda\,d\nu+c_2.                    \tag{4}
$$

将 (2) 代入。$H$ 上的合计被积函数 $1-\lambda/2\ge0$，$\mathcal P\cap I^c$ 上 $1-\lambda\ge-1$。故
$$
          \nu(\mathcal P\cap I^c)\ge c_2-\alpha .
$$
固定 $0<\alpha<\min(1/4,c_2/2)$。这就把严格非高斯与**原格点**的全部过去条件交到了同一事件上。

## 回到实际纪录

对任意前缀末端 $n$，取之前最后一个 $5/4$ 纪录 $m$。由[全尺度反射下界](../../os/reflection.md#所有尺度的幂次)及滑动红外，$m\ge n/9-O(1)$。前缀经验极限可再沿 $m$ 抽取一份极限，并支配它的 $1/9$ 倍，见[比较前缀与末纪录](../../non-gaussianity/recurrence/window.md#比较前缀与末纪录)。因此在所有前缀上都有
$$
                      \nu(\mathcal P\cap I^c)\ge c_2/18 .             \tag{5}
$$
取固定非零非负光滑窗支在单位方盒内部。非高斯使该窗的负四阶累积量严格正。由 (5) 可取固定 $M<\infty,\epsilon_0,c_3>0$，使 $D_j<M$ 且 $d_j\ge\epsilon_0$ 的指标有下密度至少 $c_3$。否则沿 $M\to\infty$、门槛趋零的违反前缀抽取经验极限，选其上 $D_0$ 小于某固定有限值且该光滑窗亏损高于某固定正数的开集，概率大于 $c_2/36$。光滑内窗亏损在原格点由 $C d_j$ 控制，见[四点逐项比较](../../non-gaussianity/selection/density.md#同一指标集上的全部固定测试)。开集下极限给出矛盾。

在每个此类 $j$ 以前含自身取最后的 $1+\eta$ 纪录 $r$，$\eta=\alpha/2$。于是
$$
         (\alpha-\eta)(j-r)\le D_j<M .
$$
所以 $j-r$ 只有固定有限种可能。对任一固定偏移，若 $d_r\to0$，按[纪录窗的固定倍率比较](../../non-gaussianity/selection/record.md#只取纪录处的亏损)必有 $d_j\to0$。因此这些 $r$ 都有统一的正亏损下界，每个 $r$ 最多重复固定次，得 (1)。

## 同一格距的单层磁迹

设 $R=2^j$ 属于 (1) 的集合。对每个固定紧区有
$$
      G(\lfloor R x\rfloor)/a_R
                    \lesssim (|x|+R^{-1})^{-(2-\eta)} .             \tag{6}
$$
由内尺度比较及位置上界立即得到。因 $2-\eta<2$，任一磁场收敛子列在这些尺度上都有[单格层的曲面收敛 (5)](../normalization.md#由格点直接取低维磁迹)，该处证明只用 (6)、分离核收敛和逐色 Wick。特别，原格一层上的任意固定光滑窗联合收敛到同一体场的真平面迹，含全部混合矩。任意不依赖 $R$ 的有限张平面可共同选取。曲面测度只需增长维数严格大于 $2-\eta$。

由 (1)，任一磁场聚点均非高斯，且[平面四阶判别](../../non-gaussianity/recurrence/trace.md#一条非负磁读数不会单独变为高斯)给每个非零非负平面磁窗严格亏损。由紧性，同一固定窗在上述原格单层、盒单位下的负四阶累积量因此有一致正下界。还可在 (5) 的正概率集合中取支撑表，使 $1+\alpha\le\lambda<2$，取双向返回及盒质量指数，见[复返选择](../../non-gaussianity/selection/return.md)。在补入 $D$ 的表中返回保证两向都能保持有界的过去常数。(6) 给出的原格单层结论仍适用于实现这样的表的任意序列，只需将右侧乘一个固定常数。这里没有推出任一固定倍率下的精确伸缩律。

(1) 的每个充分大尺度还有[绝对增长下界](../kelvin/tree.md) $X_R\gtrsim R^{3/2+\sigma}$，某个 $\sigma>0$。这个单尺度结论仍没有把 (1) 的回看指数提高到三半以上。
