# 零磁化下的整数半径记录

取三维最近邻铁磁单位球面模型，$N\ge5,\ \beta>0$，最大平移不变态磁化长度 $m_*=0$。记 $\pi$ 为唯一平移不变 Gibbs 态，$\eta$ 为任意[零场可逼近态](../../os/vector/fixed.md)，不要求平移不变。在体磁化起点 $\beta_{\rm ord}$，这些假设关于温度的部分由[边界点定理](../../continuity/boundary.md)给出。

固定正交分块
$$
 s_i=(p_{i1},\ldots,p_{ik},u_i),\qquad
 d_a=\dim p_{ia}\in\{1,2,3,4\},\quad
 l=\dim u_i\in\{3,4\},\quad d=\sum_a d_a=N-l\ge2.
$$
可以取 $k=\lceil N/4\rceil-1$，例如 $N=5$ 时取 $d=2,l=3$。下面给出从原自旋到每点 $k$ 个非负整数的局部随机观测，使
$$
 \boxed{\qquad
 \|\eta-\pi\|_{\rm TV}=\|\eta_{\boldsymbol n}-\pi_{\boldsymbol n}\|_{\rm TV}.
 \qquad}                                                            \tag{1}
$$
这是整格总变差。观测在相距超过一的点条件独立，有所有指数矩，且每点整组整数同时为零的条件概率有统一正下界。特别在 $5\le N\le8$ 时只需每点一个非负整数。证明沿用[高斯记录](../../ising-ii/noisy.md)与[四分量分块](../../ising-ii/quartet.md)，另加一次局部抽样，最后不保留任何高斯值。

## 抽样

令 $p_i=(p_{ia})_a$。给定自旋，在每条边 $ij$ 独立抽标准 $d$ 维高斯 $G_{ij}$，令
$$
 W_{ij}=G_{ij}+\sqrt\beta(p_i+p_j),\qquad
 b_i=\sqrt\beta\sum_{j\sim i}W_{ij},\qquad b_i=(b_{ia})_a.
$$
给定这些量及自旋，在每点每块独立抽取 $n_{ia}\in\mathbb N_0$，概率为
$$
 \Pr(n_{ia}=n\mid s,W)=
 \frac{(z_{ia}^2/4)^n}{n!(d_a/2)_n\,\Phi_{d_a}(z_{ia})},\qquad
 z_{ia}=|b_{ia}|\,|p_{ia}|,\qquad
 \Phi_q(z)=\int_{S^{q-1}}e^{z x_1}d\omega(x)
     =\sum_{n\ge0}\frac{(z^2/4)^n}{n!(q/2)_n}.
                                                                    \tag{2}
$$
$(c)_n$ 表示上升阶乘，$q=1$ 时 $\Phi_1=\cosh$。只输出 $\boldsymbol n=(n_{ia})$。因为 $1\le\Phi_q(z)\le e^{|z|}$，固定 $c>0$ 时条件指数矩按 (2) 至多为 $\exp(e^{c/2}\sum_a |b_{ia}|)$。各 $b_i$ 是固定方差、均值有界的高斯平移，故再给定原自旋取平均仍有统一上界。同理由 $\exp(-\sum_a|b_{ia}|)$ 的条件均值得到全零概率下界。

## 给定记录后的径向律

先在有限图上用对应的 $J_{ij}$ 代替 $\beta$，令 $D_i=\sum_jJ_{ij}$。给定 $W$ 后原自旋的权正比于
$$
 \exp\left(\sum_{ij} J_{ij}u_i\cdot u_j+
       \sum_i(b_i\cdot p_i-D_i|p_i|^2/2)\right).
$$
乘上 (2) 的抽样概率，再把各块 $p_{ia}$ 的方向积分掉，正好消去全部 $\Phi_{d_a}$ 分母。剩下的 $b$ 因子只含记录本身。记 $K_i=\sum_a n_{ia}$。原先验给定 $u_i$ 后，$|p_{ia}|^2/(1-|u_i|^2)$ 组成参数为 $(d_a/2)_a$ 的 Dirichlet 向量，故在给定 $W,\boldsymbol n$ 后有下列完整描述。

* $u$ 在单位球内相对于体积乘积的密度正比于
$$
 \exp\left(\sum_{ij}J_{ij}u_i\cdot u_j\right)
       \prod_i (1-|u_i|^2)^{d/2+K_i-1}
                   \exp[-D_i(1-|u_i|^2)/2].                         \tag{3}
$$
* 给定 $u$，各点的上述 Dirichlet 向量独立，参数改成 $(d_a/2+n_{ia})_a$。只有一个分块时比例恒为一。

这两条均不再用 $W$，所以可直接把高斯变量丢掉。特别要区分 $K_i$ 与 $\boldsymbol n_i$，前者足以确定 (3)，恢复各分块的长度则在这里使用后者。

## 软球模型

对 (3) 加非负局部点积源 $V=\sum_{i\le j}v_{ij}u_i\cdot u_j$ 及齐向场 $hX_i$，$X,Y$ 为 $u$ 的两个正交坐标。[软自旋二点夹逼](../../ising-ii/noisy.md#软自旋的二点夹逼)适用，
$$
 \langle Y_iY_j\rangle_{h,V}
   \le l^{-1}\langle u_i\cdot u_j\rangle_{0,V}
   \le\langle X_iX_j\rangle_{h,V}.
                                                                    \tag{4}
$$
确实，单点密度关于 $t=|u_i|^2$ 的对数是
$(d/2+K_i-1)\log(1-t)-D_i(1-t)/2$，为凹函数，附加对角源仍然如此。

对固定 $h>0$ 的居中收敛，还需纵向协方差支配。将 (3) 写成 $S^l$ 上的 $(q_i,u_i)$，$q_i\ge0$，在原均匀球面概率上加权
$$
 \mathbf1_{\{q_i\ge0\}} q_i^{d+2K_i-1}
          \exp[-D_i q_i^2/2-v_{ii} q_i^2].
$$
这是连续对数凹权，因为 $d\ge2$。半球投影到 $u_i$ 的密度正比于 $1/q_i$，给出 (3) 和对角源，差一常数。$q$ 方向没有边耦合。活动坐标可取 $q,X$，剩下至少两维。因而[余维二的协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配) 给 $|\operatorname{Cov}(X_i,X_j)|\le\langle Y_iY_j\rangle$，允许额外常号局部 $X$ 场。

由[正场下的加权旋转](../../ising-ii/positive.md#加权旋转)，固定小窗到距离 $R$ 壳的横向核之和至多为 $C_h e^{-c_h R}$，对全部记录一致。壳上把 $X$ 场提高 $M=e^{c_h R/2}$，小窗的纵向均值只变 $O_h(e^{-c_h R/2})$。对满足 $K_i\le C_0(1+|i|)$ 的记录，壳自旋趋于 $e_X$ 的速度足以将它固定。具体地，单点忽略有界的邻边、$D_i$ 项及原有场，(3) 是均匀 $S^{N+2K_i-1}$ 前 $l$ 个坐标乘 $e^{M X_i}$。对这个球面的旋转分部积分给
$$
 \mathbb E(1-X_i^2)=(N+2K_i-1)\mathbb E X_i/M .
$$
在 $X_i\ge0$ 时 $1-X_i\le1-X_i^2$，在 $X_i<0$ 时概率至多 $e^{-M/2}/\Pr_0(X_i\ge1/2)$，分母由单点球面密度至少为 $e^{-C(N+2K_i)}$。恢复有界项只改变常数，故 $R^2\max_{|i|_\infty=R}\mathbb E|u_i-e_X|\to0$。记录的增长条件由 (2) 的指数尾几乎必然满足，且对有限图内部固定壳有一致尾估计。

锁定壳后，内部只用壳内记录。由[纵向读数确定软球律](../../ising-ii/noisy.md#固定正场时的共同内部极限)，给定记录的正场模型有共同内部极限 $\mu_{\boldsymbol n,h}$。具体地，额外加在固定小窗上的非负 $X$ 场可任意取，积分这些均值恢复带 $V$ 的 $X$ 矩母函数。再将该小窗的共同 $X$ 场送到无穷，全部 $u_i$ 集中于 $e_X$，从而恢复 $V$ 的归一化常数。局部 Gram 矩阵和全部 $X$ 坐标遂有唯一的联合律，余下的共同正交对称性确定完整律。

## 平稳参考与共同部分

将 $\pi,\eta$ 分别和 (2) 的观测拼合。有限图中给定记录的 (4) 乘回中项分母，再乘任意非负记录柱函数。先固定壳半径过局部极限，随后按上节的壳误差及记录尾界增大半径，故 $\pi$ 或 $\eta$ 给定记录后的 $u$ 条件律 $\lambda_{\boldsymbol n}$ 都满足
$$
 \mu_{\boldsymbol n,h,V}(Y_iY_j)\le
 \frac{\lambda_{\boldsymbol n}(e^V u_i\cdot u_j)}
      {l\lambda_{\boldsymbol n}(e^V)}
 \le\mu_{\boldsymbol n,h,V}(X_iX_j).                                \tag{5}
$$
有限块的 Dirichlet 补全也以相同方式传到极限，直接用给定 $u,\boldsymbol n$ 的局部连续核测试即可。

为使两端在参考记录下靠拢，保留 $\pi$ 的 $(W,\boldsymbol n)$，按 $\mu_{\boldsymbol n,h}$ 补全 $u$，再按前述 Dirichlet 及原来以 $b_{ia}$ 为场的条件角分布补全 $p$。当 $h\downarrow0$ 时，任一联合聚点给定 $(W,\boldsymbol n)$ 的 $u$ 条件律满足 (3) 的零场 DLR 核，且另两步补全仍精确。后者的连续性在 $u$ 趋向单位球边界时由 $p$ 的长度趋零得到。

此聚点与原参考联合律在大盒的相对熵至多为表面积阶。确实，给定全部 $(W,\boldsymbol n)$，盒内 $u$ 在两律中均与同一自由盒密度之比介于 $e^{\pm C|\partial Q|}$，因为外界只出现在跨界 $u$ 边。两步补全核完全相同，随后积分记录并投影到自旋保持此界。聚点为平移不变律，因而由[表面积相对熵论证](../../ising-ii/quartet.md#固定一个方向块)，自旋边缘等于 $\pi$。这里不需从该自旋边缘重新识别高斯和整数的联合分布。

特别对每组固定 $V,i,j$ 有
$$
 \int \mu_{\boldsymbol n,h}(e^V(X_iX_j-Y_iY_j))\,d\pi_{\boldsymbol n}
 \longrightarrow0 .
$$
由 (5) 的非负夹口和 $e^V$ 的统一正下界，取对角子列可同时使所有点对及有理 $V$ 的夹口在 $\pi_{\boldsymbol n}$ 几乎处处趋零。沿 $V$ 乘子积分得两个条件律有相同的局部 Gram 矩阵分布，$u$ 的正交对称性给完整条件律相同。这里结论只需在两记录律的共同部分成立。再用 Dirichlet 补全，得所有分块半径的条件律也相同。由[半径保留总变差](../../ising-ii/quartet.md)及数据处理，先后比较自旋、整组分块半径、整数记录，即证 (1)。

上式没有排除整数记录本身的奇异部分。它把剩余的区分问题转到一个局部生成、条件有限程依赖的离散观测上。
