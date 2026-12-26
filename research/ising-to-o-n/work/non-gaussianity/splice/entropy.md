# 给定角计数后内盒的可见熵和有向核

**研究推导，待复核。** 在[割上转移](carry.md)后的右侧取一内盒。除去边界面积上指数小的一组记录，对盒内每个格点只放一个误差数，就可用无限体积二点减去两端误差数来下界两个方向的角核。误差数的空间平均在盒长上有固定幂。这里只用最大磁化为零的[整盒逐点耦合](../../uniform-phase-diagram/center/hamming.md)。

## 结论

取[内部有向核的权](bulk.md#有向核与权) $\mathcal M$ 与相应的 $\nu=\nu_{q,a}$，采用该文的柱极限、端点及窗口。令 $\Lambda$ 是边长 $l\ge4$ 的格立方体，完全在首层之后，避开所有给定的磁腿支撑。$G$ 是指定无限体积态的平面二点。以 $\kappa>0$ 表[逐点耦合 (1)](../../uniform-phase-diagram/center/hamming.md#结论)中的指数。对充分大的 $D$，除去 $\mathcal M$ 质量至多 $C_t\exp(-D l^2)$ 的记录后，有一列非负数 $(e_x)_{x\in\Lambda}$ 满足
$$
    \boxed{\qquad
       \sum_{x\in\Lambda}e_x\ \le C_D l^{3-\kappa},\qquad
       \nu(z_x\bar z_y)\ \ge G(x-y)-e_x-e_y
                          \quad(x,y\in\Lambda).
           \qquad}                                                  \tag{1}
$$
只需一次删去例外，不按位移或方向重选记录。常数一致于 $v\in[0,v_0]$，$a$ 的求和包括在 $\mathcal M$ 中。不用 W。

## 割去内盒的所有接出边

记 $\pi_\Lambda$ 为盒内自由边界的真实球面律，上标 $V$ 表只留后 $N-2$ 个可见坐标。则
$$
     \int\left\|\frac{d\nu^V_\Lambda}{d\pi^V_\Lambda}
                         \right\|_\infty d\mathcal M
                                     \ \le C_t e^{C l^2}.           \tag{2}
$$
说明在固定记录下如何得到密度上界。保留 $\Lambda$ 内的真实自旋暂不积分，先积右半图的其余点。每条接出边的可见作用至多给 $e^J$。将各条接出边的角指数按两种定向副本展开。对每份表，外侧的角积分为非负系数，因而在取绝对值时可将所有内部端的 $z_i,\bar z_i$ 都换成一。这就只在外面相应邻点 $w$ 多出
$$
                        \tfrac J2(z_w+\bar z_w)
$$
的实磁场，每条接出边一份。记此时的外图系数为 $O_R^{[a]}(q)$，包括原右侧的全图归一和[转移常数](carry.md#割上算子)。以 $Z_\Lambda$ 表未归一的自由盒配分。由上界和内部原作用的实正性，
$$
       \frac{d\nu^V_\Lambda}{d\pi^V_\Lambda}
          \ \le e^{J|\partial_E\Lambda|}
                      Z_\Lambda \frac{O_R^{[a]}(q)}{B_R^{[a]}(q)}
                 \quad\text{几乎处处}.
$$
这里 $\partial_E\Lambda$ 是接出边集。只对可见测试使用密度，因为内部角本身没有条件正律。

将此式对 $\mathcal M$ 积分，分母抵消。放宽到全部 $q$ 只增大非负和。左侧转移再与 $O_R^{[a]}$ 组合，因盒子在首层以后，[转移恒等式](carry.md#割上算子)仍精确恢复原首层作用。现在在原图上只删去了接出边，并加上述边界实场。这两项指数至多 $e^{C l^2}$。外图中 $a$ 的求和给出
$\sum_a c_a |z_h|^{2a}\le e^{2t|z_h|}$，另一侧仍有给定的实磁场。由磁窗统一指数矩得到 (2)。若盒紧贴首层之后，接出边仍不含首层的水平边，因而同一计算成立。

由 Markov 不等式，在 (1) 所允许的例外外，
$$
                D_{\rm KL}(\nu^V_\Lambda\Vert\pi^V_\Lambda)
                                         \le C_D l^2 .              \tag{3}
$$
也可直接使用前面外图系数给出的可测上界。

## 两份补全

先把 $\nu^V_\Lambda$ 按 $\pi_\Lambda$ 中给定 $V$ 的条件律补成一份全自旋概率 $\lambda$。这里补的是一份新的概率，不要求它恢复有向角标签。由条件熵公式，
$D_{\rm KL}(\lambda\Vert\pi_\Lambda)\le C_D l^2$。

再从 $\lambda$ 出发，仅改 $X=s^3$ 的符号。给定所有其它自旋坐标及 $r_i=|X_i|$，将这些符号重抽为[全正边界 Ising](direct.md#有限图)的律，记新全自旋概率为 $\lambda^+$。在 $\pi_\Lambda$ 中相应的条件律是零场 Ising。两份 Ising 条件律只改了 $O(l^2)$ 个有界边界场。因此再次用条件熵公式，
$$
        D_{\rm KL}(\lambda^+\Vert\pi_\Lambda)
                    \le D_{\rm KL}(\lambda\Vert\pi_\Lambda)+ C l^2 .
$$
自由盒与周期盒的对数密度比一致为 $O(l^2)$，故两份补全相对周期盒也有同样的熵上界。

由[整盒逐点耦合](../../uniform-phase-diagram/center/hamming.md#结论)，将 $\lambda$ 和 $\lambda^+$ 分别与无限体积态 $\mu$ 的盒内边缘比较。每一份都有耦合，使得逐点不等概率 $d_x$ 和 $d_x^+$ 各自的和至多 $C_D l^{3-\kappa}$。这里 $\mu$ 的边缘也可经由周期盒比较，因给定盒外只改边界作用。于是同时对全体 $x,y$，
$$
 \begin{aligned}
   \left|\nu(X_x X_y)-G(x-y)/2\right|&\le 2d_x+2d_y,\\
   0\le \nu(m_x^+(r))=\lambda^+(X_x)&\le 2d_x^+ .
 \end{aligned}
$$
由 $0\le m_x^+\le1$，均值积的期望至多是两个均值的平均。故[每向直接核下界 (1)](direct.md#有限图)给出 (1)，例如取 $e_x=4d_x+2d_x^+$。上界用于判定例外时只需 (3) 的可测条件，无须为每份记录可测地指定一份最佳耦合。
