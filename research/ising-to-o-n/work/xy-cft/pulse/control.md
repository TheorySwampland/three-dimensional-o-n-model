# 只在四个方向减小噪声的控制检验

**条件定理，研究推导待复核。** 采用[实际连续时钟](../sampling/analytic.md)的设计和 W。由其三形式与四形式的有源方程，给四形式的 $p$ 阶能量乘一枚实权，可把[前四个特征值积分](../sampling/speed.md)的费用系数降到一以下。代价是需要容许四个方向的扩散系数变小。新判据是一份路径期望与控制能量之差，不要求把任意起点取得的条件概率作一致估计。

## 控制过程

固定[指数配对 (1)](../sampling/analytic.md#数据微分和配对)的球半径 $l$ 和参数设计。信号 $S$ 采用该文在 $l^4$ 到 $2l^4$ 之间的光滑截断。记
$$
      \mu_t=\mathcal L(tS+B_t),\qquad
       m_t(y)=E[S\mid tS+B_t=y],\quad C_t(y)=D_y m_t(y) ,
$$
其中 $B_t$ 是独立标准布朗运动，$C_t$ 即信号的后验协方差。$m_t,C_t$ 始终以原先验和这张标准白噪声表计算。包括 $t=0$ 在内，按配分函数
$$
                 h_t(y)=E\exp(y\cdot S-t|S|^2/2)
$$
取 $m_t=\nabla\log h_t,\ C_t=\nabla^2\log h_t$。固定 $l$ 时它们在整个空间有界，各固定阶时空导数也有界。

取常数
$$
       1<p<2,\qquad 0\le\theta<1/2,\qquad
       \theta\le 2(p-1)/p,\qquad \lambda=p-\theta .
$$
任取 $\epsilon>0$。设初时 $s\in(0,1)$，$X_s$ 的律 $\nu\ll\mu_s$，相对熵有限。允许控制 $P_t$ 为四维正交投影，$u_t$ 为实向量。两者可根据已经知道的资料选择，初值以外只看布朗运动的过去。考虑
$$
             dX_t=(m_t(X_t)+u_t)\,dt+
                            (I-2\theta P_t)^{1/2}dW_t,\quad s\le t\le1,
                                                                    \tag{1}
$$
$W$ 为独立于初值的标准布朗运动。以下甚至可以只用有界、有限分段的简单控制。分段端点预先指定，每段的值在其开始以前或开始时确定。有界性可随所用试验改变。

若不共形，存在固定 $c>0$，使在每个充分大 $l$ 上，对应设计均可选择一份上述试验，满足
$$
 \boxed{\qquad
     E\int_s^1\left(\lambda\,\operatorname{Tr}(P_t C_t(X_t))
                                     -\tfrac12|u_t|^2\right)\,dt
                         -\frac{D(\nu\Vert\mu_s)}{1+\epsilon}
                                      \ \ge c l .
       \qquad}                                                      \tag{2}
$$
尤其可取 $p=4/3$，$\theta$ 从下接近 $1/2$，此时 $\lambda$ 从上接近 $5/6$。因而在某列大半径上将左边对所有这些试验的上确界压至 $o(l)$，便足以给磁场共形。$\epsilon$ 可以与 $p,\theta$ 无关地取任意小的固定数。这里的控制过程一般没有原观测的边缘，不能把 (2) 直接与原轨道上的尾概率相较。

## 带权四次能量

沿用[平移三链和演化 (2)、(5)](../sampling/analytic.md#两个演化恒等式)。为与控制的字母区分，记该文 $z=1$ 时的四形式为 $U_t$，三链为 $a_t$。取
$$
 D_t=\partial_t+\tfrac12\Delta +m_t\cdot\nabla,\qquad
 H_t=d_{\mu_t}^*,\qquad
 F_t=d a_t .
$$
有
$$
 \begin{gathered}
    (\partial_t-\tfrac12\Delta+(y/t)\cdot\nabla)U_t
                              = C_t^{[4]}U_t+F_t,\quad
        U_0=0,\qquad H_t U_t=a_t,\\
    \|F_t\|_{q,\mu_t}\le C_q l^{C_q}t^3
                              \qquad(1<q<\infty).
 \end{gathered}                                                       \tag{3}
$$
$C^{[4]}$ 是在四个槽上分别作用再求和。任意 $q$ 的源估计见[平移弱矩 (4)](../sampling/speed.md#变时钟的公式)。若不共形，则给定的三形式 $\omega$ 有
$$
         |\langle U_1,d\omega\rangle_{\mu_1}|
                     =|\langle a_1,\omega\rangle_{\mu_1}|\ge c_* .
$$
由 $\|d\omega\|_2\le e^{-c_*'l}$ 及各分量的全空间多项式上界，插值到 $p/(p-1)$ 得
$$
                          \|U_1\|_{p,\mu_1}\ge e^{c_p l}.            \tag{4}
$$
固定 $l$ 后，(3) 的桥积分方程及有界 $C_t$ 还给 $\|U_t\|_{p,\mu_t}=O_l(t^4)$。

取有界实光滑权函数 $r(t,y)$，固定 $l$ 后前两阶导数有界，置
$$
          E_t=\int |U_t|^p e^r\,d\mu_t,\qquad
                     V=|U|^{p/2-1}U
$$
并约定 $U=0$ 时 $V=0$。对非零 $U$ 定义
$$
             M_{ij}=\langle\iota_i U,\iota_j U\rangle/|U|^2 .
$$
则 $0\le M\le I$ 且 $\operatorname{Tr}M=4$，因任意单位向量的内乘算子是收缩。对任何实对称 $A$，
$\langle U,A^{[4]}U\rangle=|U|^2\operatorname{Tr}(M A)$。零点的 $M$ 可任取固定四维投影。

将 (3) 乘 $p|U|^{p-2}U$ 并用 $\mu_t$ 的密度演化，有
$$
 \begin{aligned}
  E_t'\le{}&\int |U|^p e^r
       \left[p\,\operatorname{Tr}(M C_t)+D_t r
                                         +\tfrac12|\nabla r|^2\right]d\mu_t\\
           &-\frac{2(p-1)}p\int |\nabla V|^2e^r d\mu_t
               +p E_t^{1-1/p}\|F_t\|_{p,e^r\mu_t}.
 \end{aligned}                                                       \tag{5}
$$
说明梯度系数。密度传播的标量生成元是 $D_t$，相对密度的方程左端为 (3) 的算子，故测试 $e^r$ 的微分恰为 $e^r(D_t r+|\nabla r|^2/2)$。由幂的二阶微分，耗散在每个空间方向上对 $\nabla U$ 垂直于 $U$ 的部分为 $\tfrac p2 |U|^{p-2}$，平行部分多乘 $p-1$。换为 $\nabla V$ 后两者分别是 $p/2$ 与 $2(p-1)/p$。固定正时间段可以先对 $(|U|^2+\delta)^{p/2}$ 及 $V_\delta=(|U|^2+\delta)^{p/4-1/2}U$ 作计算。对平行部分，令 $b=|U|^2/(|U|^2+\delta)$，所需比值为
$$
           \frac{p[1-(2-p)b]}{2[1-(1-p/2)b]^2}
                                    \ge\frac{2(p-1)}p .
$$
它在 $0\le b\le1$ 递减。送 $\delta\downarrow0$ 时其它各项由支配收敛，梯度项用弱下半连续性。对无穷空间先截到大球，(3) 中信号有界，桥积分及其导数在固定 $l$ 下至多指数增长，足以用高斯尾收回。以下微分不等式也可按时间积分理解。

对 $V$ 用[加权外微分的平方恒等式 (3)](../sampling/analytic.md#两个演化恒等式)，密度换成 $e^r\mu_t$。负对数密度的 Hessian 是 $I/t-C_t-\nabla^2r$。舍去两个非负平方，得
$$
      \int|\nabla V|^2e^r d\mu_t
        \ge \int |U|^p e^r
            \left[\operatorname{Tr}(M(C_t+\nabla^2r))-4/t\right]d\mu_t .
$$
在 (5) 只取 $\theta$ 倍，利用 $M$ 在所有秩四投影的凸包内。因此若
$$
 \begin{aligned}
 \partial_t r+\tfrac12\operatorname{Tr}[(I-2\theta P)\nabla^2 r]
       +m_t\cdot\nabla r+\tfrac12|\nabla r|^2+
                          \lambda\operatorname{Tr}(P C_t)
                                 \le \zeta
                    \qquad(P\text{ 任意秩四正交投影}),              \tag{6}
 \end{aligned}
$$
就有
$$
          E_t'\le (4\theta/t+\zeta)E_t+
                                  pE_t^{1-1/p}\|F_t\|_{p,e^r\mu_t}.
$$
以初时趋零，$\|U_t\|_{p,\mu_t}=O_l(t^4)$，且 $4\theta/p<4$，故
$$
             E_1^{1/p}\le e^{\max(\zeta,0)/p}
                      \int_0^1 t^{-4\theta/p}\|F_t\|_{p,e^r\mu_t}\,dt .
                                                                    \tag{7}
$$
在此处如有范数零点，可先对带时间因子后的能量加正小常数，再取 $p$ 次根积分。

## 从控制值函数取得实权

令 $r_*(s,y)$ 为从 $(s,y)$ 出发、以上述简单控制计算 (2) 中积分期望的上确界。零漂移修正且 $C_t$ 非负，故 $0\le r_*\le C_l$。将系数在 $t<0$ 和 $t>1$ 按端点常值延拓，在一小段负时刻也用终点一的同一定义。$t\ge1$ 置 $r_*=0$。下述给出 (6) 的光滑近似所需细节。

* 对任一共同控制，两个起点解的距离由 $m_t$ 的全局 Lipschitz 常数及 Grönwall 控制。在强度上界各不相同的简单控制中，漂移费用相同而抵消，$r_*$ 因而在空间 Lipschitz，常数只需固定 $l$ 后有限。
* 在任一短段 $[t,t+h]$ 先取常控制 $P,u$。到时后可依 $X_{t+h}$ 的位置近似选择以后的控制。在一个大球内用有限网格的近优控制，在球外用 $u=0$，以空间 Lipschitz 和球外概率取误差趋零。合并有限个分段端点仍是简单控制，故
$$
 r_*(t,y)\ge E_{t,y}\left[
            \int_t^{t+h}
             \big(\lambda\operatorname{Tr}(P C_v(X_v))-|u|^2/2\big)\,dv
                                      +r_*(t+h,X_{t+h})\right]       \tag{8}
$$
  在 $t+h\le1$ 成立。反过来，任何控制后段的条件收益至多是该起点的 $r_*$。在近优控制上 $E\int |u_t|^2dt\le C_l$，因收益非负到任意小量。用扩散的二阶等距和 Cauchy，短段平均位移至多 $C_l\sqrt h$。结合 (8) 取 $u=0$ 得时间的 $1/2$ 阶连续性。
* 对每个固定的 $P,u$，(8) 给分布意义的不等式
$$
   \partial_t r_*+\tfrac12\operatorname{Tr}[(I-2\theta P)\nabla^2 r_*]
         +(m_t+u)\cdot\nabla r_*+\lambda\operatorname{Tr}(P C_t)
                                                        -|u|^2/2\le0.
$$
  具体将 (8) 对非负光滑紧支测试积分，第二项对初始测试密度用短时演化的伴随，再除以 $h$ 取极限。也可把短段解以 $y+h(m_t(y)+u)+\sqrt h(I-2\theta P)^{1/2}G$ 替代。由空间 Lipschitz，期望中的误差为 $O_l((1+|u|)h^{3/2})$。对这个近似先作起点的光滑换元再作高斯卷积，得到同一伴随。
* 用非负光滑核在时空半径 $\gamma$ 内卷积，只向较早的时刻取值，得到 $r_\gamma\ge0$。扩散及 $u$ 的项可直接交换。$m_t,C_t$ 的交换误差用系数一致连续性及 $r_*$ 的空间 Lipschitz 上盖，至多为 $\zeta_\gamma\to0$，与 $P,u$ 无关。故平滑后可对 $u$ 取上确界，得到 (6)，$r=r_\gamma$。固定 $l$ 送 $\gamma\downarrow0$ 时在 $[0,1]$ 上一致收敛。

将这组实权用于 (7)，再用 (3) 中 $q=p(1+\epsilon)/\epsilon$ 的界及 Hölder，
$$
  \|U_1\|_{p,\mu_1}\le
           C_\epsilon l^{C_\epsilon}
       \sup_{0<t<1}\left(E_{\mu_t}e^{(1+\epsilon)r_*(t,\cdot)}
                                     \right)^{1/[p(1+\epsilon)]}.
$$
这里用 $r_\gamma(1,\cdot)\ge0$，且时间积分 $\int_0^1 t^{3-4\theta/p}dt$ 有界。由 (4) 可取某个 $s$ 使右边相应的对数期望至少为 $c l$。对 $\mu_s$ 以 $e^{(1+\epsilon)r_*}$ 归一改权，得到 $\nu$。此时
$$
 E_\nu r_*(s,X_s)-D(\nu\Vert\mu_s)/(1+\epsilon)
               =(1+\epsilon)^{-1}\log E_{\mu_s} e^{(1+\epsilon)r_*}.
$$
如 (8) 的后段选择，对这份 $\nu$ 用有限网格使实际控制的期望距离最优值至多一。于是有 (2)。

在 $\theta=0$ 时该式只用通常噪声，$\lambda=p>1$。取正的 $\theta$ 将系数压低时，正是加权梯度项中的 Hessian 把相应四个方向的二次变差减去 $2\theta$。尚未从真实后验的分离多盒推出 (2) 所需的反向上界。
