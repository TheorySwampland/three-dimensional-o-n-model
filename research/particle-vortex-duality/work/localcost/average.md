# Maxwell 高斯平均下的回路误差

**研究推导，待复核。** 加强[恒场行列式](gaussian.md)。若只对每份联络取上确界，中心化面引起的误差是其振幅的三半次。保留 Maxwell 高斯积分，可以将其代价降到电荷的二次。这里用的是正指数矩估计，可同时用于配分的上下界。

## 结论

粗周期边长 $n$，细周期边长 $sn$，$s=5^j$，允许 $s=1$。取 $0<g\ll1$，$g'=g/\sqrt s$。在粗格实恰当面空间上，令 $W$ 有以 Lebesgue 为底的归一密度
$$
               \exp[-\|\Pi W\|_2^2/2]
$$
乘一常数。$\Pi$ 是[闭面极小提升](../step/period.md#有周期的纯角能量)，在 $s=1$ 为恒等。也可把这个高斯条件于任意中心对称凸集，要求该集有正概率。

令细圆周联络 $A$ 的各面相位满足
$$
      \exp(i F),\qquad
      F=\frac{2\pi}{s^2}\ast^{-1}\theta+g'\Pi W,\quad
                  n^2\theta\in\mathbb Z^3.
$$
不要求 $F$ 为主角。以[零绕圈桥](gaussian.md#两份软钉)的 $b_l(A)$ 表覆盖格上闭合的长度 $l$ 回路损失，已按细根点取平均。令 $0\le p_l\le1$ 是任意确定权，
$$
 \begin{aligned}
    \mathcal D_p(A)&=s^3\sum_{l\ge1} p_l b_l(A)/l,\\
    \mathcal D_p^0(\theta)&=s^3\sum_{l\ge1}\frac{p_l}l E_0\left[
       \mathbf1_{\{S_l=0\}}\big(1-\cos(2\pi\theta\cdot\mathcal A_l/s^2)\big)
                                                                      \right].
 \end{aligned}
$$
上标零表示只保留常场。对任意预给 $c_*>0$，$g$ 充分小后，
$$
    \boxed{\quad
        \log\mathbb E\exp\!\left[
                 c_* n^3|\mathcal D_p(A)-\mathcal D_p^0(\theta)|
                         \right]\le C_{c_*} n^3 g^2 .
         \quad}                                                     \tag{1}
$$
常数与 $s,n,\theta,p_l$、条件凸集及平坦联络部分无关。因只读覆盖格闭路，给定 $W$ 的上述读数不依赖平坦部分。

## 由两种桥界得到算子范数和迹

先取未加条件的高斯，令 $D$ 为不除格距的外差分，$\Delta$ 为正格 Laplace。取细键表
$$
            w=g'D^*\Delta_+^{-1}\Pi W .
$$
因 $\Pi W$ 恰当，$dw=g'\Pi W$，$\|w\|_2^2=(g')^2(\Pi W,\Delta_+^{-1}\Pi W)$，下标 $+$ 的逆在零频取零。置
$$
       T_l(w)=\frac1{(sn)^3}\sum_x
              E_0\left[\mathbf1_{\{S_l=0\}}
                                  \left|\oint_{x+S}w\right|^2\right].
$$
有
$$
  T_l(w)\le \frac{C}{(sn)^3}
        \min\big(\sqrt l\,\|dw\|_2^2,\ l^{-1/2}\|w\|_2^2\big).
                                                                    \tag{2}
$$
第一项是[离散桥面积估计](../gauge/coulomb.md#闭游走的充分条件)按有限周期根点的 Fourier 和。第二项直接拆成两半，每半从原点起，另一半的回返代价至多 $Cl^{-3/2}$。在自由步进中因 $D^*w=0$，每步的实积分为鞅差，对平移根均匀平均后每步二阶矩至多 $C\|w\|_2^2/(sn)^3$。这只用闭合步列在无限格而非按周期回返。

对完整高斯和 $U=\Pi W$，$U$ 是其像空间上的标准高斯，秩至多 $3n^3$，因而
$$
        \mathbb E\|dw\|_2^2\le C g^2 n^3/s,\qquad
        \mathbb E\|w\|_2^2\le C g^2 n^3 s .                        \tag{3}
$$
第二式使用 $\Delta_+^{-1}$ 的前 $3n^3$ 个最大本征值之和至多 $C n^3 s^2$。确实对 $0<|k|\le1/s$，按细环面的格频 $k$ 求 $C|k|^{-2}$ 之和至多 $C(sn)^3/s$，其余每项至多 $Cs^2$。任一秩至多 $3n^3$ 的正交投影与该逆配迹都不超过这一总和。

取 $L=\lceil s^2/g^2\rceil$，记非负二次型
$$
               R(U)=\frac{n^3s^3}{2}
                         \sum_{1\le l\le L}\frac{T_l(w)}l .
$$
它作用在 $U$ 的像空间上。由 (2) 第一项，
$$
                  R(U)\le C(g')^2\sqrt L\,\|U\|_2^2
                                    \le Cg\|U\|_2^2 .
$$
但是迹的估计可以再小一个 $g$。对 $l\le s^2$ 使用 (2) 第一项，对 $l>s^2$ 用第二项，再代 (3) 得
$$
   \mathbb E R(U)
       \le Cg^2 n^3\left(
               s^{-1}\sum_{l\le s^2} l^{-1/2}
                         +s\sum_{l>s^2}l^{-3/2}\right)
                       \le C'g^2n^3 .                              \tag{4}
$$

## 指数矩

[根点平移时扰动的一次消去](gaussian.md#对根求和消去扰动的一次项)对所有 $\theta$ 都成立，也允许真实面超过主支。长度不超过 $L$ 的误差乘 $n^3$ 由 $R(U)$ 控制。其余长度直接用回返概率，总误差乘 $n^3$ 至多
$$
                 C n^3 s^3 L^{-3/2}\le C n^3 g^3 .
$$
记 $R(U)=(U,R_0U)$。由算子范数界，$g$ 充分小时 $2c_*\|R_0\|\le1/2$。对标准高斯，
$$
          \log\mathbb E e^{c_*R(U)}
              =-\tfrac12\log\det(I-2c_*R_0)
              \le 2c_*\operatorname{Tr}R_0
              \le C_{c_*} n^3 g^2.
$$
若条件于中心对称凸集，$U$ 的全部实线性指数矩至多为原来的高斯上界。由[平移凸集的高斯质量](../current/hessian.md)完成平方即可，因为从 $W$ 到 $U$ 是到像上的线性同构。对独立标准高斯 $\xi$ 积分 $\exp(\sqrt{2c_*}\,(\xi,R_0^{1/2}U))$，仍得到同一二次指数上界。合并即证 (1)。

这里同时需要低频的面积抵消和高频的一级势界。若只用秩估计和第一项至 $L$，迹界只会是 $O(g n^3)$。
