# 极点条数下全部起点相对独立抽样的平方密度

**研究推导，待复核。** 第一部分在任意有限零场球面铁磁图上，允许确定半径，整数 $N\ge2$。取任一非负磁窗 $f$，$X=\sqrt2\,s^1$，$z=s^1+\mathrm i s^2$，$G_{ij}=\langle X_i X_j\rangle$，$\langle X_f^2\rangle=1$。写
$$
     h_i=(G f)_i,\qquad \pi_i=f_i h_i,\qquad
     d=1-\langle X_f^4\rangle/3,\qquad
     \eta=d^{1/4},\quad\tau=\sqrt d .
$$
只用 $\pi$ 的支撑，取
$$
    S_{ij}=1-\frac{\langle z_i z_j\bar z_f^2\rangle}{2 h_i h_j},
    \quad s_i^*=\sum_j S_{ij}\pi_j,\qquad
    K_{ij}=G_{ij}/(h_i h_j).
$$
$S$ 半正定、逐项在 $[0,1]$，$\sum_{ij}\pi_i\pi_j S_{ij}=d$，见[两对的亏损](strong.md#一张有限图上的比较)。

取 $m$ 条带编号的 $f\to f$ 指定普通桥，按[共同扣除的测度](../largefield/remainder.md#图与记号)记为 $\Pi_m$，质量 $p_m$，归一后 $\mathcal P_m$。每条都只保留起点，或预先选定保留两个端点中的一枚。桥与桥之间没有独立假设。对位置表 $\mathbf i=(i_1,\ldots,i_m)$ 置
$$
       g_m(\mathbf i)=
            \frac{\langle z_{i_1}\cdots z_{i_m}\bar z_f^m\rangle}
                                      {m!\prod_{j=1}^m h_{i_j}} .
$$
令 $g_0=1$。在 $\Pi_m$ 下起点表的密度相对于 $\pi^{\otimes m}$ 恰为 $g_m$。按[实际时间的指定链](../traceaxis/active.md#普通链的绝对时间)展开，所有 $z$ 必接到 $\bar z_f$，每个匹配都给相同的指定桥积分，恰有 $m!$ 种。于是 $\mathbb E_{\pi^{\otimes m}}g_m=p_m$。

## 一枚起点的改变量

对任意表，包括重合位置，均有
$$
     \boxed{\quad
         0\le g_m(\mathbf i)-g_{m+1}(\mathbf i,x)
                      \le \mathrm e \sum_{j=1}^m S_{x i_j}.
          \quad}                                                   \tag{1}
$$
特别 $g_m\le1$。证明中把所有终点只接到同一根窗，是为了对起点变量使用实稳定性。

令 $Z_i=z_i/h_i$，写
$$
      P(t)+u Q(t)=\left\langle
                   e^{\bar z_f}(1+u Z_x)
                            \prod_{j=1}^m(1+t Z_{i_j})\right\rangle .
$$
两多项式常数项均为一。右边是二元实稳定多项式。确实按[两类独立平面源](../../continuity/cone-source.md#两个独立荷源及定向作用)，先给每个标号独立变量，负荷源固定 $f$，正荷源的标量系数各在上半平面。由总荷平衡，可将正源同时旋转 $-\pi/2+\epsilon$，负源反转相反角，使所有非零源系数都在右半平面，$\epsilon$ 可依赖当前系数。坐标零源用正小尾和 Hurwitz 处理。
这给正源变量的上半平面稳定性，系数由配对非负。再按[中心化单腿的一次截取](../largefield/center.md#中心化单腿)对各独立变量只留零、一次项，最后合并为 $t$。也可在所引的齐次荷源逼近上作截取，紧一致取极限。

写 $P(t)=\prod_{j=1}^m(1+\lambda_j t)$，其中 $\lambda_j\ge0$，缺次数补零。$P'(0)=m$ 给 $\sum_j\lambda_j=m$。当 $\Im t>0$ 时，$Q/P$ 的虚部非正，否则 $u=-P/Q$ 在上半平面。故可写
$$
           \frac{Q(t)}{P(t)}
                  =b_0+\sum_{\lambda_j>0}\frac{b_j}{1+\lambda_j t},
              \qquad b_j\ge0,\qquad b_0+\sum_j b_j=1 .
$$
确实各极点在负实轴，局部半圆给极点至多一阶且留数非负，多项式部分至多一次、一次系数非正，再由正实轴上函数非负知只剩非负常数。相同的极点只用一项。原点求导得
$$
           \sum_j b_j\lambda_j
                       = P'(0)-Q'(0)=\sum_{j=1}^m S_{x i_j}.
$$
取最高次，
$$
    g_m-g_{m+1}
           =[t^m](P-Q)=\sum_{\lambda_j>0} b_j\lambda_j
                                                 \prod_{l\ne j}\lambda_l .
$$
其余 $m-1$ 根乘积至多 $(m/(m-1))^{m-1}\le\mathrm e$。$m=1$ 用空积，$m=0$ 直接成立，得到 (1)。

## 起点的平方误差

设 $\|\cdot\|_2$ 用 $\pi$ 或其相应张量幂。由独立抽样下的 Efron–Stein 不等式和 (1)，
$$
   \boxed{\quad
      \|g_m-p_m\|_2^2
             \le \mathrm e^2
                \big(m^2\|S\|_2^2+m^3\|s^*\|_2^2\big),
                 \qquad
      \|s^*\|_2^2\le d\,\|S\|_2 .
       \quad}                                                      \tag{2}
$$
具体地，对每个槽位，用删去该槽的 $g_{m-1}$ 代替其余坐标给出的条件均值，只会增加均方误差。按 (1) 展开平方后，同一伙伴和不同伙伴分别给 $\|S\|_2^2,\|s^*\|_2^2$。第二式来自 $S$ 在 $L^2(\pi)$ 的半正定性及 $\langle1,S1\rangle_\pi=d$。

若沿有限图列 $d\to0$ 且 $K^2$ 在 $\pi\otimes\pi$ 下一致可积，则对每个 $C<\infty$，
$$
      \sup_{m\tau\le C}
           \chi^2\!\left(
               \operatorname{Law}_{\mathcal P_m}(\mathbf i)
                                \,\middle\|\,\pi^{\otimes m}\right)
                  =\sup_{m\tau\le C}
                               \|g_m/p_m-1\|_2^2\longrightarrow0 .
                                                                    \tag{3}
$$
由[行集合 (4)](strong.md#大矩阵元的行集合)，$\|S\|_2=o(\eta^2)=o(\tau)$，另有[$p_m$ 的正下界](../largefield/remainder.md#停在第-m-条桥)。

若 $\|K\|_q\le C_q$ 对某个固定 $q>2$ 成立，取 $\zeta=(2q-4)/(2q-1)$，则由[行集合 (5)](strong.md#大矩阵元的行集合)
$$
     \|g_m-p_m\|_2^2
              \lesssim_q (m\tau)^2\eta^\zeta+
                                      (m\tau)^3\eta^{\zeta/2}.
                                                                    \tag{4}
$$
因此 (3) 的误差为 $O_{C,q}(\eta^{\zeta/2})$。而且存在 $c_q>0$ 使
$$
                  m\tau\le c_q\sqrt{\log(1/\eta)}
$$
时 (3) 仍有严格幂次的上界。为此取均值 $2m$ 的 Poisson 变量 $J$。由[不重号概率](../largefield/remainder.md#停在第-m-条桥)，
$$
         p_m\ge \mathbb E p_J-\Pr(J<m)
                   \ge e^{-2m^2d}-e^{-c m}
$$
其中 $c>0$ 是数值常数。上面的范围内 $m d=o(1)$，故 $m$ 超过固定常数后下界至少为 $\frac12 e^{-2m^2d}$，有界 $m$ 直接用 $1-p_m\le\binom m2 d$。用 (4) 并取 $4c_q^2<\zeta/2$ 即可。

三维最近邻单位球面在偶周期磁化率端点先取周期热力学极限。沿 W 与可积二荷纪录，固定有限 $N\ge3$，用[主磁窗](../largefield/pressure.md#初始强场的重叠) $f$ 的方差一单位，$\pi_i\asymp R^{-3}$，$K_{ij}\lesssim(R/(1+|i-j|))^\rho$。任取 $2<q<3/\rho$ 满足上述条件。

因此即使按此前所有起点自选检验，在这些范围内也有
$$
 \sum_{j=1}^m\mathbb E_{\mathcal P_m}
    \|\operatorname{Law}(i_j\mid i_1,\ldots,i_{j-1})-\pi\|_{\rm TV}^2
   \le \tfrac12\log\bigl(1+\|g_m/p_m-1\|_2^2\bigr).
                                                                    \tag{5}
$$
这里总变差为事件差的上确界。对条件律用 Pinsker，合计相对熵链式法则，最后比较二阶 Rényi 散度即可。特别可以先抽更多条再看任意固定位置的子列，旧起点联合律仍被 (3) 控制。这没有给出看到先前完整路径时的同一估计，也没有把一条桥的两端认成独立。
