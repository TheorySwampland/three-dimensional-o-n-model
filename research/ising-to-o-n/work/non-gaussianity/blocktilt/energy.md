# 一座薄柱上的真实预测与逐质量能量

**研究推导，待复核。** 使用[整盒预测](../steep/capacity.md#盒内的全部真自旋)的三维球面模型和反射假设。这里仅需格距极限后的普通磁二点在正距紧集上一致收敛到
$$
           G(x)=\int G_q(x)\,d\nu(q),\qquad
           G_q(x)=e^{-q|x|}/|x|,\qquad \nu\ge0,\quad q\ge0 .
$$
允许 $\nu$ 的总质量无穷，要求 $\int e^{-a q}d\nu(q)<\infty$ 对每个 $a>0$ 成立。使用单色点端 $X_R(i)=\sqrt{2/g_R}\,s_i^1$。可取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，固定 $N\ge3$，先取偶周期热力学极限，再取 W 和可积二荷纪录的共同子列。

## 结论

$B$ 为中心 $z$、棱平行坐标轴的闭直角盒，前两维边长 $\delta$，第三维长 $\ell=\sqrt\delta$，记 $a=\log(\ell/\delta)$，$B_R=RB\cap\mathbb Z^3$。若 $y_R/R\to y$，则
$$
 \boxed{\qquad
     \limsup_R\ \mathbb E\big|\mathbb E[X_R(y_R)\mid s_{B_R}]\big|^2
        \le \frac{\ell}{2a}\left[
            \int G_q(y-z)^2\,d\nu(q)+o(1)\right].
           \qquad}                                                  \tag{1}
$$
误差在 $\delta\downarrow0$ 时趋零，允许 $y,z$ 在固定分离紧区内移动。此处的条件期望取目标盒内的全部真自旋。固定 $R$ 时若先在周期图上计算预测二阶矩再取热力学极限，结果相同。事实上给定有限盒内自旋的根预测可以先加一个足够大的有限邻域。更直接地，固定这有限个格点及根，其联合密度是邻点给定后有限 Gibbs 密度的混合，关于所取变量一致有界、等度连续并有一致正下界，常数允许依赖 $R$。因此有限维弱收敛给出密度一致收敛，足以计算预测平方。

## 从六个外半空间得到同一族函数

固定直角盒 $B$。取任意 $s_{B_R}$ 可测的实读数 $U_R$，$\mathbb E U_R^2\le1$。沿共同子列在 $B^c$ 取
$$
                   u(x)=\lim_R\mathbb E[U_R X_R(x_R)],
                         \qquad x_R/R\to x .
$$
由反射 Cauchy，正距紧集上的点预测二阶范数一致有界，且邻近点预测的差在二阶范数趋零。确实在同一张隔开盒与这两个点的分面上取反射平方，使用跨面二点的连续收敛即可。故可先在稠密点集选定，再取连续延拓。

取盒的一张外半空间 $H$，用坐标 $(t,w)\in(0,\infty)\times\mathbb R^2$，$t$ 向盒外增加。对其中有限个点和实数 $c_i$，在格点上用趋近于盒面的平行分面并取反射 Cauchy，得到
$$
 \left|\sum_i c_i u(t_i,w_i)\right|^2
 \le \sum_{i,j} c_i c_j G(t_i+t_j,w_i-w_j)
 =\int\left|\sum_i c_i e^{-\omega t_i+\mathrm i p\cdot w_i}\right|^2
                                  \frac{2\pi}{\omega}\,dP(p)d\nu(q),
$$
其中 $\omega=(|p|^2+q^2)^{1/2}$，$dP(p)=dp/(2\pi)^2$。末步是对 $G_q$ 作两维 Fourier 变换，也可直接对 $(-\Delta+q^2)G_q=4\pi\delta_0$ 作横向变换解一维方程。

因此存在 $b_H(q,p)$，可取 $b_H(q,-p)=\overline{b_H(q,p)}$，使
$$
 \begin{aligned}
   u(t,w)&=\int u_{H,q}(t,w)\,d\nu(q),\\
   u_{H,q}(t,w)&=\int e^{-\omega t+\mathrm i p\cdot w}
                                      \frac{2\pi}{\omega} b_H(q,p)\,dP(p),\\
   \int |b_H(q,p)|^2\frac{2\pi}{\omega}\,dP(p)d\nu(q)&\le1 .
 \end{aligned}
$$
只需在这些指数的实线性闭包上用 Riesz 表示。对几乎每个 $q$，
$(-\Delta+q^2)u_{H,q}=0$ 于 $H$，并由 Plancherel 得
$$
     \frac1{4\pi}\int d\nu(q)\int_H
         (|\nabla u_{H,q}|^2+q^2 |u_{H,q}|^2)\,dx
             =\frac12\int |b_H(q,p)|^2\frac{2\pi}{\omega}
                                            \,dP(p)d\nu(q)\le\frac12 .
                                                                    \tag{2}
$$
还有
$$
             \int\|u_{H,q}\|_{L^6(H)}^2\,d\nu(q)\le C .
                                                                    \tag{3}
$$
确实可先将 $b_H$ 截在 $1/M\le\omega\le M$，此时每个所用函数在半空间有普通 $H^1$ 正则性，偶延拓后用三维齐次 Sobolev 不等式。再由 (2) 和半空间内部逐点收敛去掉截断。因而即使 $\nu$ 在零有原子也成立。

两个半空间 $H,H'$ 相交时，上述每份分解在交叠处相同。固定交叠处的一点 $x$。给定小于其到两边界距离的 $c>0$，两份 $|u_{H,q}(x)|d\nu(q)$ 均有 $c$ 阶指数矩，由表示式及 Cauchy 即得，同样允许局部逐次微分。因此对每个整数 $k\ge0$，
$$
        \int q^{2k}u_{H,q}(x)\,d\nu(q)
             =\Delta^k u(x)=\int q^{2k}u_{H',q}(x)\,d\nu(q).
$$
把有号测度之差向负半轴偶延拓，全部矩为零，有小指数矩，故为零。用可数稠密点及连续性，可对几乎每个 $q$ 同时粘合六个外半空间，给出 $B^c$ 上的一份光滑解 $u_q$。这只在一枚局部读数与磁场的配对上识别了逐质量函数，未构造可从不同真面共同读取的随机场。

## 只在两张相对的外半空间支付主项

平移到 $z=0$。取 $d=\ell/a^2$，用[薄柱截断](../plateau/tube.md#细柱的能量常数)。具体地，$\chi$ 为横向和纵向截断的乘积。横向半径 $r$ 小于 $\delta$ 时取一，$\delta\le r\le d$ 时取 $\log(d/r)/\log(d/\delta)$，其外为零。纵向在盒两端以外各多留长度 $d$ 的平台，再各用长度 $d$ 线性降到零。则 $\chi$ 在 $B$ 的邻域为一，
$$
  \frac1{4\pi}\int |\nabla\chi|^2\le(1+o(1))\frac{\ell}{2a},
  \qquad
  \frac1{4\pi}\int_{|x_1|\le\delta/2}|\nabla\chi|^2
                                    =o(\ell/a).                     \tag{4}
$$
第一式的横向项至多 $(\ell+4d)/(2\log(d/\delta))$，纵向项为 $O(d)$。第二式中只需对横向积分多计角度比例 $O(\delta/r)$，故横向项为 $O(\ell/a^2)$。

对 $y$ 在与原点分离的固定紧区内，$\delta$ 充分小时 $\chi$ 的支撑和 $y$ 分离。由 Green 公式，
$$
  u_q(y)=\frac1{4\pi}\int_{B^c}
    \big(G_q(x-y)\nabla u_q(x)-u_q(x)\nabla G_q(x-y)\big)
                                        \cdot\nabla\chi(x)\,dx .
$$
这是将散度与 $1-\chi$ 配对。可先在无穷远截断，再由 (2) 和 (3) 去掉，因半径 $M$ 的壳上 $G_q\lesssim M^{-1}$、$|\nabla G_q|\lesssim M^{-2}$，两项误差均为 $O_q(M^{-1/2})$。对 $q$ 积分，含 $\nabla G_q$ 的项为 $o(\sqrt{\ell/a})$。确实其绝对值至多为
$$
 C\|\nabla\chi\|_{6/5}\left(\int\|u_q\|_{L^6(B^c)}^2d\nu(q)\right)^{1/2}
                 \left(\int \sup_{x\in\operatorname{supp}\chi}
                               |\nabla G_q(x-y)|^2 d\nu(q)\right)^{1/2}.
$$
后两项由六份 (3) 及正距的指数衰减一致有界，第一项至多为 $C\ell\|\nabla\chi\|_2$。

对含 $\nabla u_q$ 的项，在薄层 $|x_1|\le\delta/2$ 中用六份 (2) 的和及 (4) 第二式，Cauchy 给 $o(\sqrt{\ell/a})$。在薄层外只有第一坐标的两张相对外半空间，各自 (2) 的代价至多为 $1/2$，合计恰至多为一。故余项至多为
$$
       \left(\frac1{4\pi}\int |\nabla\chi|^2\,dx\right)^{1/2}
       \left(\int \sup_{x\in\operatorname{supp}\chi}
                              G_q(x-y)^2\,d\nu(q)\right)^{1/2}.
$$
据 (4) 及支配收敛即得 $|u(y)|^2$ 满足 (1) 的上界。各个误差估计与 $U_R$ 无关。用归一的真实磁预测作 $U_R$，零预测处取零，沿取得二阶矩上极限的子列应用上述论证即得 (1)。

沿用[近场平移 (1)](probe.md#结论)的临界输入，将 (1) 乘 $\theta\alpha$ 即得普通根闭迹命中柱子的上界，尺度单位为 $b_R$。开根后得到[谱差控制余核](defect.md)所用的真空圈上界。这里的常数中保留 $\int G_q^2d\nu(q)$，一般未得到 $(\int G_qd\nu(q))^2/\int d\nu(q)$。
