# 从真实时间空档到两份模的全部奇异值

**研究推导，待复核。** 这是只用标准子空间和正能谱的结论。取有共同循环分离真空 $\Omega$ 的两份 von Neumann 代数 $M,L$。设 $D\Omega=0$，$D\ge0$，$D$ 的本征值计重数升排为 $E_1,E_2,\ldots$，各有界带有限维。只须
$$
      e^{itD}M e^{-itD}\subset L\qquad (|t|<r)
                                                                    \tag{1}
$$
对某个 $r>0$ 成立。在三维自由 XY 的任一伸缩不动磁聚点，可取完整物理径向能量 $D_{\rm p}$，$M$ 为一片，$L=N'$ 为正离另一片 $N$ 的对易子。因[真实圆柱局部作用](../fixed/group.md#表示与局部几何)，有正的共同 $r$。本页不要求两片能由两个互不相交的球分别包含。

## 结论

令 $\Delta_M,\Delta_L$ 为真空模算子。存在唯一收缩 $T$ 满足
$$
              T\,\Delta_M^{1/4}\xi=\Delta_L^{1/4}\xi
                     \quad(\xi\in\operatorname{Dom}\Delta_M^{1/4}).
$$
它紧，所有正整数 $k$ 有
$$
      \boxed{\qquad
          \prod_{j=1}^k s_j(T)
                 \le \exp\left(-\frac r2\sum_{j=1}^k E_j\right).
          \qquad}                                                    \tag{2}
$$
从而对每个 $p>0$，
$$
              \sum_j s_j(T)^p
                           \le\operatorname{Tr}e^{-prD/2}.           \tag{3}
$$
在本模型中，右侧有[完整物理径向热迹上界 (1)](../copy/purity.md#结论)。例如 $s_j(T)\le C\exp(-c r\log^{3/2}j)$，$r$ 可限于固定有界区间。$N=L'$ 时，对所有 $X\in M,\ Y\in N$，
$$
       \omega(XY)=\langle T\Delta_M^{1/4}X^*\Omega,\,
                                          \Delta_N^{1/4}Y\Omega\rangle .
                                                                    \tag{4}
$$
这是[两盘的带权矩阵估计](../membrane/quarter.md#两盘的带权矩阵估计)中同心传递的任意形状上盖。此处不声称一般形状能达到球面上的精确伸缩系数。

## 把中心竖线送进真实空档

记模共轭为 $J_M,J_L$。由 (1) 在 $M\Omega$ 上直接有
$$
        \Delta_L^{1/2} e^{itD}\xi
                  =J_L e^{itD}J_M\Delta_M^{1/2}\xi
                        \qquad(|t|<r).
                                                                    \tag{5}
$$
确实两边先左乘 $J_L$ 就是真实 Tomita 对合的交换。$M\Omega$ 为图核心，闭性给出在 $\operatorname{Dom}\Delta_M^{1/2}$ 上的式子。

在 $0\le\Re z\le1/2$ 取
$$
        w=\pi(z-1/4),\qquad
        t(z)=-ir\tan w,\qquad
        h(z)=\frac r{2\cos^2 w}.
$$
中央线上 $t(1/4+iv)=r\tanh(\pi v)$，始终属于 (1) 的开时间段。左半条带 $\Im t\ge0$，右半条带 $\Im t\le0$，两条外边都满足
$$
                           |h(z)|=|\Im t(z)| .
$$
而 $t(1/4)=0,\ h(1/4)=r/2$。

取 $x,y$ 分别在 $\log\Delta_L,\log\Delta_M$ 的紧谱带中，内积按第二槽线性。在两个半条带分别定义
$$
   F_{x,y}(z)=
    \begin{cases}
     \left\langle\Delta_L^{\bar z}x,\,
                      e^{it(z)D}\Delta_M^{-z}y\right\rangle ,
                                       &\Re z\le1/4,\\
     \left\langle\Delta_L^{\bar z-1/2}x,\,
              J_L e^{i\overline{t(z)}D}J_M
                                  \Delta_M^{1/2-z}y\right\rangle ,
                                       &\Re z\ge1/4.
    \end{cases}                                                      \tag{6}
$$
两个反酉及时间参数的共轭使第二式全纯。各项的热因子都是收缩，两端的谱带只收固定常数。由 (5) 两表达式在中央线上相合，故 (6) 是有界全纯函数，连续到外边。

## 同时保留体积收缩

取任意两组正交归一向量 $x_1,\ldots,x_k$ 和 $y_1,\ldots,y_k$，分别满足前述谱带条件。令 $E^{[k]}=\sum_{j\le k}E_j$。在左外边，矩阵 $(F_{x_a,y_b}(z))$ 是 $e^{it(z)D}$ 在两组单位正交表间的压缩。故其行列式模至多
$\exp(-|\Im t(z)| E^{[k]})$，只须将热因子在第 $k$ 个外幂上对角化。右外边两次反酉不改奇异值，得到同一估计。于是
$$
           \exp\!\big(h(z)E^{[k]}\big)
                          \det(F_{x_a,y_b}(z))_{a,b\le k}
$$
在两条外边模均至多一，且在全条带有界。取中点即得 (2) 的行列式上界。

$k=1$ 时给出中心形式在全部 Hilbert 向量上的收缩 $T$。对紧带 $y$，此式正是 $\Delta_L^{1/4}\Delta_M^{-1/4}y$，因为由 (5) 后者已在模算子的半次幂域。在 $\log\Delta_M$ 上截带逼近及 $\Delta_L^{1/4}$ 的闭性，得到结论处的定义式。稠密性给唯一性。所有有限正交表都可用截带后正交化逼近，故行列式界在全部向量上成立。
若有 $\delta>0$ 使 $\mathbf1_{|T|\ge\delta}$ 为无限秩，在其中任选 $k$ 个输入，再取其像的正交基为输出表。体积至少 $\delta^k$，而 $E^{[k]}/k\to\infty$，矛盾。故 $T$ 紧，取实际奇异向量即证 (2)。令 $b_j=\log s_j(T)$，零奇异值取负无穷。对任意实数 $a$，
$$
           \sum_j(b_j-a)_+
              =\max_{k\ge0}\left(\sum_{j\le k}b_j-ka\right)
              \le\sum_j(-r E_j/2-a)_+ .
$$
对 $p^2 e^{pa}\,da$ 积分得 (3)。最后在 $L=N'$ 用 $\Delta_L=\Delta_N^{-1}$ 即得 (4)。

## 对偶范数中的作用

若零层只有真空，则 $T\Omega=T^*\Omega=\Omega$。(4) 表示 $\omega_{MN}-\omega_M\otimes\omega_N$ 在[四分之一次幂对偶范数 (3)](channel.md#用一份通道只控一个方向)中的范数等于
$$
       \|T-|\Omega\rangle\langle\Omega|\|_2
                  \le\big(\operatorname{Tr}e^{-rD}-1\big)^{1/2}.
$$
确实对每个代数的 $\Delta^{1/4}X\Omega$ 之像稠密，取伴随在该像上是模共轭。两张 Hilbert 正交表的计算就是去掉真空分量的 Hilbert–Schmidt 范数。若在原代数内另取两张私有检测，这个范数只减，由[四分之一幂的 Schwarz 比较](filter.md#补片相对熵的对称估计)可知。
