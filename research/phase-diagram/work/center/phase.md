# 任意外角的四副本中，荷相位的加权导数只读全正图

研究推导，待复核。沿用[四副本分解](../erosion/hadamard.md)的正交变换，在四列中保留一列的任意外角。不同外角和不同荷可以使用同一个系数表。按模长平方和按复数平方所得的两条单位向量曲线，有一项完全相同的速度。两速度的平方差不依赖当前外角。

## 系数和两条曲线

固定任意有限铁磁 XY 图，$J_e\ge0$。把需要给出的角都接到同一个固定外点，角表 $t=(t_e)$ 加在指定的边相位上。更一般地全部边都可以有相位。沿指定方向写
$$
     Z(t)=\int\prod_e e^{J_e\cos(\nabla_e\theta+t_e)}\,d\theta,
    \qquad
     \Psi_t(q)=\langle e^{\mathrm i q\cdot\theta}\rangle_t,\qquad
     \Phi(q)=\Psi_0(q).
$$
$x$ 处的积分是均匀角概率，$q$ 是内点整数荷。允许无外点。记
$$
   D_t(q)=\Phi(q)-\Re\Psi_t(q).
$$
以下固定 $q$ 使 $\Phi(q)>0$，$t$ 取实数代表，不按模 $2\pi$ 约化。

记录 $m=(m_e)$，给第 $e$ 条边 $m_e$ 个副本，每个副本各标记为 $\cos$ 或 $\sin$，全部标记合记为 $\rho$。对这些记录求和，计权
$$
     w(m)=\prod_e(4J_e)^{m_e}/m_e!,
$$
标记只作计数。用 $[\ ]$ 表示未归一的和。写
$$
 F_t(q)=\int e^{\mathrm i q\cdot a}
      \prod_{e}\prod_{r=1}^{m_e}\rho_{e,r}(\nabla_e a+t_e/4)\,da .
$$
每个 $F_t(q)$ 仍是标量。定义两列记录空间中的向量
$$
       u_t=\frac{|F_t(q)|^2}{\sqrt{Z(t)Z(0)^3\Phi(q)}},
       \qquad
       v_t=\frac{ F_t(q)^2}{\sqrt{Z(t)Z(0)^3\Phi(q)}} .
$$
内积使用 $[\ ]$，第一项线性。两者范数均为一。记 $a=(t+s)/2,\ b=(t-s)/2$，则有
$$
 \boxed{\quad
     \langle u_t,u_s\rangle=A(t,s)
                :=\frac{Z(a)Z(b)}{Z(0)\sqrt{Z(t)Z(s)}},\qquad
     \langle v_t,v_s\rangle=A(t,s)\frac{\Psi_b(q)}{\Phi(q)},\qquad
     [v_t v_s]=A(t,s)\frac{\Psi_a(q)}{\Phi(q)} .
      \quad}                                                        \tag{1}
$$
特别 $u_t$ 的内积完全不读 $q$，$v_t$ 的虚部满足 $2\|\Im v_t\|^2=D_t(q)/\Phi(q)$。

取四行依次为 $++++,++--,+-+-,+--+$ 的矩阵 $H$。从四份独立角 $a_l$ 到 $\theta=Ha$ 保持乘积 Haar 概率。对每条边的四份提升角 $x_l$，
$$
             \sum_{j=1}^4\cos((Hx)_j)
                   =4\prod_{l=1}^4\cos x_l+4\prod_{l=1}^4\sin x_l.
$$
于是在四重积分中对记录求和，四列相位 $t/4,t/4,s/4,s/4$ 恰好给四张物理图的相位 $a,b,0,0$。按 $+q,-q,+q,-q$ 插入时，物理荷只在第三张图为 $q$。改成 $+q,+q,-q,-q$ 时只在第二张图为 $q$。全取正时只在第一张图为 $q$。这就逐一得到 (1)。另取 $t=s$ 便得各自的范数。

(1) 对两向量的虚部用 Cauchy 得
$$
     A(t,s)\,|D_a(q)-D_b(q)|
                          \le\sqrt{D_t(q)D_s(q)} .                  \tag{2}
$$
例如边界改成二值角时，$t_e,s_e$ 的实数代表仍须一起给定。给任意外角 $a$，可以取 $b_e\in\{0,\pi\}$ 将 $t=a+b,\ s=a-b$ 同时折到半圆，但 (2) 的 $A$ 因子可能很小。

## 点态相位与模的分离

对任意实方向 $f$，以下把 $\partial_f$ 写成点。置
$$
     K_t(f)=-\partial_f^2\log Z(t),\qquad
     B_q(f)=-\Re\,\partial_f^2\Psi_0(q).
$$
以 $s=t+h f$ 代入 (1)，取二阶展开后得到
$$
 \begin{aligned}
    \|\dot u_t\|^2&=\tfrac14(K_0(f)-K_t(f)),\\
    \|\dot v_t\|^2-\|\dot u_t\|^2
        &=\frac{B_q(f)}{4\Phi(q)}.
 \end{aligned}                                                       \tag{3}
$$
三角积求导只多出记录总重数的固定幂，阶乘求和足以保证所需的逐次可导。直接代入 $F_t=F_t(q)$，在每一记录上有
$$
      |\dot v_t|^2-|\dot u_t|^2
              = \frac{4|\Im(\overline F_t\dot F_t)|^2}
                            {Z(t)Z(0)^3\Phi(q)}.
$$
因此有独立于 $t$ 的等式
$$
 \boxed{\qquad
   \frac{[\ |\Im(\overline F_t\partial_f F_t)|^2\ ]}
                    {Z(t) Z(0)^3}=\frac{B_q(f)}{16}
               \qquad\text{对所有实相位表 }t .\qquad}               \tag{4}
$$
这也是一个不用在零点定义相位的写法。若按 $u_t^2$ 作概率，$\partial_f\arg F_t$ 的二次矩正是 $B_q(f)/(16\Phi(q))$。在 $u_t=0$ 处可把导数记为零。还可以用 $\langle v_{t+h f},v_t\rangle$ 的一次项得到
$$
         \mathbb E_{u_t^2}(\partial_f\arg F_t)
                          =\frac{\Im\partial_f\Psi_0(q)}{4\Phi(q)}.
$$
在全正的定向 Taylor 展开里按物理荷 $q$ 归一，则 $B_q(f)/\Phi(q)$ 是有荷与无荷两份净流在 $f$ 上的**二次矩**之差。这里未减去有荷的均值平方。

## 在单项上切换两种标记

另取有限整数荷 $b$，记 $F=F_t$。在同一张记录上额外插入 $\cos(b\cdot a)$ 或 $\sin(b\cdot a)$，相应两个带荷系数为
$$
         c=\tfrac12(F(q+b)+F(q-b)),\qquad
         d=\tfrac1{2\mathrm i}(F(q+b)-F(q-b)).
$$
则
$$
 \boxed{\begin{aligned}
     \frac{[\{\Im(c\bar d)\}^2]}{Z(t) Z(0)^3}
               &=\frac18\operatorname{Cov}_0(C_q,C_b),\\
     \frac{[\{\Re(c\bar d)\}^2]}{Z(t) Z(0)^3}
               &=\frac18\Phi(q)D_t(b),
 \qquad C_p=\cos(p\cdot\theta).
 \end{aligned}}                                                     \tag{5}
$$
事实上记 $P=F(q+b),Q=F(q-b)$，则 $\Im(c\bar d)=(|P|^2-|Q|^2)/4$，$\Re(c\bar d)$ 与 $\Im(P\bar Q)/2$ 只可能相差一个符号。将下列各式的左端都除以 $Z(t)Z(0)^3$，四份角的同一变换分别给
$$
       [|P|^4]\mapsto\Phi(q+b),\qquad
       [|Q|^4]\mapsto\Phi(q-b),\qquad
       [|P|^2|Q|^2]\mapsto\Phi(q)\Phi(b),\qquad
       [P^2\bar Q^2]\mapsto\Phi(q)\Psi_t(b).
$$
展开两个实平方得 (5)。特别在未加相位的内部键上切换标记，虚部平方只看参考图的能量相关，实部平方只看待定图在该键上的亏损。

这里的限制在于 (4) 的概率随外角而变。沿一条外角变化路径，当前模长很小的记录可以在改变外角后取得较大质量。单独控制相位导数而不控制这种质量变化，尚不能由全正图的 $D_0(q)=0$ 得到一般外角下的亏损消失。

## 远截层上同时检验任意多的谐波

在三维 $0<\beta\le\beta_c$，固定内荷 $q$，固定趋向无穷的盒 $Q_R$，$S$ 为其外邻层。全图包含 $Q_R$ 和 $S$，接触 $Q_R$ 的边恰为原格边。$S$ 的外部允许任意有限铁磁图及固定为零的端点，$t$ 仍可在全图任意给定。取支在 $S$ 上的任意有限组 $b$，非负权 $\lambda_b$ 使 $H=\sum_b\lambda_b C_b$ 逐点非负，且 $\langle H\rangle_0>0$。以 $c_b,d_b$ 表示 (5) 左边的两个系数。则
$$
 0\le
    \frac{\sum_b \lambda_b [\{\Im(c_b\overline{d_b})\}^2]}
        {Z(t) Z(0)^3\langle H\rangle_0}
 \le \frac18 \left(\langle C_q\rangle^+_{Q_R}
                           -\langle C_q\rangle^{\rm free}_{Q_R}\right)
                     \longrightarrow0 .
$$
事实上中间式按 (5) 等于 $\frac18(\langle C_qH\rangle_0/\langle H\rangle_0-\Phi(q))$。先给定 $S$ 上所有角，应用任意外角与全正的逐角矩比较，利用 $H$ 逐点非负，得第一项至多为全正盒值。对第二项用 Ginibre 得自由盒下界。最后两夹逼值趋于同一个极限，见[零磁化与角矩比较](../../../ising-to-o-n/work/lee/phase/exterior.md#对-gibbs-态的推论)。这可容许越来越窄的乘积 Fejér 核，代价与用了多少个频率无关。它只在 (5) 的虚部给出小量，实部仍读真实外角下的亏损。
