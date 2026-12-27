# 将一枚场腿沿普通路移到固定点

研究推导，待复核。直接接[同向场的一列标记](fold.md)和[单边添一枚](../turn/sine.md)。在任意有限铁磁圆周图上，设非负场接到角零的固定点 $o$，记 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i$，$X_o=1$。对每一处 $j\ne o$，任取一条从 $j$ 到 $o$ 的简单路 $\gamma_j$，边强 $K_b>0$，含最后的场边，置
$$
             L_j=16^{|\gamma_j|-1}\prod_{b\in\gamma_j}(1+2/K_b),
                         \qquad L_o=1.
$$
找不到路则取 $L_j=\infty$。任意非负场方向导数 $D$ 满足
$$
        0\le D E X_i X_j
           \le D E\cos(\theta_i+\theta_j)
           \le 2 L_j\, D E X_i+2 L_i\, D E X_j .                    \tag{1}
$$
$i,j$ 可重合，$o$ 作标记时直接读。没有对其它边强或度数给上界。

## 在一条路上逐个加实指标

只需 $D=\partial_{h_f}$，沿用[一枚同向场的双角平方 (2)](../turn/sine.md#双角的单项比较)和 $A_m=\int Y_i X_j Y_f W_m\,d\theta$。$m+\gamma$ 表示在 $\gamma$ 各边添一枚。取 $\gamma=\gamma_j$。在每枚新边只留 $X X$ 项，则
$$
      I_{m+\gamma}(\theta_i)\ge
      \int Y_i X_j Y_f\prod_{u\in\gamma^\circ} X_u^2 W_m\,d\theta
                          \ge 4^{-|\gamma^\circ|} A_m .              \tag{2}
$$
$\gamma^\circ$ 不含两端。所有实坐标偶矩配对项非负。为见第二步，对每个内点 $u$ 依次插入 $X_u^2$，其它点先积分。实配对在 $u$ 只留 $X_u^p Y_u^q$ 的非负组合，因为回到 $u$ 的一条线给 $X_u^2+Y_u^2=1$，且仅有 $i,f$ 两处提供 $Y$ 腿，故 $q\le2$。偶数 $p,q$ 的积分比 $(p+1)/(p+q+2)\ge1/4$。这也处理内点等于 $i$ 或 $f$ 的情形。

对只含一次谐波的权，有
$$
        \sum_n w_n I_n(\theta_i)^2 \prod_{b\in\gamma} n_b
             \le \prod_{b\in\gamma}(4+2K_b)\sum_n w_n I_n(\theta_i)^2 .
                                                                         \tag{3}
$$
确实每枚普通边在两份实坐标中有四种选择，场边只有一种。固定全部坐标绝对值及每条边每种选择的次数奇偶，再对坐标符号求和。若标记与这些奇偶不相容则为零，否则相应非负权下各条边各颜色是独立 Poisson 变量限于指定奇偶，参数为 $2K_b$ 乘两份相应端点坐标绝对值之积。偶数限制的均值为 $t\tanh t\le t$，奇数限制的均值为 $t\coth t\le1+t$。各色参数之和至多 $2K_b$，因为在每份中 $|X_u X_v|+|Y_u Y_v|\le1$。路上各边不同，遂得 (3)。

由 $w_m/w_{m+\gamma}=\prod_{b\in\gamma}(m_b+1)/(2K_b)$，(2)、(3) 给 $\sum w_m A_m^2\le L_j\sum w_n I_n(\theta_i)^2$。对交换后的另一个实坐标项相同，合并两平方即得 (1)。若只需直达场边，$4+2K_b$ 可改为 $1+2K_b$。

## 含一个被测端点的一束场

用[零场偶矩 (A)](../turn/ladder.md)中的角图和记号，$\sum p_j\le1$。设测边为 $of$，其中 $p_o>0$，并有 $L_p=\sum_{j:p_j>0}p_j L_j<\infty$，此时 $L_j$ 在原图上计算。则
$$
      \boxed{\qquad H_n\le
                 \frac{2^{2n+1} L_p}{p_o}
                          \binom{2n}2\, H_1 .\qquad}                  \tag{4}
$$
这样允许整图上有任意多独立圈，也允许路径强度很小，只要求给出的带权总代价可支付。未触及测边的窗仍不能这样还原。

为证，固定 $o$ 的角为零，$of$ 是 $f$ 的场，导数记为 $D$。对任意 $m$ 个标记和任意正负号 $\sigma_a$，
$$
      D E\cos\Big(\sum_a\sigma_a\theta_{i_a}\Big)
                   \le 2^{m-1} D E\prod_a X_{i_a}.
$$
在[单项式的双角公式](fold.md#双角后只接一枚)中，左边的单角积分正是 $2^{m-1}$ 个奇子集对应 $B_n(A)$ 的有号和。对其平方用 Cauchy 即得，包括部分标记等于 $o$ 的情形。取 $m=2n$，全图在钉住前有旋转对称，故只对正负号平衡的标签计算，权重和至多一。用[偶数标记的成对上界 (2)](fold.md)和 (1)，再按 $p$ 独立求和，得
$$
                H_n\le 2^{2n+1}\binom{2n}2 L_p \sum_i p_i D E X_i .
$$
另一方面 $H_1=\frac12\sum_{ij}p_i p_j D E\cos(\theta_i-\theta_j)$，每项非负，只留一端为 $o$ 的两种取法便至少为 $p_o\sum_i p_i D E X_i$。这就是 (4)。
