# 三荷比的分端和两荷背景里的局部读数

**研究推导，待复核。** 零场铁磁 XY，自旋 $z_x$，用 $C(P)=\langle z^P\rangle$ 记整数荷矩。两个位置 $x,y$ 记
$$
          k_p=C(p x-p y),\qquad
          \gamma_p=\frac{\sqrt{k_{p-1}k_{p+1}}}{k_p}
                        \quad(p\ge1),\qquad k_0=1 .
$$
$\gamma_p\le1$ 由[背景开迹](../../switch/background.md)。在三维 $\beta_\chi$ 自由态上，[相对二荷估计](../drift/cone.md)给 $\gamma_1$ 有负幂上界。若能对 $\gamma_2$ 也证明这一点，则[三荷边界](../../embedding/association/third-boundary.md#结论)排除 $Y_R=R^{o(1)}$，由[普通与二荷纪录](record.md#同一列的两个性质)可选取原格二点局部强 $L^2$ 收敛的非高斯列。这里给出一个有限图的归约，未完成三荷幂降。

## 两侧各挪一枚标签

取关于空间镜面 $\vartheta$ 反射正的图，$y=\vartheta x,v=\vartheta u$，$x,u$ 在同侧。记 $P=x-y$，对整数 $p\ge1$ 置
$$
 T_p=C((p-1)P+u-v),\qquad
 L_p=C((p-1)x+u-py).
$$
允许 $x=u$。则
$$
 \boxed{\qquad
        k_{p-1}T_{p+1}\le k_p T_p+L_p^2\le 2 k_p T_p,
        \qquad L_p^2\le k_p T_p .
 \qquad}                                                          \tag{1}
$$
最后一式直接是 $z_x^p$ 和 $z_x^{p-1}z_u$ 的反射 Cauchy。对第一式在 $T_{p+1}k_{p-1}$ 的[双定向式 (1)–(2)](../../switch/identity.md#四个外腿)中，差向为 $x+u-y-v$。反转从 $x$ 出发的差向开迹，若落在 $y$，两图给 $T_p k_p$，若落在 $v$，两图分别给 $L_p$ 和其镜像。舍掉反转后的连接要求即得。第一处不等式也适用于非对称图，只要把 $L_p^2$ 改为两个不同的混合项之积。

沿相同两端再置
$$
   J_p(u)=\frac{C((p+1)x-u-py)}{k_p},\qquad
   I_p(u)=\frac{L_p}{k_p}.
$$
对任意连通正边图，
$$
     I_p(u)J_p(u)\ge G(x-u)^2,\qquad
     J_p(u)\le J_{p-1}(u),\qquad I_p(u)\ge I_{p-1}(u).               \tag{2}
$$
第一式是[两份图的 Ginibre 乘积界](../../infrared/charged.md#证明)，另两式由[背景核的一访](../../switch/background.md#定理)，$I$ 的比较取 $p\ge2$。例如在 $pP$ 背景下，把从 $y$ 到 $u$ 的核经 $x$ 分成两段，得到 $(k_{p-1}/k_p)J_p\le (k_{p-1}/k_p)J_{p-1}$。对另一方向，在 $(p-1)P$ 背景下，把 $u$ 到 $y$ 经 $x$ 分开，直接给 $I_{p-1}k_p/k_{p-1}\le L_p/k_{p-1}$。

## 只有一枚反号标签留在内端

取 $x=0,\ y=4Re_1$，$u=r e_2,\ v=\vartheta u$，$\vartheta$ 关于 $x_1=2R$ 反射。将 $\gamma_p$ 和 $k_p$ 加入距离下标。沿用[二荷融合](../pole/exponent.md)的记号和假设，二进 $r\le R/4$，两端有
$\mathcal B_\rho(j)\le C_* b_j$，$j=r,R$，$3/2<\rho<3$，写 $a_j=X_j/j^3,\ b_j=\sqrt{k_{2,j}},\ d_j=b_j/a_j$。则
$$
 \boxed{\qquad
     J_3(u)\ \gtrsim\ \gamma_{2,4R}\,a_r b_r,\qquad
     J_3(u)\le J_2(u)\le J_1(u)\lesssim b_r .
 \qquad}                                                          \tag{3}
$$
事实上[裂腿估计两端的逐点上界](../pole/exponent.md#两端的逐点上界)给
$$
         T_2\lesssim k_{2,4R}/d_r^2 .
$$
把 (1) 用在 $p=2,3$ 的相应两式上，得到
$$
 I_3(u)^2\le \frac{T_3}{k_{3,4R}}
      \le \frac{2 k_{2,4R} T_2}{k_{1,4R} k_{3,4R}}
      \lesssim\frac{1}{d_r^2\gamma_{2,4R}^2}.
$$
由 (2) 及 $G(x-u)\asymp a_r$ 得下界，实际代入是 $G(x-u)^2 d_r\gamma_{2,4R}\asymp a_r b_r\gamma_{2,4R}$。$J_1$ 的上界用[近腿估计 (1)](../../embedding/association/residence-power.md)，两端固定倍可比。$u$ 可换到任一固定比例的 $r$ 壳内，只需保持几何分离。两端若都有超一次的普通纪录，可由[双向传递 (1)](record.md#两方向的纪录传递)选共同 $\rho$。

因此若能在这些两端上把 $J_2(u)$ 或 $J_3(u)$ 的上界压到 $C b_r\gamma_{2,r}$，仍只得到 $a_r\gamma_{2,4R}\lesssim\gamma_{2,r}$。只在 $R/r$ 有界时，第一项可直接从分离反射得到。具体地在 $x$ 与 $\{u,y\}$ 之间取镜，以 $r$ 的小固定倍 $r_0$ 作 $x$ 与镜像的距离，取整至正整数。按[反射后再加一枚标签](../../embedding/association/harmonic-chart.md)或[分离多荷上界](../../embedding/association/harmonic-array.md)得
$$
           J_2(u)\lesssim
          \frac{\sqrt{k_{3,r_0}\,G(r e_1)\,k_{2,r}}}{k_{2,4R}}
                \lesssim b_r\,\gamma_{2,r_0}.
$$
这里常数依赖 $R/r$ 的上界。对相隔任意长的两端尚缺同样的比较。

要去掉 (3) 下界的 $a_r$ 损失，一个充分条件是在 $2P$ 背景中从 $x$ 到 $y$ 的[差向开迹](../../switch/background.md#定理)访问 $u$ 的概率有 $c a_r$ 下界。该概率为
$$
      \frac{C(3x-u-2y)C(2x+u-3y)}{k_2 k_3}
                        = J_2(u) I_3(u).
$$
这会给出 $J_2(u)\gtrsim b_r\gamma_{2,4R}$。目前只从普通乘积下界得到 $c a_r^2$ 的访问概率。另见[含一枚反号腿的有限远端比较](../virial/third.md#只剩一条有背景的开迹)。
