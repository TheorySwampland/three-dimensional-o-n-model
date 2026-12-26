# 两个正交重叠的乘积只容许一个跨组系数

**研究推导，待复核。** 取[普通增长纪录](../virial/critical.md)的三维临界自由 XY，假设在这样的纪录上同窗相对亏损趋零。下文使用[一阶重叠式 (3)](../virial/overlap.md)的[两个分量分开版本](../virial/thin.md)。先将所需前提完整列出。证明的目的是在不另假设亏损有过去界时，处理[共同加质量](../virial/mass.md)中固定了两枚外位置的小胞项。尚未排除下述系数严格正。

## 两个重叠可单独读取

取独立物理副本 $(X,Y),(X',Y')$。定义
$$
    (\psi_1,\psi_2,\psi_3,\psi_4)
          =\frac1{\sqrt2}(X+X',X-X',Y+Y',Y'-Y),\qquad
     Q_X=XX',\quad Q_Y=YY'.
$$
这里 $Q_X=(\psi_1^2-\psi_2^2)/2$，$Q_Y=(\psi_3^2-\psi_4^2)/2$。在原格可在四个非负窗的乘积 $O=\prod_a\psi_a(f_a)$ 后乘**任意非负的两张重叠表的函数**，期望仍非负。事实上按[一次折叠](../../ising-iii/vector.md#一次折叠的正性)写
$$
   U=(\psi_1,\psi_3)=c\,t n,\qquad V=(\psi_4,\psi_2)
                                  =c\,\epsilon\sqrt{1-t^2}\,n .
$$
$c$ 只与自旋单位有关。给定 $t,|n_1|,|n_2|$ 后，先验的两枚坐标符号及 $\epsilon$ 仍独立公平。任何局部单项式的条件积分不是零就是绝对值。两张重叠表均已给定。边作用在 $U,V$ 中同色配对且系数非负，展开后逐点积分即得。

在极限中四个 $\psi_a$ 为独立同律的实高斯广义场，协方差 $G$。$Q_X,Q_Y$ 换成相应 Wick 平方之差。设 $\mathcal A(x,u;y,v)$ 为按同窗亏损除的正交四阶亏损极限，前两枚位置一组，后两枚一组。用[四窗记号](../virial/four.md)写
$$
 S(f,g;h,k)=\tfrac12[\mathcal A(f,h;g,k)+\mathcal A(f,k;g,h)],
                  \qquad d(f)=S(f,f;f,f).
$$
$\mathcal A$ 是平移不变局部有限正测度，组内对称且可交换两组。$S(F,F;h,k)\ge0$ 对任意实 $F$ 及非负 $h,k$ 成立。采用以下前件。

* $G$ 在紧区可由 $C |x|^{-\rho}$ 控制，$1<\rho<3/2$，具有[共同加质量](../virial/mass.md#小胞及两个-wick-次数)中的位置及滑动比较。取趋于零的小胞边长 $h$，令 $D_z=z+[0,h)^3$、$p_z=h^{-3}\mathbf1_{D_z}$，$A_h=G(p_z,p_z)$、$m_h=h^3 A_h$。要求
$$
      A_h\gtrsim h^{-1},\qquad
   \int_{Q_{4h}}G^2\lesssim h^3 A_h^2,\qquad
   G(x)\lesssim (h/|x|) A_h \quad(|x|\ge h)
$$
  于固定紧区。可取所引页面的二进 $h$，或直接在 $G$ 有相同向内幂界的 $h$ 上工作。
* 有 $d(p_z)\lesssim A_h^3$，来自[普通历史的三次幂比较 (2)](../virial/critical.md)及上述局部平方界。因平移不变，在各紧区 $S(F,F;F,p_z)\lesssim_F1$ 对固定非负光滑紧支 $F$ 成立。
* 对任意光滑紧支非负 $f_a$，$O=\prod_a\psi_a(f_a)$，在有限个有界紧支窗的 $Q_X,Q_Y$ 组成的实多项式上，泛函
$$
 \mathcal L(P)=\int\mathcal A(d\mathbf x)\,
       \mathbb E_G[\partial_{1,x_1}\cdots\partial_{4,x_4}(O P)]
$$
  满足 $\mathcal L(P^2)\ge0$。这是所需的一阶式版本。$\partial_{a,x}$ 为对 $\psi_a$ 作确定函数平移的变分密度。不需对非正多项式的值作符号假设。

## 结论

任意上述 $h$ 列可再选子列，使某个有限 $\lambda\ge0$ 满足，对固定实光滑紧支 $F,H$，以 $z$ 为变量局部弱收敛
$$
 \boxed{\qquad
   A_h^{-1}\mathcal A(p_z,F;p_z,H)\,dz
              \ \longrightarrow\
              \lambda\,(G F)(z)(G H)(z)\,dz .
       \qquad}                                                       \tag{1}
$$
系数与窗、位置无关。还存在 $c,t\ge0$，同一子列上
$$
 \frac{d(p_z)}{A_h^3}\to c,\qquad
     A_h^{-2} S(p_z,p_z;p_z,F)\,dz
                \ \longrightarrow\ t (G F)(z)\,dz,\qquad
                         t^2\le c\lambda.                           \tag{2}
$$
当 $\lambda=0$ 时，同组两枚位置合在同一小胞的读数也有
$$
           A_h^{-1}\mathcal A(p_z,p_z;F,H)\,dz
                                    \longrightarrow0 .              \tag{3}
$$
(1) 的左边是两组中**各取一枚**位置放进小胞，故在 $F=H$ 时由 $S(F,F;p_z,p_z)$ 给出。

## 在高次数中留下未被微分的小胞

取实光滑紧支 $v$，每个 $h$ 用
$$
       T_h=\frac1{h^3 m_h}
                 \int v(z) Q_X(\mathbf1_{D_z})
                              Q_Y(\mathbf1_{D_z})\,dz .
$$
可先在固定 $h$ 对平移取有限平均，极限由下文的高斯链积分及有界收敛得到。具体地，核
$$
      k_h(x,y)=(h^3 m_h)^{-1}
                  \int v(z)\mathbf1_{D_z}(x)\mathbf1_{D_z}(y)\,dz
$$
有 $\|k_h\|_\infty\lesssim h^{-2}$，可用网格平均在固定 $h$ 下一致逼近，因两个格胞的交为长方体，边界层体积一致趋零。$T_h$ 仅含四阶 Wick 项，因两张色表独立。直接平方有
$$
  \mathbb E_G T_h^2
      \lesssim \frac1{h^6 m_h^2}
            \iint |v(z)v(z')|
             \left(\int_{D_z\times D_{z'}} G(x-y)^2\,dx\,dy\right)^2 dz\,dz'
      \lesssim h^3 A_h^2 .
$$
最后一步，内积至多为 $C h^6 A_h^2\min(1,h^2/|z-z'|^2)$。于是每个固定 $q<\infty$ 都有
$\|T_h\|_q\lesssim_q h^{3/2-\rho}$，用有限高斯混沌的矩比较即可。

尽管 $\mathcal L$ 含四枚点微分，仍有
$$
                           \mathcal L(T_h)\to0.                       \tag{4}
$$
对充分大的偶数 $n$ 展开 $\mathcal L(T_h^n)$。微分至多落在四个 $T_h$ 上。落在 $O$ 的微分给光滑因子。落在 $T_h$ 的一枚点微分给该色的一枚固定点场乘另一色组的积分二阶项；若两枚同时落下，须属不同组，给两枚固定点场和 $k_h$。每种颜色至多一枚固定点场，故这些场之间没有 Wick 边。用高斯分部积分逐一消去它们，每次在同一颜色剩余变量上沿 $G(x-\cdot)$ 微分一次，至多另影响四个 $T_h$。

此后每个受影响的 $T_h$ 费用至多 $C_n h^{-2}$，连同任一指定的有限次高斯矩。说明固定位置的一致性。原先固定的场已经去掉；剩余的二阶位置若未再微分就是 Wick 平方，若受方向微分是乘 $G(x-\cdot)$ 的单个场。每个位置只属一个色组。在同一个受影响的 $T_h$ 的同一位置至多有一条这样的方向因子，因为另一个方向必须来自不同颜色。对有界核的平方范数展开，Wick 平方给 $G^2$，单场给 $G$；每个位置至多两条边，方向因子也按边计。朝固定点的两条边不会在同一位置相乘超过二次。沿链先用局部 $L^2$ 和 Cauchy 积分，或度数二时直接对该点的两条边用 Cauchy，得到统一常数，再用高斯矩比较。这些估计也允许先平滑所有点场，分部后按链积分撤去平滑。

故由 Hölder，
$$
         0\le \mathcal L(T_h^n)
                  \lesssim_n h^{-16}h^{(3/2-\rho)(n-8)} .
$$
只用 $\mathcal A$ 在固定紧集的总质量，不用带负幂的近对角界。取 $n$ 为足够大的二次幂，反复用正泛函的 Cauchy 得 (4)。高阶论证也给 $\mathcal L(T_h^2)\to0$。

## 跨组接触必须为秩一

在 $\mathcal L(T_h)$ 中，$Q_X$ 至少需一枚微分，否则只有两个第一色组的外场，分属不同坐标，其高斯配对为零。也不能有两枚，因为 $Q_X$ 只含同色平方。$Q_Y$ 同理。各取一枚，得到
$$
 \begin{aligned}
  \mathcal L(T_h)
    =\frac1{h^3m_h}\int v(z)\int\mathbf1_{D_z}(x)\mathbf1_{D_z}(y)
       &[G f_1(x) f_2(u)-G f_2(x) f_1(u)]\\
       {}\cdot &[G f_3(y) f_4(w)-G f_4(y) f_3(w)]\,
                 \mathcal A(dx,du;dy,dw)\,dz .
 \end{aligned}                                                       \tag{5}
$$
此处 $G f_i(x)$ 表 $(G f_i)(x)$。令
$$
         C_{h,z}(F,H)= A_h^{-1}\mathcal A(p_z,F;p_z,H).
$$
这是实窗上的半正定型。其在非负测试上的系数也非负。对一个固定紧支大窗 $F_0$，由[一枚小窗的三分之一次界](../virial/near.md#有一对测试窗相同)，
$$
      0\le C_{h,z}(F_0,F_0)\lesssim1 .
$$
故本地各固定测试均一致有界，(5) 中 $x,y$ 处的光滑因子均可换为 $z$ 处的值，误差趋零。按可数稠密族及上界，可取子列使各型以 $z$ 为变量弱星收敛至几乎处处的半正定型 $C_z$。对非负 $f,g$ 在 (5) 中取 $f_1=f_3=f,f_2=f_4=g$。由 (4)，任意 $v$ 下
$$
              C_z\big((G f)(z)g-(G g)(z)f,\,
                        (G f)(z)g-(G g)(z)f\big)=0
$$
几乎处处。由半正定性及 $G$ 严格正，$C_z(F,H)=\lambda(z)(G F)(z)(G H)(z)$。以稠密的非负窗先取可数交即可。共同平移并用弱星收敛，得 $\lambda(z)$ 在每一有理平移下不变，故几乎处处为同一常数。这就证明 (1)。

再取子列使 $d(p_z)/A_h^3\to c$，$S(p_z,p_z;p_z,F)/A_h^2$ 对 $z$ 弱星收敛。由
$$
    S(p_z,p_z;p_z,F)^2\le d(p_z) S(F,F;p_z,p_z)
$$
极限只可能是 $t(z)(G F)(z)$，因为可将左边看成半正定型中 $p_z$ 与 $F$ 的配对，取极限仍半正定。平移及正性给 $t(z)=t\ge0$，同时得到 (2)。最后对 $F\ge0$ 有
$$
   \mathcal A(p_z,p_z;F,F)
     \le 2 S(p_z,F;p_z,F)
     \le 2\sqrt{S(p_z,p_z;p_z,F) S(F,F;F,p_z)} .
$$
若 $\lambda=0$，由 (2) 及固定大窗的上界得 (3)，有号情形用非负包络。此证明也说明 $t=0$ 会迫使 $\lambda=0$，因为 $2S(p_z,F;p_z,F)$ 还包含非负的 $A_h C_{h,z}(F,F)$。
