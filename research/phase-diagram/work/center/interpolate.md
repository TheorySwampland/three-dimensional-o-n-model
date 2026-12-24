# 在各平面的半径律之间取输运中点

**研究推导，待复核。** 对[同一张棋盘](board.md)的条件增压，可以另造一份半径律，使每个平面都保留在各自倾斜律上读到的增压。须把偏移放大到足以支付换半径的误差。以下在零磁化点给出一个允许的放大率。此法直接用于常表，不必作棋盘反射，也不需要比较两个频率或预测盒中的角流。

取三维最近邻铁磁单位球面，固定 $N\ge5$、$\beta>0$，设 $M_\beta(h)\le C h^\alpha$，$0<h\le1$，$\theta=\alpha/(1+\alpha)$。令 $m=\lfloor N/2\rfloor$，$g$ 为[一个平面的体化学势增压](../../../ising-to-o-n/work/continuity/density-energy.md)，$f(t)=2g(t)/t^2$。

## 结论

任取 $p>1$、$0<b<6\theta/11$。小 $t>0$ 时取整数 $j$ 使 $t^b\le 2^j p t<2t^b$。则
$$
          \boxed{\qquad
          f(t)\le\frac p m f(2^j p t)
                        +C_{p,N,\beta}t^{12\theta/11-2b} .
          \qquad}                                                    \tag{1}
$$
常数还可依赖磁化幂界。因而任给
$$
              0<\nu<\frac{\log m}{\log(11/(6\theta))}
$$
有
$$
             f(t)\le C_\nu (\log(2/t))^{-\nu}\quad(0<t\le1).
$$
事实上在上述范围内可取 $b'<b$ 及 $p$ 满足 $m(b')^\nu>p$。以 $s=\log(1/t)$ 计，右端新参数对应的对数为 $b s+O(1)\ge b's$。在 (1) 乘上 $s^\nu$ 后作几何和即可。

用[稀疏揭示的磁化幂界](thinning.md)，每个 $\theta<1/83$ 均可取。所以**每个 $N\ge306$ 在任一 $m_*(\beta)=0$ 的温度，普通自由居中立方体沿全部整数半边长在固定原点局部收敛到唯一平移不变 Gibbs 态**。长宽比有界的居中长方体也成立。确实 $11\cdot83/6<153$，故能取 $\nu>1$。按[由增压回到端部](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)与[半步采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md)即得。这里仍未解决较小分量数和任意 Gibbs 态。

## 半径表

先在偶周期长方体上工作，体积 $V$。用[平方根记录](root.md)的 $y$，即 $y_{ik}=\sqrt{r_{ik}}$，$r_{ik}$ 是点 $i$ 在第 $k$ 个平面的半径。奇数 $N$ 还记录剩余的一根轴 $Z_i$，有符号。以 $\mu$ 表示整张表的零场律，$\sigma$ 表示独立球面先验给出的记录律。对一个平面定义
$$
         J_{i l}(x)=\beta x_{ik}^2 x_{lk}^2,\qquad
         F(J)=\log Z_{\rm XY}(J),\qquad
         G_k(x)=F(J(x)).
$$
这里 $il$ 是无向最近邻边，保留平面编号时也写 $J_k$。$F$ 不带任何化学偏移。令
$$
       G(x)=\sum_{k=1}^m G_k(x)+
          \mathbf1_{\{N\text{ 奇}\}}\sum_{i\sim l}\beta Z_i Z_l ,
                  \qquad d\mu=e^{G}d\sigma/\sigma e^G .
$$
条件角独立。每个平面的时间边作同一常偏移 $-\mathrm i v$ 时，该平面条件对数配分的增量记为 $a_k(x,v)$。用[条件 XY 的无向图比较](board.md#两种条件增压)，
$$
     0\le a_k(x,v)\le C V v^2\quad(0<v\le1),\qquad
                  a_k(x,2v)\ge4a_k(x,v).
$$
记 $P(t)=V^{-1}\log\mu e^{a_k(y,t)}$，与 $k$ 无关，并定义
$$
              d\lambda_k=e^{a_k(y,t)-VP(t)}d\mu .
$$
于是 $D(\lambda_k\Vert\mu)\le CVt^2$。由[平方根记录 (2)](root.md#结论)，各边都趋于无穷时
$$
         \limsup V^{-1} W_2^2(\lambda_k,\mu)
                     \le C t^{2\theta}.                              \tag{2}
$$

## 从同一张零场表估计温度余项

以下 $y$ 的律总为 $\mu$，记 $J=J_k(y)$。对非负表 $J'$ 置
$$
      B_J(J')=F(J')-F(J)-\nabla F(J)\cdot(J'-J)\ge0 .
$$
对任何固定 $0<s<1/2$，
$$
    \limsup V^{-1}\mathbb E[B_J((1+s)J)+B_J((1-s)J)]\le C s^{6/5}.
                                                                        \tag{3}
$$
确实给定 $y$，每项是该平面边能中心化后的对数矩母函数。补齐其余平面只会增加它，剩余 $Z$ 轴是条件常数。再用 Jensen 得到全图总键能中心化后的对数矩母函数。全压强体极限可微，导数在紧温区有[温度指数 $1/5$](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)；有限图导数由凸性收敛。代入即得 (3)。

若任意 $\widetilde J$ 逐边在 $(1-s)J$ 与 $(1+s)J$ 之间，$s<1/4$，先把正负增量分开，用凸性各取两倍。对各个符号，余项随该符号下偏离 $J$ 的每一分量不减。这由 XY 的 Ginibre 二点增边单调性直接对 $B_J$ 求导。因此
$$
       B_J(\widetilde J)
          \le [B_J((1+2s)J)+B_J((1-2s)J)]/2 .                       \tag{4}
$$
另外 $|B_J(J')-B_J(J'')|\le2\sum_e |J'_e-J''_e|$。

给 $y$ 添有限张表 $x^1,\ldots,x^d$，任意联合分布，假设
$$
       \limsup V^{-1}\mathbb E\sum_{a,i}|x_i^a-y_i|^2
                       \le C t^{2\theta}.
$$
这里 $d$ 固定，距离先用欧氏距离。以下每一类表 $K$ 都有
$$
     \boxed{\qquad\limsup V^{-1}\mathbb E B_J(K)
                                  \le C t^{12\theta/11}.\qquad}       \tag{5}
$$

* $K=J_k(x^a)$。
* 设在各点该平面 $w_{ik}\ge c x_{ik}$，$x,w$ 为所添的两张表，$c>0$ 固定。允许 $K=J_k(x)^q J_k(w)^{1-q}$，逐边幂，$q>1$ 固定。共同为零处置零。

验证时，第二类表可写成 $\beta v_i^2 v_l^2$，$v_i=x_{ik}^q w_{ik}^{1-q}$。在正锥 $w\ge c x$ 内此函数为 Lipschitz，故两种情况都有
$\sum_i\mathbb E|v_i-y_{ik}|^2\le C V t^{2\theta}$，按上极限理解。取 $s=t^{10\theta/11}$，先将各 $v_i$ 夹到 $[(1-s)y_{ik},(1+s)y_{ik}]$，所得表可用 (3)、(4)，把 $s$ 换成 $C s$。被夹过的位置有
$$
     |v_i^2-y_{ik}^2|\le C s^{-1}|v_i-y_{ik}|^2 .
$$
各 $v_i$ 一致有界，故由余项的 Lipschitz 界，夹前夹后每体积差至多 $C t^{2\theta}/s$。这与 $s^{6/5}$ 同阶，给出 (5)。

## 中点及其熵

单点记录的空间是下列紧光滑超曲面的非负部分，$Z$ 不受符号限制，
$$
       \mathcal M=\{H=1\},\qquad H(y)=\sum_{k=1}^m y_k^4
                       +\mathbf1_{\{N\text{ 奇}\}} Z^2 .
$$
取诱导的 Riemann 度量。$\mathcal M$ 是凸体边界，故由 Gauss 方程 Ricci 非负，乘积上也如此。单点弧距与欧氏弦长在紧光滑曲面上一致可比，故整张表的乘积距离也如此。$\sigma$ 相对于体积的单点密度在正部分为
$$
                C_N\frac{\prod_{k=1}^m y_k^3}{|\nabla H(y)|}.
$$
这是把每一平面的极面积元 $r\,dr\,d\vartheta$ 改成 $2y^3\,dy\,d\vartheta$，并用球面上的 $\delta(|s|^2-1)$ 积分得到的。

两个内部点之间的最短测地线全在正部分。将各 $y_k$ 取绝对值不改变长度，所以折回的曲线仍须是光滑的最短测地线。若触及某个 $y_k=0$，该分量的速度也为零，由反射对称及测地线解唯一，整段留在该面，矛盾。沿弧长参数有
$$
           \ddot y=-\frac{\nabla^2 H(\dot y,\dot y)}{|\nabla H|^2}
                          \nabla H .
$$
故每个 $y_k$ 都是凹函数。在曲面上 $\log|\nabla H|$ 的二阶导数有界，所以先验的负对数密度沿这些测地线的二阶导数有统一下界，乘积情形按速度平方和计算。

现在任给两张与 $\mu$ 的二次输运距离满足 (2) 且相对熵有限的表律 $\rho_0,\rho_1$。按乘积弧距作最优二次输运，取两端 $x^0,x^1$ 和位移插值中点 $w$，其律记为 $\chi$。由 [Cordero-Erausquin、McCann 与 Schmuckenschläger 的定理 5.1](https://www.numdam.org/article/AFST_2006_6_15_4_613_0.pdf#page=20)，相对于 Riemann 体积的熵沿最优输运凸。这里只在完整光滑曲面上用体积版本，先验密度的边界奇性单独用上面的点态估计。每个端点相对于体积的熵有限，因为 $\mu$ 对体积有界。由此
$$
 \begin{aligned}
       D(\chi\Vert\sigma)
          &\le\tfrac12\sum_{a=0,1}D(\rho_a\Vert\sigma)
                        +C\,\mathbb E d(x^0,x^1)^2,\\
        w_{ik}&\ge\tfrac12(x^0_{ik}+x^1_{ik})\qquad(k\le m).
 \end{aligned}                                                        \tag{6}
$$
这里 $d$ 是乘积弧距。三角不等式给 $\limsup V^{-1}\mathbb E d(x^0,x^1)^2\le C t^{2\theta}$，$\chi$ 自己也满足 (2)。

要把第一行的先验换成 $\mu$，多出
$$
           \mathbb E\left[\tfrac12 G(x^0)+\tfrac12 G(x^1)-G(w)\right].
$$
将一个 $y\sim\mu$ 按与 $x^0$ 的最优耦合补上，于是这三张表与 $y$ 一起满足 (5) 前的假设。对每个 $G_k$ 在 $J_k(y)$ 处减掉同一个切平面。两个端点余项用 (5)，中点余项非负可删。切平面剩下的量至多 $C d(x^0,x^1)^2$，因为 $|\nabla_e F|\le1$，$J_k$ 只含相邻点的光滑有界函数，沿单点测地线的加速度受速度平方控制，且图有界度。剩余轴的实作用也直接用该二阶估计。故
$$
       \limsup V^{-1}
              [D(\chi\Vert\mu)-\tfrac12\textstyle\sum_a
                                    D(\rho_a\Vert\mu)]
                     \le C t^{12\theta/11}.
$$

把 $\lambda_1,\lambda_2$ 先取中点，与 $\lambda_3$ 再取中点，依次作到 $\lambda_m$。每步可给定已有中点以条件核补齐先前的端点。因此最终有共同一份 $w$，其律仍记作 $\chi$，及各自的 $x^k\sim\lambda_k$，使
$$
 \boxed{\quad
       w_{ik}\ge 2^{1-m} x^k_{ik},\qquad
        \limsup V^{-1}D(\chi\Vert\mu)\le C t^{12\theta/11}.
       \quad}                                                        \tag{7}
$$
并且 $w$ 和 全部 $x^k$ 可同时与一份 $y\sim\mu$ 满足 (5) 前的条件。中点的一侧半径下界使下一步使用任意大的固定 Hölder 指数时不必取小半径的负矩。

## 各平面各用一份原律

固定 $k$，简记 $I=J_k(x^k),\ K=J_k(w)$，$q=p/(p-1)$，$B=I^q K^{1-q}$。在 XY 的非负守恒箭头展开中，每个表的权是各边强度幂乘相同的因子，偏移按净箭数读出。故 Hölder 直接给
$$
 a_k(x^k,v)\le
     \frac1p a_k(w,pv)
          +\frac1p F(K)+\frac1q F(B)-F(I).
$$
对最后三项同在 $J=J_k(y)$ 处减切平面。用 (5)、(7)，仅需再估计切平面留下的项。因 $I/K$ 有固定上界，
$$
       0\le K/p+B/q-I
                  \le C_{p,m}(\sqrt I-\sqrt K)^2
$$
逐边成立。右式除以 $K$ 后是有界区间上的二阶估计，在 $I/K=1$ 处两边同为零且一阶导数也为零。各边的 $\sqrt I,\sqrt K$ 是端点记录的 Lipschitz 函数。因此
$$
      \limsup V^{-1}\left[
              \lambda_k a_k(\cdot,v)-p^{-1}\chi a_k(\cdot,pv)
                      \right]\le C t^{12\theta/11}.                 \tag{8}
$$

取 $v=2^j t$，$u=pv$。由条件增压每次倍乘至少放大四倍，以及 $\lambda_k a_k(\cdot,t)\ge V P(t)$，可将 (8) 左端第一项换成 $4^j V P(t)$。对全部平面求和。因为
$$
 \log\mu\exp\left(\sum_k a_k(y,u)\right)
        \ge \chi\sum_k a_k(\cdot,u)-D(\chi\Vert\mu),
$$
先送时间长再送横截面边长，由[正交平面荷合并](../../../ising-to-o-n/work/continuity/charge-sum.md#定理)，左边除以体积趋于同一个单平面的 $g(u)$，$P(t)\to g(t)$。所以
$$
                 m4^j g(t)\le p^{-1} g(u)+C t^{12\theta/11}.
$$
除以 $m4^j t^2/2$，利用 $u\ge t^b$，得到 (1)。

此处的误差来自两个读数，一是两套小偏移半径律和零场半径律间的二次输运费用，二是沿这种输运换角耦合表所需的温度余项。后者只在同一份真实零场半径律上使用了均匀温度偏移估计。
## 使用较新的磁化幂界

[记录熵与小场磁化](../anisotropy/modulus.md)给出了所有 $N\ge3$ 的 $\alpha<1/29$，即任意 $\theta<1/30$。直接用 (1) 即可将普通自由盒固定中心的范围推到 $N\ge112$。稍保留温度余项中的磁化因子还可取 **$N\ge110$**。

具体地，在[全能量温度估计](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#三温度方向)的同一积分中，取
$$
  h=|\beta'-\beta|^{6/(5+3\alpha)} .
$$
该文的正场温度导数给
$$
    \sqrt{M_{\beta'}(h)}\le
       \sqrt{M_{\beta}(h)}+C h^{-5/6}|\beta'-\beta|\le C h^{\alpha/2}.
$$
故两个温度分别把场撤至零的能量误差都至多 $C h^{1/6+\alpha/2}$。正场的变温误差至多 $C|\beta'-\beta| h^{-2/3}$。所以在当前 $\beta$ 处，零场每点键能关于温度的 Hölder 指数可取
$$
       r=\frac{1+3\alpha}{5+3\alpha}.
$$
这里未要求附近的其它温度也零磁化。

于是 (3) 的 $6/5$ 可换成 $1+r$，在 (5) 取 $s=t^{2\theta/(2+r)}$，其余证明中的 $12\theta/11$ 一并换为 $2\theta(1+r)/(2+r)$，允许
$$
               b<\theta\frac{1+r}{2+r}.
$$
右端在 $\alpha\uparrow1/29$ 时趋于 $3/164>1/55$。故 $m\ge55$ 时仍可选 $p>1$ 使 $mb>p$，得 $\nu>1$。
