# 全部半径的角流质量测度

**研究稿，待复核。** 三维最近邻临界自由 XY。不要求 W、无接触或 $Y_R=R b(R)$ 有界。$K,b,N,U$ 见[角流谱量与点态界](../../ward/step.md#谱量与结论)，$N(t)=K_{00}(t e_0)$，$U(t)=-K_{11}(t e_0)$，用键中点位移。

## 归一的角流测度

记 $x(t)=2-2\cos t,\ x_R=x(1/R)$。存在正测度 $\sigma$ 于 $[0,\infty)$，使
$$
 \widehat K_{00}(0,t,0)=\int \frac{x(t)}{x(t)+\lambda}\,d\sigma(\lambda),
                                  \qquad 0<t\le\pi .                \tag{1}
$$
事实上将[单步公式 (7)](../../ward/step.md#单步控制与泡图)在 $x\downarrow0$ 的非负极限放入 $\lambda=0$；其余差值中把 $0<v<1$ 上的 $(1+v)/(1-v)\,d\mu(v)$ 按 $\lambda=(1-v)^2/v$ 推前。积分有限由原公式单调收敛即得，$v=0,1$ 的两项均无差值。

令 $\nu_R$ 为 $[0,\infty]$ 上的概率测度
$$
       \int f\,d\nu_R
           =\frac{x_R}{b(R)} f(\infty)
             +\frac1{b(R)}\int\frac{x_R}{x_R+\lambda}
                             f\big(\sqrt{\lambda/x_R}\big)\,d\sigma(\lambda).
                                                                    \tag{2}
$$
第一项趋零，用[相位下界 (1)](phase.md#结论)。其余部分在极限中仍允许向无穷逃逸。任取 $\nu_R\Rightarrow\nu$ 的子列，定义
$$
    c=\nu(\{\infty\}),\qquad
    d\rho(M)=(1+M^2)d\nu(M)\quad(M<\infty),\qquad
    f(u)=c u^2+\int_{[0,\infty)}\frac{u^2}{u^2+M^2}\,d\rho(M).
$$
则在各自的离零紧集上一致有
$$
 \begin{aligned}
    \frac{\widehat K(k/R)}{b(R)}
       &\longrightarrow f(|k|)\left(I-\frac{k k^{\mathsf T}}{|k|^2}\right),
       &\qquad \frac{b(R/u)}{b(R)}&\longrightarrow f(u) \quad (u>0),\\
    \frac{R^3}{b(R)} K_{ij}(\lfloor R z\rfloor)
       &\longrightarrow
          \int_{[0,\infty)}\!
             \left(\partial_i\partial_j-\delta_{ij}\Delta\right)
                          Y_M(z)\,d\rho(M),                         \tag{3}\\
    \frac{R^4}{Y_R} N(\lfloor t R\rfloor)
       &\longrightarrow
          \frac1{2\pi t^3}\int(1+Mt)e^{-Mt}\,d\rho(M),\\
    \frac{R^4}{Y_R} U(\lfloor t R\rfloor)
       &\longrightarrow
          \frac1{4\pi t^3}\int(1+Mt+M^2t^2)e^{-Mt}\,d\rho(M)
                                               \quad (t>0).
 \end{aligned}
$$
这里 $Y_M(z)=e^{-M|z|}/(4\pi|z|)$。第二式的取整按各自键中点所在格。末两式也可不抽列，在右侧用 $(1+M^2)d\nu_R(M)$ 的有限 $M$ 部分并加 $o(1)$。

## 为何接触二次项不改变转角

轴向公式由 $x(u/R)/x_R\to u^2$ 与 (2) 直接得到，积分核在紧化质量轴上连续，包括 $M=0$ 的值一和 $M=\infty$ 的值 $u^2$。对全方向频率及空间核按[角流极大值列的紧性](../angular/peak.md#紧性与旋转)再抽取离零局部一致极限 $B(k),D(z)$。这里完全不作极大值选择，只用[角流点态与全频界 (8)、(11)](../../ward/step.md#从平面绝对和到各向点态上界)及 $b(vR)/b(R)\lesssim 1+v^{-2}$。于是
$$
         \|B(k)\|\lesssim 1+|k|^2,\qquad
         \|D(z)\|\lesssim |z|^{-3}+|z|^{-5}.                       \tag{4}
$$
$D$ 为 $B$ 的分布逆 Fourier 变换的离零部分。紧性的壳求和只在 $|z|>1$ 使用离零测试的振荡；内壳先合并，在 Fourier 侧用二次多项式界和快速下降核卷积。$B(k)k=0$，且 $B$ 为实对称矩阵，按有符号置换协变。

真实角流的离零核 $-D$ 满足[极向量反射正性和法向解析性](../../infrared/stiffness.md#法向解析性)。此处只须将法向界改为
$C((\Re t)^{-3}+(\Re t)^{-5})$。在[对数半径平滑的复转角](../../infrared/stiffness.md#复旋转)中，两个方向向量仍耗费 $e^{2|\Im\theta|}$，两个幂分别给 $e^{3|\Im\theta|}$ 与 $e^{5|\Im\theta|}$。故总增长至多 $C e^{7|\Im\theta|}$，排除第八及以上谐波。由同文的[双镜面](../../infrared/stiffness.md#去掉第四谐波)消掉第四谐波，得到 $D$ 的旋转协变性。

还要处理 $B$ 的二次接触项。对全部坐标旋转和反射作 Haar 平均，记
$\bar B(k)=\int O^{\mathsf T}B(Ok)O\,dO$。由逆变换的离零协变性及 (4)，$P=B-\bar B$ 是次数至多二的实对称矩阵多项式。它具有有符号置换协变性，且 $P(k)k=0$。故常数项和奇次项为零，二次项可写为
$$
       P_{ii}=a k_i^2+b\sum_{j\ne i}k_j^2,\qquad
       P_{ij}=d k_i k_j\quad(i\ne j).
$$
横向性给 $a=0,\ b+d=0$。这一项本身已按全部旋转协变，而 $P$ 的旋转平均为零，所以 $P=0$。由轴向公式即得 $B$，不必假设某个严格小于二的幂界。

在逆 Fourier 变换中，$c$ 项仅支在原点。其余用 Yukawa 核给出 (3)，可先截断质量，按 $(1+M^2)^{-1}d\rho$ 有限传递分布，分离处可直接逐项微分。令 $z=t e_0$ 得末两式。所有再取极限相同，故原子列有这些极限。末两式的积分核乘 $1+M^2$ 仍在紧化轴上连续且于无穷取零，紧性也就给出了不抽列的版本。

## 逃逸的精确判据

因此对任意 $R\to\infty$ 的列，以下四者等价
$$
 \begin{array}{cc}
     R^4 N(R)/Y_R\to0, & R^4 U(R)/Y_R\to0,\\[2pt]
     b(2R)/b(R)\to1/4, & \nu_R\Rightarrow\delta_\infty .
 \end{array}                                                       \tag{5}
$$
此处单键读数先取整数半径。前三者中任一成立的极限都迫使有限质量处的 $\nu$ 为零，第三者用 $(1+M^2)/(1+4M^2)>1/4$。此时每个固定 $v>0$ 都有 $Y_{vR}/Y_R\to 1/v$。同理 $b(2R)/b(R)\to1$ 等价于 $\nu_R\Rightarrow\delta_0$，对应 (3) 中的两个轴值常数 $1/(2\pi),1/(4\pi)$。中间情形保留整条质量分布。
