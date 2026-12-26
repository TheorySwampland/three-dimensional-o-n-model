# 只在一枚磁点的振子热轨道上测曲率

**条件定理，研究推导待复核。** 三维零场自由 XY 取 $\beta_\chi$ 及 [W](../normalization.md)，令 $d=\Delta-1/2\in(0,1/4)$。使用[磁点正振子检验](../copy/oscillator.md)、[低谱指数权与预解配对](../copy/harmonic.md)及[磁迹的小半径估计](filter.md#一次半径的实际磁迹)。以下不假设 $B$ 有自伴实现、任一方向的弱交换子界、原点标量关系、无零半径漏失或格点压强。这里引用的指数权和磁迹估计分别不依赖对应页面的曲率和标量假设。

## 结论

在去掉 $p,Y$ 的质量重数空间写
$$
             H=\mathsf M^2/4,\qquad Q=R^2,\qquad K=H+Q ,
$$
$R=\widehat R$，$K$ 是正振子的闭形式和。记 $\gamma$ 为第一磁分量真空点的质量标签，按一次质量谱上的常数一读取。用 $L$ 表[抛物线的一次项](../copy/harmonic.md#半径截断的基本式)，在有界半径上
$$
            L(v,w)=i\{H(Qv,w)-H(v,Qw)\},
$$
在 $V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}R$ 按形式延拓。取
$$
      \mathcal R(u)=\Re\{-i L(Hu,u)\},\qquad
             u\in\operatorname{Dom}H,\quad u,Hu\in V .
$$
这是[单侧曲率](../copy/harmonic.md#用预解式保留曲率符号)的形式版本。有界半径的 $\operatorname{Dom}H^2$ 测试上恰为 $Q[Hu]-\Re\langle H^2u,Qu\rangle$。

任取 $0<\theta<1/2$ 和大数 $T$，只用一段时间 $T\le t\le2T$。置
$$
   r=\theta T,\qquad s=\tanh r,\qquad \epsilon=e^{-2r},\qquad
   f(t)=e^{sQ}e^{-tK}\gamma,\qquad
   u(t)=(1+\epsilon H)^{-1}f(t).
                                                                    \tag{1}
$$
这里的 $u(t)$ 是本页的预解向量，不是半径嵌入的解析向量。若
$$
 \boxed{\qquad
    \liminf_{\theta\downarrow0}\ \liminf_{T\to\infty}
       \frac1T\int_T^{2T}
          \left(d-\frac{\mathcal R(u(t))}{H[u(t)]}\right)_+dt=0 ,
            \qquad}                                                \tag{2}
$$
则全部磁矩共形。在 $H[u]=0$ 时取被积量为零。若不共形则下文证明，该情形在每个固定 $\theta$ 上的充分大 $T$ 均不发生。

具体地，以 $\beta$ 表 $\gamma$ 在 $K$ 上所见正谱测度的下端，允许 $\beta=0$。若 $\beta<d$，则对每个固定 $0<\theta<1/2$，
$$
 \boxed{\quad
   \liminf_{T\to\infty}\frac1T\int_T^{2T}
          \left(d-\frac{\mathcal R(u(t))}{H[u(t)]}\right)_+dt
                  \ge d-\beta-\frac{\beta\theta}{d}.
         \quad}                                                     \tag{3}
$$
所以此处不须先识别一个低谱投影或要求其像内的所有向量满足下界。只用一条实际由点向量决定的热轨道及一份确定的预解尺度。没有从 W 证明 (2)。

## 不需要曲率的指数上盖

对 $P_a=\mathbf1_{[0,a]}(K)$，$a>0$，有
$$
   \|e^{sQ}P_a\|\le e^{ar},\qquad
   \|H^{1/2}e^{sQ}P_a\|\le \sqrt a\,e^{ar}.
                                                                    \tag{4}
$$
这就是[得到指数权](../copy/harmonic.md#得到指数权)的第一步。该步对任意有限 $a$ 成立，只用半径乘子的二次式。具体以等于 $Q$ 的内截断 $q_n\le Q$ 代入能量恒等式，$N_n(s)=\|e^{s q_n}P_a\|^2$ 满足
$N_n(s)\le1+\int_0^s 2a N_n(v)/(1-v^2)\,dv$。
取极限给 (4)，不需要那里的 $a<h$ 约束。

$\|P_a\gamma\|\le C\sqrt{1+a}$，由磁点在 $\operatorname{Dom}\sqrt H$ 上的连续性及 $H\le K$。用谱积分
$$
               e^{-tK}\gamma
                    =\int_\beta^\infty t e^{-ta} P_a\gamma\,da .
$$
于是 (4) 和 $t\ge T,\ r< T/2$ 给
$$
         \|f(t)\|+\|H^{1/2}f(t)\|
                      \le C_\beta e^{-\beta(t-r)} .                   \tag{5}
$$
同一积分对 $t$ 求导也绝对收敛，记 $g(t)=-f'(t)=e^{sQ} K e^{-tK}\gamma$。可把 $r$ 换成 $r+1$，在每个固定 $T$ 仍收敛，故 $f,g$ 都在 $Q$ 算子域且按该图范数连续。乘子的局部证明还给
$$
     H(v,f)+(1-s^2)\langle v,Q f\rangle-is L(v,f)
                                     =\langle v,g\rangle
                            \qquad(v\in V).                         \tag{6}
$$
确实先在每个 $P_a$ 内用[加权配对 (5)](../copy/harmonic.md#得到指数权)。此式只用相位二次式。再把 $P_a$ 的截断移至无穷，以上绝对收敛界足以传递。

## 用磁迹看预解向量

以下假设 $\beta<d$。按[一次谱的磁点](../copy/oscillator.md#只在一枚磁点上测正振子的谱底)，$\gamma$ 在一次质量表示上是常函数。对任意 $v\in\operatorname{Dom}\sqrt H$，
$$
   |\langle\gamma,v\rangle|\le C_d \|v\|^{1-d} H[v]^{d/2},\qquad
   |\langle\gamma,v-(1+\epsilon H)^{-1}v\rangle|
                          \le C_d\epsilon^{(1-d)/2}\sqrt{H[v]} .    \tag{7}
$$
第一式先将一次质量段切在 $m=M$，分别用 $C M^d\|v\|$ 和 $C M^{d-1}\sqrt{H[v]}$，再优化。第二式对质量函数 $\epsilon m^2/(4+\epsilon m^2)$ 用一次 Cauchy，不等式平方中的权积分是
$C\int_0^\infty (\epsilon m^2/(4+\epsilon m^2))^2 m^{2d-3}dm=C_d\epsilon^{1-d}$。

有 $e^{-sQ}\gamma=\gamma$ 在形式对偶上，见[在整步上读取磁点](../copy/drift.md#在整步上读取磁点)，该处只用半径谱序。因此
$$
    \langle\gamma,f(t)\rangle
       =\langle\gamma,e^{-sQ}f(t)\rangle
       =\langle\gamma,e^{-tK}\gamma\rangle
                        \ge c_\delta e^{-(\beta+\delta)t}
                                              \quad(\delta>0).
$$
最后一步用 $[\beta,\beta+\delta]$ 有正谱质量。由 (5)、(7)，把 $f$ 换成 $u$ 的磁迹误差至多
$$
                       C e^{-\beta t-(1-d-\beta)r}.
$$
因为 $d<1/4$ 且 $\beta<d$，固定 $\theta$ 后可取任意充分小的 $\delta>0$，使 $2\delta<(1-d-\beta)\theta$。则在整个时间段内，$u$ 的磁迹的模至少 $c_\delta e^{-(\beta+\delta)t}/2$。用 (7) 第一式、$\|u\|\le\|f\|$ 及 (5) 得
$$
     H[u(t)]\ge c'_\delta
              \exp\left(-2\beta t-\frac{2\delta t}d
                           -\frac{2\beta(1-d)}d r\right).             \tag{8}
$$
尤其 $H[u(t)]>0$。定义
$$
              X(t)=\langle f(t),H(1+\epsilon H)^{-1}f(t)\rangle
                            =H[u]+\epsilon\|Hu\|^2 .
$$
由 (5)、(8)，
$$
      H[u(t)]\le X(t)\le C_\beta^2 e^{-2\beta(t-r)},\qquad
      (1-s^2)\frac{\|u(t)\|^2}{X(t)}
                    \le C_\delta
                \exp\left(-2(1-\beta/d)r+2\delta t/d\right).         \tag{9}
$$
再要求 $2\delta<(d-\beta)\theta$，右端在整段一致趋零。

## 只测一条轨道上的二阶差

在 (6) 取 $v=Hu$。这合法，因为预解式由
$$
      (1+\epsilon H)^{-1}
              =\int_0^\infty e^{-a}\cos(a\sqrt{\epsilon H})\,da
$$
及[根号的有限传播](../copy/harmonic.md#用预解式保留曲率符号)保持 $R$ 图域。所以 $u,Hu=(f-u)/\epsilon$ 在 $V$ 内。还可直接取 $u\in\operatorname{Dom}Q$，因具有半径传播宽度 $l$ 的收缩在 $R^2$ 图范数上有 $O(1+l^2)$ 界。具体按宽度 $\max(l,1)$ 的半径段分解，输出每段只见相邻至多三段，将 $R^2$ 的上界换作输入的 $2R^2+O(1+l^2)$ 即得。故
$$
   \Re\langle Hu,Q f\rangle
          =\Re\langle Hu,Q u\rangle+\epsilon Q[Hu]
          \ge-\tfrac14\|u\|^2 .
$$
最后用[半径切开式 (4)](../copy/harmonic.md#半径截断的基本式)，其中乘子取 $R$ 在零及无穷的平滑、斜率至多一的截断，令两端撤去即可。

在 $t$ 上 $\epsilon,s$ 均固定。由 $f'=-g$，
$$
 \begin{aligned}
   -\tfrac12 X'(t)
      &=\Re\langle Hu,g\rangle\\
      &=\|Hu\|^2+\epsilon H[Hu]
                    +(1-s^2)\Re\langle Hu,Q f\rangle+s\mathcal R(u) .
 \end{aligned}
$$
此处 $L(Hu,Hu)$ 为实数，所以把 $f$ 换成 $u$ 计算最后一项没有误差。由 $\epsilon^{-1}>sd$ 及 $X=H[u]+\epsilon\|Hu\|^2$，
$$
   s\min\left(d,\frac{\mathcal R(u)}{H[u]}\right)
     \le -\tfrac12\frac{d}{dt}\log X(t)
             +\tfrac14(1-s^2)\frac{\|u\|^2}{X(t)} .                 \tag{10}
$$
这是逐时刻不等式，即使曲率为负亦成立。将 (10) 从 $T$ 积到 $2T$ 并除以 $T$，(9) 消去余项。由 $X(T)$ 的上界及 $X(2T)$ 的下界 (8)，
$$
     \limsup_{T\to\infty}\frac1T\int_T^{2T}
       \min\left(d,\frac{\mathcal R(u(t))}{H[u(t)]}\right)dt
                \le\beta+\frac{\beta\theta}d+\frac{2\delta}d .
$$
令 $\delta\downarrow0$ 即得 (3)。若 (2) 成立，必须 $\beta\ge d$，由[正振子的一枚边界迹](../copy/oscillator.md#结论)得全阶磁共形。
