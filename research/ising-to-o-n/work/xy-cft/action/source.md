# 任意磁指数的条件协方差与时间零面的有界制备

**研究推导，待复核。** 把[线性磁窗的镜面预测](../../non-gaussianity/mirror/window.md)推广到任意两分量的指数及全阶读数。在三维自由 XY 的 $\beta_\chi$，真磁场正时间准备可由物理有界的时间零面上有界**经典乘子**作用于真空逼近。可以同时避开任意有限组坐标直线。此结论不需平均压强条件、格点等时二点的可积上界或精确尺度协变。

## 有限图的两份线性源

取零场有限铁磁 XY 图，$J_{xy}\ge0$，令
$$
      G_{xy}=\mathbb E(s_x\cdot s_y),\qquad
      F=\sum f_x\cdot s_x,\quad B=\sum b_x\cdot s_x,\qquad
      c_x=|f_x|+|b_x|.
$$
系数是实平面向量，假设 $c^{\mathsf T}G c\le L$。任给点集 $D$ 的真实自旋，另可逐点独立给出 $\sqrt{\tau_x}s_x+Z_x$，$Z_x$ 是标准平面高斯，$\tau_x\ge0$，记全部记录为 $\mathcal D$。在无场普通开迹从 $x$ 到 $y$ 的概率下，用[带参数的路径](../../continuity/noisy-path.md#一条带削弱参数的路)及其剩余半径 $p_v$。定义
$$
   W_D(f,b)=\sum_{x,y}|f_x|\,|b_y|\,G_{xy}
       \mathbb E_{xy}\!\left[
            \mathbf 1_{\{\gamma\cap D=\varnothing\}}
          \exp\big(-\tfrac12\sum_v\tau_v(1-p_v^2)\big)\right].        \tag{1}
$$
若 $G_{xy}=0$，该项取零。无噪声记录时置 $\tau=0$。

对任意 $0<q<1$ 和任意 $M<\infty$ 有
$$
 \boxed{\quad
    \sup_{|z|,|w|\le M}
    \mathbb E\big|\operatorname{Cov}(e^{zF},e^{wB}\mid\mathcal D)\big|
                  \le C_{L,M,q}\, W_D(f,b)^q .
       \quad}                                                        \tag{2}
$$
协方差是双线性的，$z,w$ 可为复数。左侧的常数与观测数目、噪声精度和图大小无关。允许在每组内有固定多枚线性源并取其任意固定阶混合矩，(1) 中各侧系数改用本组各向量长度之和，仍有相应次数的常数。

## 在记录后再倾斜

记 $H(u,v)=\mathbb E[e^{uF+vB}\mid\mathcal D]$，先取实 $|u|,|v|\le M$。此时
$$
       \mathbb E\!\left[H(u,v)|\partial_u\partial_v\log H(u,v)|\right]
                          \le C_{L,M} W_D(f,b).                      \tag{3}
$$
事实上对数混合导数是在给定记录后再以 $uF+vB$ 倾斜的两源协方差。对每对端点用[任意实平面外场的两腿界 (3)](../../embedding/association/probe-root.md#任意有限铁磁-xy-图)，以 $K^\circ_{xy}$ 记不走场腿的标记权。若任一端已给出则协方差为零。其他端点有
$$
 \begin{aligned}
    \mathbb E\big[H(u,v) K^\circ_{xy}\big]
       =\int_{\gamma\cap D=\varnothing}
       \exp\!\left(-\tfrac12\sum_l\tau_l(1-p_l^2)\right)
       \frac{Z(J(p),p(uf+vb))}{Z(J,0)}\,dw_{xy}(\gamma),
 \end{aligned}                                                       \tag{4}
$$
$J(p)_{ij}=p_ip_jJ_{ij}$，$Z(J,h)$ 为有实场的配分。$dw_{xy}$ 用[高斯消元 (2)](../../continuity/noisy-path.md#一条带削弱参数的路)的约定，无场、无记录时 (4) 为 $G_{xy}/2$。具体地，给定记录后倾斜图的条件配分分母先被 $H$ 和真实记录密度消去。标记路避开已给出的角，路径所在点上**全部**剩余腿乘 $p_l$，包括新源和高斯报告。对标准高斯参考积分给指数项，再对已给出的角积分补回全部原边，即得 (4)。已给出的点上 $p_l=1$，其新源也被补回。

在削弱后的图上用[同色配对 (2)](../../os/cluster.md#分量不等式)及边单调性即得
$$
     \frac{Z(J(p),p(uf+vb))}{Z(J(p),0)}\le \exp(C M^2 L).
$$
这只在普通零场图上求实源指数矩。把它代入 (4)，所剩正积分恰是 (1) 的逐对路径权除二，故得 (3)。

## 从对数混合导数到复指数

仍在上述实方形内。$H,H^{-1}$ 和 $H$ 的至多二阶导数有任意固定次绝对矩的一致界。对倒数用 $H^{-1}\le H(-u,-v)$，其余由条件 Jensen 和两枚实窗的一致次高斯尾得出。故 $A=|\partial_u\partial_v\log H|$ 也有这些界。对固定实 $z,w$，置
$T=H(z,w)+H(z,0)H(0,w)$。对任意 $q'\in(0,1)$，用
$$
 \mathbb E(T A)
   =\mathbb E\big[(HA)^{q'}\,T A^{1-q'} H^{-q'}\big]
   \le (\mathbb E HA)^{q'}
         \left(\mathbb E[T^{1/(1-q')}A H^{-q'/(1-q')}]\right)^{1-q'}
   \le C_{L,M,q'} W_D(f,b)^{q'} .
$$
在右边两项中 $H,A$ 仍取于 $(u,v)$。因 $H(0,0)=1$，积分混合导数并用 $|a-b|\le(a+b)|\log a-\log b|$ 得到实方形上的 (2)，指数为 $q'$。

为说明复化不需有场零点控制，记条件协方差为 $C(z,w)$，这是到记录的 $L^1$ 中的整函数。在每个固定复双圆盘上有一致界，仍由指数矩给出。取 $q<q'<1$，$\delta=W_D(f,b)\in(0,1)$。零值和大于等于一的情形分别用全纯唯一性和直接界。固定 $M\ge1$，在每轴 $[-M,M]$ 上作 $n+1$ 个等距节点的多项式插值，两轴相乘。在 $|z|,|w|\le M$ 上，两次插值的范数至多 $C_0^n$，$C_0$ 为绝对常数。单轴第 $i$ 个基多项式的模至多 $n^n/(i!(n-i)!)$。由半径 $R>M$ 上的 Cauchy 插值余项，单轴误差至多
$C_{L,R}(2M/(R-M))^{n+1}$，双轴误差至多再乘 $1+C_0^n$。取 $n$ 为 $\kappa\log(1/\delta)$ 向上取整，$\kappa\log C_0<q'-q$，随后固定充分大的 $R$。插值项及余项都至多 $C_{L,M,q}\delta^q$。这证明了 (2)。多源情形按固定轴数作同样的插值和 Cauchy 提取，实倾斜中用每组的绝对系数和即可。

## 只读有限零面并避开直线

回到三维自由 XY 的 $\beta_\chi$，令 $R=1/a$，取盒质量 $X_R$，$F$ 为任意实两分量光滑紧支正欧氏时间磁窗，
$$
           F=\frac{\sum_x f(x/R)\cdot s_x}{\sqrt{R^3 X_R}} .
$$
以 $\Pi$ 表整个时间零面，$\theta$ 是时间反射。在格点平面上取半径 $KR$ 的中心方窗，删去总数固定为 $m$ 的若干条平行于任一空间坐标的带，每条半宽至多 $hR+1$，所得格点集记作 $D$。可以不删带。要求 $K\ge K_0(f)$，$0\le h\le1$。有
$$
 \boxed{\quad
    \|\mathbb E[e^{iF}\mid\Pi]-\mathbb E[e^{iF}\mid D]\|_2^2
       \le C_{f,q}
      \left(\frac1K+
       \frac{m\,C_{f,K}}{\log(2+R/(1+hR))}\right)^q ,
       \quad 0<q<1 .
       \quad}                                                        \tag{5}
$$
常数对删带位置一致。不删带时没有第二项。等式左侧亦可用任意固定次数的磁窗多项式代替指数，改变常数。

事实上由[整面 Markov 性](../../ising-ii/plane.md#整层-markov-性)，两项平方范数之差为
$$
               \mathbb E\operatorname{Cov}
                         (e^{iF},e^{-i\theta F}\mid D).
$$
先在有限自由盒上用 (2)，取 $B=\theta F$，不加高斯报告。$L$ 一致有界由[盒和的两尺度估计](../../infrared/scale.md)得到。两端间任何避开 $D$ 的标记路径，或走出半径 $KR$ 的三维盒，或经过被删带之一。用有限盒中的无场开迹逐项取并上界。第一组在自由盒极限后至多 $C_f/K$，即[六个远面的估计 (5)](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)，用非负光滑包络盖住向量窗的长度。

对任一删带 $S$，同样取正包络，在固定一根自旋方向上作归一线性窗 $U$。按[共同观测集上的同号预测 (1)](../../continuity/predict-ward.md#一任意共同的观测集)，命中 $S$ 的权至多
$$
             2\|\mathbb E[U\mid S]\|_2
                    \|\mathbb E[\theta U\mid S]\|_2 .
$$
先在固定 $R,K$ 下传全格，所有条件期望只用有限自旋的边缘密度收敛，见[有限窗的传递](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)。两端与时间零面均有正物理距离，$S$ 位于格长 $2KR+O(1)$、短轴半宽 $hR+O(1)$ 的一维细管。由[细管的经典最大相关 (1)](../../ising-ii/tube.md#结论)，两个条件均值范数都至多为 $C_{f,K}/\sqrt{\log(2+R/(1+hR))}$。这便得 (5)。先令格距趋零，在固定 $K$ 下令 $h$ 下降至零，最后 $K$ 可任意大。

## 磁空间的包含

沿任何上述标准归一的磁场收敛列，令 $j_{\rm m}$ 为正时间磁准备在真实平面 $L^2$ 超积中的嵌入。给定有限组水平及竖直物理直线 $\mathcal S$，令 $\mathcal L_{\rm cl}(\mathcal S)$ 为在固定物理紧集上、与 $\mathcal S$ 有正距的一致有界经典乘子列作用于真空的复线性闭包。支撑与正距均可随向量改变。则
$$
        \boxed{\qquad j_{\rm m}\mathcal H
           \subset\mathcal L_{\rm cl}(\mathcal S)
           \subset\mathcal H_{\rm loc}.\qquad}                        \tag{6}
$$
确实，正时间指数磁窗在磁 Hilbert 空间中张成稠密族。用指数有限差商得多项式，再用[分离磁矩](../../ward/flux/chart.md)得正时间点词的空间时间涂抹逼近，也可直接在欧氏律中用有界柱函数的 Fourier 唯一性。指数窗在真实平面中的代表就是条件于 $\Pi$ 的均值，乘子范数至多一。由 (5) 可用条件于 $D$ 的乘子逼近，同样范数至多一。此处不要求这些乘子是固定有限个连续场测试的函数。

因此在[整个远端互信息衰减](../equality/tail.md#尺度条件和结论)可用的列上，[有界制备上的远端删除](../equality/tail.md#有界区制备上的远端删除)对所有磁输入直接适用，不再需要[两条切口上的投影](row.md)或等时强读数。保留 (2) 的条件记录时仍只有磁窗的平均协方差估计，尚未控制两个任意量子系统的测量后迹距离。
