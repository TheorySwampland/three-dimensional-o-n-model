# 用局部测到的单带差取代真空态通道支配

**研究推导，待复核。** 加强[两侧传播差 (4)](transport.md#一个单带条件)。允许两侧各作私有量子读数，不再假设读数在两个真空 GNS 空间间有有界实现。所需误差随能量也可比固定的次幂指数更快。

## 结论

采用两份场 $a=0,1$，各有完整物理真空 $\Omega_a$、径向能量 $D_a$、实际补片 $B_a$ 与[真实时间空档](transport.md) $r$。同一对抽象代数 $M,N$ 上分别给两场的正规保幺完全正读数
$$
      \Phi_a:M\to M_a,\qquad\Psi_a:N\to N_a.
$$
记 $p,q$ 为目标 $a=0$ 在**真空**上的单侧读数态，假定忠实。取 $g_0$ 为目标**实际**两边缘之积，$B_0\ge c_0>0$。对联合差
$$
   \ell(X\otimes Y)=
         \sum_{a=0,1}(-1)^a
              \langle\Omega_a,B_a\Phi_a(X)\Psi_a(Y)\Omega_a\rangle ,
$$
要求下列一份单带检验，对 $n\ge0$、支在 $[n-1,n+2]$ 的任一光滑标量窗 $h$，
$$
 \boxed{\begin{aligned}
  &\left|\sum_a(-1)^a\langle\Phi_a(X)\Omega_a,\
                        B_a h(D_a)\Psi_a(Y)\Omega_a\rangle\right|\\
  &\hspace{35mm}\le d\,e^{\theta(n+2)}
                   \|h\|_{C^k}\sqrt{p(X^*X) q(Y^*Y)} .
 \end{aligned}}                                                     \tag{1}
$$
这里 $k$ 固定，$\theta(u)\ge0$ 非减，$\theta(u)/u$ 非增，且
$$
                     \int_1^\infty\frac{\theta(u)}{u^2}\,du<\infty .
                                                                    \tag{2}
$$
也可只要求从某个固定下限起成立。允许例如
$\theta(u)=C u/\log^{1+\epsilon}(e+u)$。则
$$
             \sup_{Z\ne0}|\ell(Z)|/j_{g_0}(Z)
                                 \le C_{\theta,k,r,c_0}\, d .        \tag{3}
$$
左边取任意有限张量和，故 (1) 的单词上界已能控制任意联合系数矩阵的二范数对偶。不要求 $\Phi_1,\Psi_1$ 分别逼近 $\Phi_0,\Psi_0$。

## 一条适应 $\theta$ 的曲线

将 $\theta$ 增大到也包含 $C(1+u^{2/3})$ 的热迹费用。在 $0\le\Re z\le1/2$ 上写 $s=-i(z-1/4)$。取正数 $a_j$，$j$ 遍历整数，$\sum_j a_j<r/4$，令
$$
                      t(z)=\sum_{j\in\mathbb Z}a_j\tanh(s-j).
$$
中央线的 $t$ 为绝对值小于 $r$ 的实数。左半条带内 $\Im t>0$，右半内 $\Im t<0$。两条外边均有 $|t|<r$，且当 $|\Im z-j|\le1$ 时，
$|\Im t|\ge c\,a_j$，其中 $c>0$ 是数值常数。这从
$\Im\tanh(x+iy)=\sin(2y)/(\cosh(2x)+\cos(2y))$ 即得。

具体取 $a_j=a_{-j}$，故 $t(1/4)=0$。对充分大 $|j|$ 令
$a_j=C_1\theta(e^{|j|})e^{-|j|}$，由 (2) 可先取 $C_1$ 充分大，再将这段尾的和取得任意小。余下的有限个系数同样取对称且严格正。

在第一份时间位于上半平面、虚部为 $y>0$ 时，将 (1) 的 $h(D_a)$ 换成 $e^{itD_a}$。在 $p,q$ 的两份 GNS 空间之间，所得配对给出一个 Hilbert–Schmidt 算子。确实按共同单位带光滑分割，单带秩至多为两个实际能带的总秩。此处先在 $X\Omega_p,Y\Omega_q$ 的稠密测试上看所有有限矩阵的秩上限，(1) 延至有界双线性配对后仍有同样的秩界。因此按[热迹计数](../copy/purity.md#结论)及 (1) 二范数至多为
$$
           C_r d\sum_{n\ge0} \exp(\theta(n+2)-ny)
                    \le C' d\,\exp(C' e^{|\Im z|})                  \tag{4}
$$
末式在外边取 $t=t(z)$ 或 $t=\overline{t(z)}$ 的上半平面值。事实上 $|\Im z-j|\le1$ 且 $|j|$ 足够大时，在 $n\ge e^{|j|}$ 有 $\theta(n+2)\le n y/2$。其余至多 $O(e^{|j|})$ 项各付 $e^{C'e^{|j|}}$，有限段的 $y$ 有共同正下界。

## 只把输入代数作模平均

记 $\sigma^p,\sigma^q$ 为相应的实模群，取其整解析元 $X,Y$，并写
$$
                X_z=\sigma^p_{i\bar z}(X),\qquad
                Y_z=\sigma^q_{iz}(Y).
$$
只须取实模参数的高斯卷积有限和，其全纯延拓由平移核取得，在任一水平带上算子范数有界。高斯核宽度趋零给有界的强星逼近，因实模群强星连续。设 $\mathcal L_t(X,Y)$ 表 (1) 左侧去绝对值并将 $h(D_a)$ 换为 $e^{itD_a}$ 的和。作函数
$$
         F(z)=
         \begin{cases}
              \mathcal L_{t(z)}(X_z,Y_z),&\Re z\le1/4,\\
              \overline{\mathcal L_{\overline{t(z)}}(X_z^*,Y_z^*)},
                                              &\Re z\ge1/4 .
         \end{cases}
$$
两侧分别全纯有界，因只在范数有界的实际算子上使用正规映射，不要求其在两份真空图范数间有界。中央线时间为实，$B_a\Phi_a(X_z^*)$ 与 $\alpha_{a,t(z)}(\Psi_a(Y_z))$ 对易，故两份表达相等。因而得全条带上的全纯函数。

将 $X\Omega_p$ 和 $Y\Omega_q$ 各自取有限正交归一表，作系数平方和为一的任意线性组合的 $F$。左外边仍是正交归一表。右外边取伴随后也一样，因为当 $\Re z=1/2$ 时
$$
      X_z^*\Omega_p=\Delta_p^z X^*\Omega_p,\qquad
      Y_z^*\Omega_q=\Delta_q^{\bar z}Y^*\Omega_q
$$
分别是模共轭再乘实模酉的像。因此两外边均有 (4) 的上盖。乘 $\exp[-C''\cos(2(z-1/4))]$，取 $C''$ 充分大，在外边模至多 $C'd$，整个条带有界。最大模原理给中心上界 $C'''d$。在中央点
$$
       F(1/4)=\ell\big(\sigma^p_{-i/4}(X^*)\otimes
                                \sigma^q_{i/4}(Y)\big).
$$
第一槽相应的四分之一次幂向量为 $\Delta_p^{1/2}X^*\Omega_p$，即 $J_p X\Omega_p$，第二槽即 $Y\Omega_q$。故按[有限正交表 (3)](channel.md#用一份通道只控一个方向)得到 (3) 在 $p\otimes q$ 上的版本。先读整解析元，因实模虚参数固定的平移在这些元上可逆，再由有界强星逼近放开。最后 $g_0\ge c_0^2 p\otimes q$，按[两端夹权](transport.md#中央的实时间相合)即得 (3)。
