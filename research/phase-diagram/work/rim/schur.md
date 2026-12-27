# 对新读实轴的一阶项只留下带权混合导数

**研究推导，待复核。** 接[可见位移](score.md)，直接在[加了噪声项的记录平方 (1)](../turn/mass.md#改动零点试验)里改动一阶项。下面的 Schur 余量只用各处原来的正实场，不用在补读 $X$ 后假设后验仍有非负场。

## 对一个向量测试

用前页的 $\mathcal V,\rho,c_i,D_{ij}^{(2)},\mathcal L,\psi,v_i=c_i\partial_i\psi$。在 $D$ 上置
$$
     P_{ia}=c_i c_a-D_{ia}^{(2)}
         =K^\circ_{ia}-\operatorname{Cov}(X_i,X_a\mid\mathcal V),
          \qquad S_a=\sum_i v_i\partial_i\mu_a.
$$
$\partial_i$ 始终是 $Y$ 读数导数，$\mu_a=E[X_a\mid\mathcal V]$。由[强轴的矩阵式](../turn/slot.md)及给定 $X$ 以外所有自旋后的 Ising 路有
$$
  0\preceq P\preceq K^\circ,\qquad
  \|K^\circ\|_{\rm op}\le 1/w,\qquad
                   |P_{ia}|\le\mu_i\mu_a .                           \tag{1}
$$
确实 $K^\circ h=\mu$ 是从一枚 $X$ 外腿走到场腿的递推，且 $K^\circ$ 逐项非负，$h\ge w$。各对角 $P_{ii}\le\mu_i^2$ 因两腿各到场的权非负，半正定性给末式。若先在全图写核再压至 $D$，只需 $K^\circ h\le\mu$ 于压缩表。

任取只读 $\mathcal V$ 的实向量表 $z_a$（这里 $a$ 也为位置指标），则对光滑紧支测试，或 $z,\partial z$ 都有界的测试，有
$$
 \boxed{\qquad
 \left| E\sum_a z_a S_a+
            E\sum_{i,a}P_{ia}(\partial_i\psi)\partial_i z_a\right|
   \le (E J^2)^{1/2}
                     \left(E\sum_{a,d}z_a P_{ad} z_d\right)^{1/2}.
       \qquad}                                                       \tag{2}
$$
只需测试可按 $Y$ 读数微分，其余条件参数不动。

先对光滑紧支 $\psi$，把记录平方中的 $D_i$ 取成
$$
             D_i=(\partial_i^2\psi)+(\partial_i\psi)\partial_i
$$
再加任意常数 $t z_i$。在每个点代入，导数不作用于这些系数。将右边减左边再除以 $\rho^2$，所得二次多项式的常数项 $B$ 非负，随图的期望按[记录平方的分部](../turn/mass.md#记录上的平方)至多 $E(\mathcal L\psi)^2$。二次项为 $z^{\mathsf T}Pz$。一次项的一半是
$$
    \sum_a z_a\left[
       -S_a+\rho^{-1}
                 \sum_i\partial_i(\rho P_{ia}\partial_i\psi)\right] .
$$
这里用 $\partial_i c_a=\partial_i\mu_a$。由判别式非正，一次系数的一半在绝对值下至多 $\sqrt{B\,z^{\mathsf T}Pz}$。对 $\rho$ 平均，将第二项的导数移到 $z_a$ 上，用 Cauchy 即得 (2)。再按[像稠密](score.md#只需解一次的方程)取 $E(\mathcal L\psi_l-J)^2\to0$，每个固定图上 $c_i$ 有正下界且 $\partial_i\mu_a$ 有界，故可传到原解。

## 同一批带的必要条件

沿用前页的 $M_*,q_i,\lambda=n^{-\delta},Q_j$，尤其
$$
             Q=M_*^{-1}\sum_j Q_j,\qquad
       E|\nabla Q|^2\ \lesssim\ n^{-1+\delta}\log^2(2n).
                                                                    \tag{3}
$$
这是对未乘精度开方的全部报告求导，因为各带互离，按[一排报告的预算 (4)](score.md#补一条带后的得分)求和后除以 $M_*^2$ 即可。

可同时要求 $Q,\nabla Q,\nabla^2 Q$ 都是有界光滑函数，且
$$
                  E|\nabla^2 Q|_{\rm HS}^2
                           \lesssim n^{-1}\log^2(2n).                \tag{4}
$$
做法是先把各带实际 $q_i$ 增为所选精度的两倍，再加方差 $1/q_i$ 的独立噪声恢复原来报告。把原 $Q_j$ 按新增噪声平均作为新 $Q_j$。二阶矩和梯度平方不增，左端相关不变，(2) 改用新记录上的方程，$c_i\le2$ 仍成立。对梯度再求一次导数时是高斯噪声的一次 Hermite 系数乘 $\sqrt{q_i}$，按列求平方和至多 $C\lambda$ 乘原梯度平方和，给出 (4)。每一固定图上的有界性也可直接由卷积得到。

在这份报告上记
$$
  Z=H(\mathcal V^+),\qquad
          U_a=r_a^X,\quad a\in\bigcup_j D_j .
$$
在没有补读位置处置下文的 $z_a=0$，并以 $\partial_a^X$ 表 $U_a$ 导数。对只读 $\mathcal V$ 的任意有界 $z$，由高斯微分
$$
             E\left[ Z\sum_a z_a U_a\right]
                          = E\sum_a z_a S_a .                       \tag{5}
$$
事实上给定 $\mathcal V$ 以后，额外的噪声独立于实际自旋，故左式为 $\sum_{i,a}E[q_i v_i z_a\operatorname{Cov}(Y_i,X_a\mid\mathcal V)]$。这就是右端，且 $E[Z\mid\mathcal V]=0$。

若给 $z$ 及其导数任意固定图上的有界性，并有
$$
              E\sum_a z_a^2\lesssim n^{-1+\delta}\log^2(2n),          \tag{6}
$$
则由 (1)、(2)、(5)，
$$
 \boxed{\qquad
       E\left[ Z\left(Q-\sum_a z_a U_a\right)\right]
           -E\sum_{i,a} P_{ia}(\partial_i\psi)\partial_i z_a
                      \ \ge\ c\,n/\log(2n).
       \qquad}                                                      \tag{7}
$$
确实 $E[ZQ]\ge c'\Gamma$ 由[得分弱式 (5)](score.md#补一条带后的得分)及 (3)。消去仿射项的 Schur 余量由 (2) 至多
$C\sqrt{(n/w)\,E\sum z_a^2}\lesssim n^{1-\theta+\delta/2}\log^{1+\theta}(2n)=o(\Gamma)$，恰因 $\delta<2\theta$。

特别可将 (7) 中混合导数项只留每行任意指定的少数例外之外。具体设
$$
         E\sum_{i,a}|\partial_i z_a|^2\lesssim n^{-1+\xi},
                \qquad 0<\xi<2\theta ,
$$
取 $0<\zeta<2\theta-\xi$。对每行任取至多 $n^\zeta$ 个位置，允许看整张可见记录后再选，这些项之和的绝对期望至多
$$
   \left(E\sum_i c_i|\partial_i\psi|^2\right)^{1/2}
   \left(n^\zeta E\sum_{i,a}|\partial_i z_a|^2\right)^{1/2}
             \lesssim \sqrt{(n/w)n^{-1+\xi+\zeta}}=o(\Gamma).
$$
用的是 $P_{ia}^2/c_i\le1$，以及[梯度能量 (2)](score.md#只需解一次的方程)。因此若用 $\sum_a z_a U_a$ 加一个 $\mathcal V$ 可测项逼近 $Q$，使其差与 $Z$ 的配对为 $o(\Gamma)$，且 (6)、导数预算成立，便必须有不能由各行多项式少数位置承担的混合项。一般 $Q$ 可以选择线性化的系数，但要同时验证 (6) 与导数预算。将 $\partial_a^X Q$ 对 $\mathcal V$ 作条件期望后，(6) 有效，(4) 却不能直接移到这个条件均值上。
