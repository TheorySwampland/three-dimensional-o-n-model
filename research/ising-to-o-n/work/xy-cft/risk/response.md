# 所有精度处都保留的后验协方差平方和

在[各剂量的原格估计](bulk.md)相同的三维 $\beta_\chi$ 全格自由 XY、标准柱曲率一致有界前提下，用 $Y_u$ 表统一精度 $u$ 的壳内逐点高斯报告。可再给离壳正比例距离的内外端真角或其粗化 $E$。写
$$
            C(u)=\operatorname{Cov}(s_H\mid E,Y_u),\qquad
            C_{ij}(u)=\operatorname{Cov}(s_i,s_j\mid E,Y_u).
$$
$C_{ij}$ 为实二阶矩阵。以下为研究推导，待复核。

## 结果

沿用[谱和 $d_\lambda$](bulk.md#全部剂量的同一个量)，$N=|H|\asymp L^3$。若 $0<\lambda\le1$，则
$$
  \boxed{\begin{aligned}
       \lambda^2\|\mathbb E C(\lambda)\|_{\rm HS}^2
                                &\asymp d_\lambda,\\
       \lambda^2\mathbb E\|C(\lambda)\|_{\rm HS}^2
                                &\gtrsim d_\lambda,\\
       \lambda\int_{\lambda/2}^\lambda
                         \mathbb E\|C(u)\|_{\rm HS}^2 du
                                &\asymp d_\lambda .
  \end{aligned}}                                                     \tag{1}
$$
给 $E$ 时再要求 $\lambda X_L\ge c_0>0$，不给 $E$ 可用全部范围。第二行只是下界，第三行才是双边。第一行在平方前先取实矩阵的有号平均。

还存在固定 $k>2$ 使对每个 $i\in H$，
$$
       \boxed{\quad
        \lambda\int_{\lambda/k}^\lambda
                        \sum_{j\in H}\mathbb E\|C_{ij}(u)\|_{\rm HS}^2du
                                  \asymp d_\lambda/N .
             \quad}                                                  \tag{2}
$$
给 $E$ 时在此要求 $\lambda X_L\ge k$。两个式子都不假定 $\lambda$ 与格距的幂次关系。特别在后验中平均保留某些方向上的协方差是不可避免的，即使给了有隙的两侧完整真角。

## 未能线性预测的方向

令 $\Sigma$ 为 $s_H$ 的真协方差，$m=2N$，其降序特征值为 $\sigma_i$。令 $P$ 为[标准化预测协方差 (3)](spectrum.md#附加资料和任意预测)，将其中的已知资料取为 $E$。由全方差公式及[谱和比较 (5)](bulk.md#谱求和和逐点下界)，
$$
    \mathbb E C(\lambda)=\Sigma^{1/2}(I-P)\Sigma^{1/2},\qquad
          0\preceq P\preceq I,\qquad
                          \operatorname{Tr}P^2\le C d_\lambda .
$$
额外端点的 $O(1)$ 代价在 $\lambda X_L\ge c_0$ 时已被吸收。用最佳线性预测比较，有
$$
       \mathbb E C(\lambda)\preceq \Sigma(1+\lambda\Sigma)^{-1} .
$$
正半定序蕴含有序特征值比较，故第一行的上界成立。

为给下界，置 $w_i=\min(1,\lambda^2\sigma_i^2)$，$d=\sum_iw_i\asymp d_\lambda$。在 $\Sigma$ 的特征基中，$P_{ii}>1/2$ 的位置数至多 $C_1d$。去掉这部分，余下的对角项给出
$$
      \lambda^2\|\mathbb E C(\lambda)\|_{\rm HS}^2
                          \ge\frac14\sum_{i>k_0} w_i,\qquad
                               k_0=\lfloor C_1d\rfloor .             \tag{3}
$$
若 $k_0\le m/4$，取 $d/4<i\le m-k_0$。这些 $w_i$ 的和至少 $d/2$，因为前段逐个至多一，末段递减且项数至多总数四分之一。又 $i+k_0\le(1+4C_1)i$，由[每个特征值 (4)](bulk.md#原格协方差的每个特征值)，$w_{i+k_0}\gtrsim w_i$。故 (3) 的右侧至少为 $cd$。

若 $k_0>m/4$，由 $d\le\lambda\operatorname{Tr}\Sigma=\lambda N$ 得 $\lambda\gtrsim1$。给定壳上一点以外的全部真自旋及所有报告后，此点的局部场长至多 $6\beta_\chi+\sqrt\lambda|Y_{\lambda,i}|$。在 $|Y_{\lambda,i}|\le3$ 上，条件方差矩阵有严格正常数下界，事件概率也有同一下界。去掉多给的真角再取平均，原来的对角块仍有该下界，故 $\lambda^2\|\mathbb E C(\lambda)\|_{\rm HS}^2\gtrsim N$。这证明第一行，也由 Jensen 给第二行。

## 逐点积分

记 $v_i(u)=\mathbb E|\mathbb E[s_i\mid E,Y_u]|^2$。由[条件均值鞅 (4)](decoder.md#条件协方差的变化)及鞅等距，
$$
                  v_i'(u)=\sum_j\mathbb E\|C_{ij}(u)\|_{\rm HS}^2 .
$$
积分后只保留上端的 $v_i$，由[逐点估计 (2)](bulk.md#全部剂量的同一个量)得到 (2) 上界，求和也给 (1) 末行的上界。后者下界已由第二行得到，因为 $u\ge\lambda/2$ 时 $d_u\ge d_\lambda/4$，有附加端点时用 $c_0/2$。

为证 (2) 下界，写
$$
               V(u)=\frac{d_u}{Nu}
                   =\sum_{r\le L\ \rm 二进}
                           \frac{u X_r^2}{r^3(1+u X_r)}.
$$
存在 $\rho>0$ 使 $V(u/k)\le C k^{-\rho}V(u)$ 对 $k\ge2$ 成立。事实上，若无二进 $r\le L$ 满足 $u X_r\ge1$，逐项比至多 $2/k$。否则取首个这样的 $r_0$，有 $1\le u X_{r_0}\le C$。在 $r\le k^{1/3}r_0$ 上，逐项比至多 $C k^{\nu/3-1}$，其中 $X_R/X_r\lesssim(R/r)^\nu$，$\nu<2$。余下部分即使取 $X_r/r^3$ 求和也至多 $C k^{\nu/3-1}X_{r_0}/r_0^3$，而 $V(u)\gtrsim X_{r_0}/r_0^3$。

现在 $v_i(\lambda)\ge c V(\lambda)$，且 $v_i(\lambda/k)\le C V(\lambda/k)$。有端点时，上式取 $\lambda X_L\ge k$，故所需常数可用下端门槛一，不随 $k$ 变。取 $k$ 固定充分大，下端的值至多为上端的一半，得到 (2)。

## 短距离贡献

由[实场标记路平均](../../continuity/noisy-path.md#一条带削弱参数的路)，当 $E$ 给出原角子表或不给时，
$$
             \sum_{|i-j|_\infty\le l}\mathbb E\|C_{ij}(u)\|_{\rm HS}^2
                                               \le C X_l .
$$
只用矩阵范数有界及其一阶平均的二点上界。若另有[非零全格距磁极限](../endpoint/strict.md)，记 $p=3-2\Delta>3/2$。取 $\lambda\to0$、$\lambda X_L\ge k$，$r_\lambda$ 为 $X_r\ge1/\lambda$ 的首个半径。则
$$
                      d_\lambda/(N\lambda^2)\asymp
                        X_{r_\lambda}^2/r_\lambda^3
                                    =r_\lambda^{2p-3+o(1)} .
$$
取任意 $0<\zeta<2-3/p$，短距 $l=r_\lambda^\zeta$ 的贡献在 (2) 中为低阶量。故 (2) 两边可比在只保留 $|i-j|_\infty>r_\lambda^\zeta$ 后仍成立。这里控制了响应的最低传播距离，尚未得到超过 $r_\lambda$ 很多以后对完整格点资料的屏蔽上界。
