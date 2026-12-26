# 单点转动的交换子与逐环预测

**研究推导，待复核。** 在[小旋度判据](curl.md)所用的局部方形 $D$ 上，取整色报告或双报告，$L$ 为边长，$A=L^2$，$-1\le t\le0$。固定任意有界的报告系数，$\sigma$ 为该盒的一步真外界，$p$ 是给定 $\sigma$ 后的实际报告律。这里用 $N\ge3$，取两个基本转动 $K,H$ 使 $J=KH-HK$。以下 $\mathbb E$ 包括真实外界。

## 结论

在每份外界下取可测选择的光滑紧支向量场 $G=G(Y,\sigma)$，满足
$$
       \mathbb E_p |G|^2\le1,\qquad
       \mathbb E_p\|\nabla G-(\nabla G)^{\mathsf T}\|_{\rm HS}
                                               \le L^{-b},
           \qquad b>1.
$$
对横点 $i$，以 $Q_r^i$ 表水平最大距离至多 $r$、时间到层 $\{0,1\}$ 最小距离至多 $r$ 的小盒。记 $\mathcal F_r^i$ 为外界 $\sigma$、该小盒内的自旋和该小方内的报告。取 $h=\lfloor L^{1/2}\rfloor$，定义
$$
   d_r(G)=\sum_{i:\,\operatorname{dist}(i,D^c)>h}
       \mathbb E\Big|
          \mathbb E[G_i\mid\mathcal F_{2r}^i]-
          \mathbb E[G_i\mid\mathcal F_r^i]\Big|^2 .
$$
可选固定 $a,\epsilon>0$，使任意 $2\le r\le L^a$ 有
$$
  \boxed{\quad
     A^{-1}\mathbb E_\sigma
          |\mathbb E_p[JY\cdot G]|^2
                  \lesssim L^{-\epsilon}+r\, d_r(G).
     \quad}                                                         \tag{1}
$$

若报告系数还取随机数，每份都用同一参数，不改变 (1)。在二进半径上有 $\sum_r d_r(G)\le1$，由各个条件期望的正交增量。因 $\sum_{\rm 二进}1/r$ 有限，这一条本身没有推出幂下降。由[分组及增压](curl.md#两次替换)，若对所用测试在上述半径内总能找到某个 $r$ 使 $r d_r(G)$ 有统一幂下降，就得到体化学势增压的严格幂改进。反之，若左端不小，则**每一环**都须有相应的增量。增量只读真实自旋与报告，不涉及荷态的额外取样。

## 单点与一张平滑表

令 $\chi_i=\min(1,\operatorname{dist}(i,D^c)/r)$，外面取零。取 $\zeta:[0,\infty)\to[0,1]$，在 $[0,1]$ 为一，在 $[3/2,\infty)$ 为零，中间线性。记
$$
        c_{ij}=\chi_i\chi_j\zeta(|i-j|_\infty/r),
                     \qquad c_{ij}=c_{ji}.
$$
令 $D_{H,j}$ 为仅在 $Y_j$ 各份报告上转 $H$ 的导数，$D_{H,c_i}=\sum_j c_{ij}D_{H,j}$。相应负对数导数为 $s_{H,c_i}(Y)=-D_{H,c_i}\log p$。同理定义 $K$ 的读数。用
$$
     D_{H,c_i}[(KY_i)\cdot G_i]-
          D_{K,i}\left[\sum_j c_{ij}(HY_j)\cdot G_j\right]
$$
对 $i$ 求和。导数打在显式报告上给 $\sum_i\chi_i^2(JY_i)\cdot G_i$，打在 $G$ 上只给旋度。

先乘径向截断，它在 $|Y|\le C_0L$ 为一，$|Y|\ge 2C_0L$ 为零，$C_0$ 足够大。所有转动都不微分它。分部后在第二项交换 $i,j$，有
$$
 \begin{aligned}
    \mathbb E_p[JY\cdot G]
       &=\sum_i \mathbb E_p\big[
        ((K Y_i)s_{H,c_i}-(H Y_i)s_{K,c_i})\cdot G_i\big]
              +O\big(\sqrt{L r}+A L^{-b}+e^{-c A}\big).
 \end{aligned}                                                      \tag{2}
$$
确实旋度在截断内只乘至多 $C |Y|^2$，去掉 $1-\chi_i^2$ 只付 $O(Lr)$ 个点的平方根。余部由高斯尾和 $\mathbb E_p|G|^2\le1$ 控制，两个得分有下节的一致矩估计。这里必须使 $c$ 对称，否则第二个得分未必也是平滑表的得分。

## 真实盒上的读数

把 $c_{ij}$ 从报告层向上下继续，在横点 $j$、时间 $k$ 取
$$
    \phi_i(j,k)=\chi_i\chi_j
        \zeta\!\left(
         \max\big\{|i-j|_\infty,\operatorname{dist}(k,\{0,1\})\big\}/r
             \right).
$$
它在给定外界上为零，非零梯度的边端都在 $Q_{2r}^i$，梯度平方和至多 $C r$。在真自旋上按这张表转动 $H$，记负对数导数为 $T_{H,i}$，它仅由相关边的真流给出。两层的转动与报告同时进行时条件噪声核不变，于是
$$
     s_{H,c_i}=\mathbb E[T_{H,i}\mid Y,\sigma],\qquad
          \mathbb E[e^{vT_{H,i}}\mid\sigma]\le e^{C v^2 r}
               \quad(v\in\mathbb R).
$$

第二步用改变变量不改总质量，并将对数密度的二阶余项按边能量控制即可。所以上式得分的四阶范数至多 $C\sqrt r$，支持 (2) 的去截断。在 (2) 内把得分换成 $T_{H,i},T_{K,i}$ 后，先对所有距侧面不超过 $h$ 的横点直接用 Cauchy，两项绝对值之和至多 $C\sqrt{L h r}$。

## 给定内区后的小量

对剩余各点，$Q_r^i$ 上 $\phi_i$ 恒为一。因此
$$
        T^{\rm in}_{H,i}=\mathbb E[T_{H,i}\mid\mathcal F_r^i]
$$
正是给定外界后 $Q_r^i$ 自旋边缘关于共同转动的负对数导数。给定小盒自旋后，它内部的报告只加独立噪声。置 $d_i(\sigma)$ 为此自旋边缘距原无条件自旋边缘的总变差。则
$$
          \mathbb E_\sigma d_i(\sigma)
                              \le C r^3 h^{-\kappa},                 \tag{3}
$$
$\kappa$ 取自[整根耦合](../../uniform-phase-diagram/center/hamming.md#结论)。具体地，在任一半边长 $\lfloor h/8\rfloor$ 的立方体中同时比较给定其外界和未给外界的两份律，经相同周期参考可使平均不等点比例至多 $C h^{-\kappa}$。对立方体中央半区所有小盒位置平均，耦合中小盒有任何一点不同的概率至多 $C r^3 h^{-\kappa}$。在每个小盒中心，只给以该点为中心、半边长 $\lfloor h/2\rfloor$ 的立方体以外的真自旋时，已知信息更少，总变差的平均不增。后一种平均由平移不变性不依赖中心。最后减至只给 $\sigma$ 得 (3)。

记 $\rho_\theta$ 为条件小盒边缘的旋转密度。$L^1$ 中 $\|\rho_\theta-\rho_0\|_1\le4d_i(\sigma)$，因为无条件边缘旋转不变。另有 $\|\rho_\theta''\|_1\le C r$，只需在 $\theta=0$ 验证。用上述 $\phi_i$ 在真盒转动后投到小盒，密度二阶导数的绝对积分至多为 $T_{H,i}$ 的条件二次矩加对数密度二阶导数的绝对上界，两者均至多 $C r$。因此
$$
     \mathbb E[|T^{\rm in}_{H,i}|\mid\sigma]
            =\|\rho'_0\|_1\lesssim\sqrt{r\, d_i(\sigma)}.
$$
这是取任意步长 $v>0$ 时 $4d_i(\sigma)/v+C r v$ 的上界。再与四阶矩插值，得
$$
      \mathbb E[(T^{\rm in}_{H,i})^2\mid\sigma]
                    \lesssim r\, d_i(\sigma)^{1/3} .
$$
乘 $|Y_i|^2$ 后同阶，因为所有真自旋给定后，报告的条件二次矩有界。另一轴同理。

回到 (2)，在给定外界下把 $G_i$ 换成其在 $\mathcal F_{2r}^i$ 上的条件均值。减去 $\mathcal F_r^i$ 上的分量所得之差用 Cauchy，保留项则把真得分投影成 $T^{\rm in}$。再对外界取平方平均并除以 $A$，由 (3) 得
$$
       A^{-1}\mathbb E_\sigma|\mathbb E_p[JY\cdot G]|^2
           \lesssim
             L^{2-2b}+\frac{h r}L+
                   r^2 h^{-\kappa/3}+r\,d_r(G).
$$
例如取 $0<a<\kappa/16$ 即得 (1)。
