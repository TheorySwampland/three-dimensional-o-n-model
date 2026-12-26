# 两个低能输入之间的同号荷和整层到访

**原格条件推导，待复核。** 假设三维最近邻临界自由 XY 的非零全格距磁极限 W。用[标准柱](../../lee/spectrum.md)的归一传递 $A=K/\lambda_0$、自由侧壁、$B_R=[-4R,4R]^2$。记
$$
   T=\mathcal T_R=\max_{1\le j\le R}\mathcal T_j\to\infty,\qquad
          p=\lfloor T\rfloor,\quad 0<\alpha<D_2-2\Delta .
$$
在[平稳双流](../../large-charge/trajectory.md#双流和标记)中红流每割净荷 $p$、蓝流零，在差方向作实际配对。对 $t=0,\ldots,R$ 分别指定确定集合 $S_t\subset B_R$。令 $J_t$ 为至少到访一次第 $t$ 层 $S_t$ 的不同贯穿迹数，计入任意次折返后才到访该集的迹。置
$$
        \mu=\frac{\sum_{t=0}^R\mathbb E J_t}{(R+1)p},\qquad
                  m=\frac1{R+1}\sum_{t=0}^R|S_t|.
$$

## 结论

* 仅用 W，取[单臂估计](../charge/soft.md#一臂与软场)的 $\theta<1/2$，$a_R^2$ 为全格自由零场点积轴值。对任意 $\Delta<\delta<1$，
$$
      D_0=T^{1-2\theta}/a_R^2,\qquad
      \mu\le C_\delta\left[T^{-1/16}+(m/D_0)^{1/(2+4\delta)}\right].
                                                                     \tag{1}
$$
* 另设[齐次磁化上界](plane.md) $M(1/(j^3a_j))\lesssim a_j$ 在所有 $j$ 成立。置 $l=\lfloor R/T^{1/3}\rfloor$。对任意 $\Delta<\delta<1$，
$$
      \boxed{\quad
       D_*=T^{1+\alpha/3}/a_l^2,\qquad
       \mu\le C_{\delta,\alpha}\left[
                 T^{-1/16}+(m/D_*)^{1/(2+4\delta+6\alpha)}\right].
               \quad}                                                \tag{2}
$$

在 $S_t$ 不随 $t$ 变化时，$\mu=\mathbb E J_0/p$。相对[原来的首达及任意到访界](../../large-charge/spread.md#任意到访与全部有序对)，(1) 使预定集合的有效点数从 $1/a_R^2$ 增至 $D_0$，(2) 则增至 $T^{1-2\Delta/3+\alpha/3+o(1)}/a_R^2$。这里用的是 $a_l/a_R=T^{\Delta/3+o(1)}$，由正规变化及 $R/l\to\infty$ 得到。仍有 $D_*=o(R^2)$，因为 $T\le C R$、$4\Delta+\alpha<3$。本页只处理预定集合，不能在看过流以后选 $S_t$。

## 同号插入的算子界

取 $T^{-1/8}\le u\le1/8$，$d=\lfloor uR\rfloor$，$up\le k\le p$。为区分前提定义
$$
 \begin{array}{c|cc}
       &D&\sigma\\ \hline
     \text{只用 W}&D_0&\delta\\
     \text{另加齐次磁化上界}&D_*&\delta+3\alpha/2
 \end{array}
   \qquad B=\sqrt{p/D}\,u^{-\sigma}.
$$

在时间 $[-d,d]$ 的传递中，于 $0$ 层任意插入 $k$ 根同号普通腿，位置可重合。允许把接触这些位置的普通边耦合提高至多一倍，其余保持原格。按未改动的 $\lambda_0^{2d}$ 归一，算子记作 $U$。则
$$
    |U(\omega,\omega')|\le (C B)^k A^{2d}(\omega,\omega'),
       \qquad \|U\|\le (C B)^k .                                   \tag{3}
$$
特别对无改边的单层荷表 $P\ge0,\ |P|=k$，以 $\Pi(E)$ 表 $-\log A$ 在 $[0,E]$ 中的全部谱投影，
$$
     \|\Pi(E) z^P \Pi(F)\|
                   \le e^{d(E+F)}(C B)^k .                           \tag{4}
$$
这是[单端投影](projection.md#只读一张硬层)的双侧形式，允许起止两侧任意能带方向。

先固定两端为全正。对中间三层上任意 $k$ 根同号腿，磁矩至多为 $(C B)^k$。确实其纵场支在边沿，离这些标签有 $d-O(1)$。令 $N_0=\lfloor d/2\rfloor$，$w=W_{\lfloor N_0/8\rfloor}$。仅用 W 时，按[单臂](../charge/soft.md#一臂与软场)和 $d\asymp uR$ 得
$$
          w\lesssim a_d T^\theta\lesssim u^{-\delta}a_R T^\theta .
$$
此时只用各腿乘积上界。在第二种前提下，按[有限场改善单臂](projection.md#用有限场改善单臂)，在该证明中将 $R$ 的空间尺度换成 $d$，所有较小半径曲率仍用同一个 $T$，可取
$$
      s\asymp u l,\qquad w\le\epsilon_0a_s\lesssim u^{-\delta}a_l .
$$
此处 $ul\to\infty$。中间三层可用 $O((R/s)^2)$ 个面片覆盖，逐片应用[任意阶同号加入](packing.md#结论)。对全体标签排序如[一张薄层 (3)](terminal.md#只在一张薄层施加软场)，得到上界
$$
             \left[C w\min\{1,(R/(s\sqrt k))^\alpha\}\right]^k
                       \le (C B)^k ,
$$
因为 $k\ge up$ 给 $R/(s\sqrt k)\lesssim T^{-1/6} u^{-3/2}$。这里纵场与面片的距离只要求大于 $N_0$，面片总数仍用整个 $B_R$ 计费。

若局部边加倍，将额外的指数按次数 $n$ 展开，系数绝对和至多为 $(6\beta_\chi k)^n/n!$，每项多出 $n$ 对正负腿，都在中间三层。对任意两端角逐项用[全对齐比较](../../continuity/order.md#正边界的极端性与四单位电荷)。净荷绝对值为 $k$，按[接场的正腿](radial.md#有限个反号对)选 $k$ 枚接场标签先抽出，其余矩至多一，故每项的归一化期望至多为 $\binom{k+n}k(C B)^k$。这一步只用该页的实色选择，不用其磁化假设。用 $\binom{k+n}k\le2^{k+n}$ 并求和即得 (3) 的核界。因 $A^{2d}$ 的核非负且范数一，得到算子范数界。无改边时在两带内去掉 $A^d$ 即得 (4)。

## 两层到访

设 $h=t'-t\ge2d$。在同一条贯穿迹上各选两层所指定集合内的一次到访，按沿迹次序分成正序和反序。$J_{tt'}^\pm$ 分别为存在这种顺序的不同贯穿迹条数。一条迹有两种顺序时可在两项中都计入。由[两层中间段反转 (5)](../../large-charge/spread.md#任意到访与全部有序对)的证明，把四个局部算子都用 (3) 上盖，有
$$
   \begin{aligned}
       \mathbb E\binom{J_{tt'}^\pm}k
        &\le e^{4dE_p+(h-2d)(E_p-E_{p\mp k}-E_k)}
                \binom{|S_t|+k-1}k\binom{|S_{t'}|+k-1}k(C B)^{4k}\\
        &\le e^{C k}
                   \left[C\left(1+\frac{|S_t|+|S_{t'}|}k\right)
                                B^2\right]^{2k}.                     \tag{5}
   \end{aligned}
$$
这里 $E_i$ 指荷 $i$ 的首能量。原反转中两个切口重集分别从各自的集合选取，彼此无须相等。两层之间的反转在两副本中各留下两组同号腿，升边只在邻接插入处，满足 (3) 的条件。首投影抵消照原式使用。第二步用了[纪录能量和边际](../../large-charge/spread.md#从两次访问到平均首达数) $E_p\lesssim p/R$、$E_p-E_{p-k}-E_k\le C k/R$，反序的相应能差非正；又 $up\le k$。

为了统一处理二项式中的常数项，令
$$
       B_0=\begin{cases}
                  W_{\lfloor N_0/8\rfloor}&\text{只用 W},\\
                  B&\text{另加齐次磁化上界}.
             \end{cases}
$$
两种情形在 (3)、(5) 都可用 $B_0$ 替换 $B$，且 $B_0\lesssim B$。前者由[全正单臂趋零](../intersect/stiff.md)得 $B_0=o(1)$。后者直接用 $l\gtrsim T^{2/3}$、$a_l\lesssim l^{-1/2}$ 和 $\delta<1,\ \alpha<1/2$，有
$$
              B^2\lesssim T^{-2/3-\alpha/3+(2\delta+3\alpha)/8}=o(1).
$$
故当 $k\ge up+C_2 (|S_t|+|S_{t'}|)B_0^2$ 时，(5) 用 $B_0$ 后至多为 $2^{-k}$，取 $C_2$ 充分大即可。尾概率求和得
$$
            \mathbb E(J_{tt'}^++J_{tt'}^-)
                    \lesssim up+(|S_t|+|S_{t'}|)B^2 .
$$
若上述门槛超过 $p$ 直接用总条数。这里 $up\to\infty$，故取整不另生误差。

## 允许逐层移动

对每条迹 $i$ 记 $L_i$ 为在所考察的 $R+1$ 层中有几层到访过相应集合。则 $\sum_i L_i=\sum_t J_t$，且 $\sum_i L_i^2$ 对每个有序层对计一次共同到访。层距小于 $2d$ 时用 $p$，其余用上一节的上界，故
$$
       \mu^2\le\frac{\mathbb E\sum_i L_i^2}{p(R+1)^2}
          \lesssim u+m B^2/p=u+(m/D)u^{-2\sigma}.
$$
取 $u=\max\{T^{-1/8},(m/D)^{1/(1+2\sigma)}\}$。若超过 $1/8$ 用 $\mu\le1$。这就证明 (1)、(2)。
