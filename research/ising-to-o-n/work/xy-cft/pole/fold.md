# 真二荷重叠的双号折叠正性

**研究推导，待复核。** 有限零场铁磁 XY 图，两份独立自旋 $z_i=e^{\mathrm i\theta_i}$、$z'_i=e^{\mathrm i\theta'_i}$。写
$$
     Y_i=z_i^2,\qquad Y'_i=(z'_i)^2,\qquad
     L_i=\tfrac12(Y_i\bar Y'_i+\bar Y_i Y'_i).
$$
对任意有界非负 Borel 函数 $W=W((L_i)_i)$，使用原两份独立图的期望。$W$ 无须单调、分解或逐项 Fourier 系数非负。以下结论对固定有限位置及连续权传到无限格自由态。

## 二荷与两枚普通腿

若 $F=\bar z_u\bar z_v$，$F'$ 用带撇自旋，允许 $u=v$，则
$$
  \boxed{\quad
      \big|\langle Y_x F' W\rangle\big|
                    \le \langle Y_x F W\rangle .
         \quad}                                                     \tag{1}
$$
同一结论适用于这些 $F$ 的非负线性组合。下文另给出任意多枚普通腿时的带号正性。

令 $\theta=\alpha+\delta,\theta'=\alpha-\delta$，取 $\alpha,\delta$ 各自的 Haar 测度即可。于是 $L_i=\cos4\delta_i$。写
$$
 U_i=(z_i+z'_i)/2=e^{\mathrm i\alpha_i}\cos\delta_i,\quad
 V_i=(z_i-z'_i)/(2\mathrm i)=e^{\mathrm i\alpha_i}\sin\delta_i,
$$
$$
 U_i^{(2)}=(Y_i+Y'_i)/2=e^{2\mathrm i\alpha_i}\cos2\delta_i,\quad
 V_i^{(2)}=(Y_i-Y'_i)/(2\mathrm i)=e^{2\mathrm i\alpha_i}\sin2\delta_i .
$$
共轭腿按同样约定。下列两类词乘 $W$ 的期望均非负。

1. 任意枚 $V^{(2)}$ 与任意普通 $U,V$ 腿。
2. 任意枚 $U^{(2)}$ 与任意普通 $U$ 腿。

第一类由 $V^{(2)}=2UV$ 和[复折叠正性](../endpoint/degree.md#在复坐标上施行折叠)。也可直接展开边上的
$\exp(2J_{ij}\cos(\alpha_i-\alpha_j)\cos(\delta_i-\delta_j))$。每条边副本在 $\alpha$ 层取一个方向，在 $\delta$ 层选 $\cos$ 或 $\sin$ 的实色，剩下的系数非负。$\alpha$ 积分给流守恒，$\delta$ 的两个实色符号逐点积分后，要么为零，要么是非负绝对值乘积。

## 第二类词的符号展开

按上面展开后，固定边副本及 $\alpha$ 方向。守恒使每点的边副本度数加上该点普通 $U$ 腿数为偶数。对 $\delta$ 固定 $r_i=|\cos2\delta_i|$，令 $\tau_i=\operatorname{sgn}(\cos2\delta_i)$。此时 $W$ 只依赖 $r$，且在剩余的 Haar 条件分布中 $\tau_i$ 与 $\cos\delta_i,\sin\delta_i$ 的两个符号均为独立公平符号。零测的边界值可略去。

给每条副本选色 $\sigma_e=+1$ 表示余弦，$-1$ 表示正弦。普通腿固定视为 $+1$ 色。对两个实色符号求和后，每点需 $\prod_{e\ni i}\sigma_e=1$，即负色度数为偶数。正色度数连同普通腿自动为偶数。每个边端及每个普通腿的绝对值为
$$
      \sqrt{(1+r_i\tau_i\sigma_e)/2}
          =c(r_i)\exp(J_i\tau_i\sigma_e),
      \qquad J_i=\tfrac14\log\frac{1+r_i}{1-r_i}\ge0.
$$
普通腿在右边用 $\sigma_e=1$。每枚二荷腿留下 $r_i\tau_i$。因此除去固定非负因子，需对全部 $\tau,\sigma$ 求和一个 $\tau$ 单项式乘如下权，
$$
    \prod_i\frac{1+\prod_{e\ni i}\sigma_e}{2}
       \prod_{i,e\ni i} e^{J_i\tau_i\sigma_e}
       \prod_i e^{n_i J_i\tau_i},
$$
$n_i$ 是普通腿数。各因子在符号单项式中的系数非负，故所取矩非负。由绝对可积性可在原展开上求和。得第二类结论。

## 两根外腿和一枚转移标记

取 $F=\bar z_u\bar z_v$，允许 $u=v$。第二类给 $U^{(2)}_x\bar U_u\bar U_v$ 非负，第一类给 $V^{(2)}_x\bar U_u\bar V_v$ 非负。因 $W$ 在每一份自旋全局变号下不变，两外腿分居两份的交叉项都为零。因此上述两式分别给 $\langle Y_x F W\rangle\pm\langle Y_x F'W\rangle\ge0$，即 (1)。

特别令 $W=\exp(\sum_j t_jL_j)$，全部 $t_j$ 为任意实数，除以 $\langle W\rangle$，将两种带号响应记为 $D_\pm(t)$。有
$$
        D_\pm(0)=H_{uv}(x),\qquad
        \partial_{t_j}D_\pm(0)
               =\pm\tfrac12 C(2x-2j)H_{uv}(j).                     \tag{2}
$$
这是由两层分别中性所得，没有普通二点卷积项。对 $u=v$，(2) 的右边正是真二荷两段乘积的一半。对多次插入，用 $q_{jk}=j-k$，同层部分的混合二阶导为
$$
   \left.\partial_{t_j}\partial_{t_k}
    \frac{\langle Y_x F W\rangle}{\langle W\rangle}\right|_{0}
      =\frac{C(2q_{jk})}{4}
       \big[C(2x-u-v+2q_{jk})+C(2x-u-v-2q_{jk})
                           -2C(2q_{jk})H_{uv}(x)\big].               \tag{3}
$$
跨层部分的二阶导为零。式 (3) 已扣真空，但尚不能从分离位置的比较得到任意多标记在短距离上的一致余项。

## 普通词的奇偶投影

若 $F$ 有 $n$ 枚普通腿，将它们按原取向分别改成 $U$ 或 $V$，$V$ 所在位置的子集记 $S$。第一类中配 $V^{(2)}_x$ 时，每个 $S$ 都可非负使用。第二类中配 $U^{(2)}_x$ 时只能直接使用 $S=\varnothing$。把普通词拆到两份时，$W$ 的单层变号只强制两份各有偶数枚，并不会使所有混合的偶子集消失。因此当 $n>2$ 时，上述两类正性给出的是混合矩之和的比较。式 (1) 在本页仅对 $n=2$ 及其正平均成立，尚未把所有混合偶子集从第二类中消去。
