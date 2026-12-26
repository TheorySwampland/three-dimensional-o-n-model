# 局部 Lorentz 变换与小振幅周期剖面

**条件定理，研究推导待复核。** 延续[两列截断](ramp.md)。这里给出一种绕开 [Huang 第二版第 28 至 31 章](https://hexagonmath.org/pdf/2612.02399v2)中一般光锥切口网格比较的充分条件。用到的是尺度不变平均后的单个重整化熵读数。关键条件包括在一族斜率有界、折点数任意的剖面上有共同界。还没有对 XY 格点熵验证这些条件。

## 假设和结论

角变量在 $S^1$ 上，记 $\operatorname{Lip} y$ 为弧长 Lipschitz 常数。$y=\log l$，$l$ 为逆半径剖面。取 $0<\kappa<1/10$。剖面只须是有限分段实解析函数，每一段解析到相应闭区间的一个邻域，并要求连续。取 $\operatorname{Lip} y\le 4\kappa$ 的全体这种剖面。在[两列截断的两条假设](ramp.md#假设)之外，要求

* $F$ 对旋转不变。对充分接近恒等的保向圆周 Möbius 变换 $g$，若两份剖面都在范围内，则 $F(y^g)=F(y)$，其中
  $$
           y^g(g\theta)=y(\theta)+\log g'(\theta).
  $$
  这是光锥光线的 Lorentz 作用。若 $(1,n(\theta))$ 变到 $\lambda(\theta)(1,n(g\theta))$，沿角度微分，取 Minkowski 平方得 $\lambda g'=1$。
* 在每个固定剖面处，对 $\|u-y\|_\infty+\operatorname{Lip}(u-y)\to0$ 有 $F(u)\to F(y)$。不同剖面不需共同连续模。

则
$$
 \boxed{\qquad
     \liminf_{m\to\infty}\
       \inf_{\substack{w(\theta+2\pi/m)=w(\theta)\\
                       \operatorname{Lip} w\le\kappa}}
                           F(w)\ \ge\ F(0).
               \qquad}                                             \tag{1}
$$
这里 $w$ 的振幅至多 $O(1/m)$，斜率不要求趋零。结论不能直接从所假设的连续性得到。

证明分三步。一个固定负差会给出任意小区间上一项负增量。在该区间用 Lorentz 作用扩展角长度，同一增量所需的斜率随之降低。向任意固定剖面反复加入这样的改动，令斜率的均方只增加二次量而读数下降一次量。

## 从完整周期取一段

反设沿一列 $m$ 有 $F(w_m)\le F(0)-\delta$，$\delta>0$。减去最小值再旋转，使 $w_m(0)=\min w_m=0$。固定任意充分大正整数 $n$。可沿原列取支在 $[-\pi/n,\pi/n]$ 内的非负剖面 $p_m$，满足
$$
    \operatorname{Lip}p_m\le\kappa,\quad
    \|p_m\|_\infty\le 2\pi\kappa/m,\qquad
                  F(p_m)-F(0)\le-\frac{\delta}{3n}.               \tag{2}
$$

以整周期为单位，按 $\lfloor jm/n\rfloor$，$0\le j\le n$，把圆分成 $n$ 组。取固定 $J>8C/\delta$，从每组开头移去 $q_m=\lfloor m/(4nJ)\rfloor$ 个整周期。以 $v$ 表移去的部分，外部取零。把 $v$ 同时平移 $2iq_m$ 个周期，$0\le i<J$，得 $v_i$。它们两两有固定正距，且在各自的区间内都等于原 $w_m$。每一次移去都保留斜率界，故[线性高度界 (1)](ramp.md)和旋转不变性给
$$
 J\big(F(w_m-v)-F(w_m)\big)
        = F\left(w_m-\sum_i v_i\right)-F(w_m)+o(1)\le 2C+o(1).
$$
具体地，按次序相减，已移去的总和与新移去的部分仍有正距且高度皆为 $O(1/m)$，在已扣除两者的背景上用该界。固定 $J,n$ 后所有误差才取极限。

于是 $w_m-v$ 的读数至多 $F(0)-\delta/2$。它由 $n$ 个有正间隔的部分组成，每份宽度至多 $2\pi/n$。再按次序添加，用同一个估计，读数增量与各部分单独的增量之和相差 $o(1)$。选一份并旋转即得 (2)。

## 只传递小振幅增量

设 $z,z'$ 为两个固定剖面，在闭区间 $I$ 的邻域相同。对支在 $I$ 中的非负 $p_m$，若 $\|p_m\|_\infty\to0$，则
$$
        F(z+p_m)-F(z)=F(z'+p_m)-F(z')+o(1)                        \tag{3}
$$
只要两份背景的斜率至多 $\kappa$，改动的斜率至多 $2\kappa$。确实，取公共下界 $z\wedge z'$ 作第三个固定背景，分别对两次比较用[固定远端 (3)](ramp.md)，把 $p_m$ 换成其高度乘一份固定的分段线性截断函数，右侧由固定背景上的连续性趋零。比较时对背景差无需另加斜率界，涉及的和在改动之外分别是原有背景，在改动之内是同一局部变化。

固定扩展倍数 $A\ge32$，目标中心 $\theta_i$ 及 $|u|\le\kappa/4$。取保向圆周 Möbius 变换 $g_s$，$0\le s\le1$，满足
$$
   g_s(0)=\theta_i,\qquad g_s'(0)=A^s,\qquad
   \frac{(\log g_s')'(0)}{g_s'(0)}=su .
$$
例如在圆周射影坐标中取
$$
 \tan\frac{g_s(\theta)-\theta_i}{2}
    =\frac{A^s\tan(\theta/2)}{1-A^s su\tan(\theta/2)} .
$$
记 $g=g_1$。只要 $n$ 足够大，$|\theta|\le 2\pi/n$ 时各 $g'_s$ 在 $[A^s/2,2A^s]$ 中，且 $\log g_s'\circ g_s^{-1}$ 在相应像区间上的斜率至多 $\kappa/3$。门槛对允许的 $u,\theta_i$ 一致。

若一个固定背景 $z$ 的斜率至多 $\kappa$，在 $g([-\pi/n,\pi/n])$ 的邻域中等于 $\log g'\circ g^{-1}$ 加常数，则
$$
     F(z+p_m\circ g^{-1})-F(z)=F(p_m)-F(0)+o(1).                 \tag{4}
$$
事实上只在 $g_s([-\pi/n,\pi/n])$ 的稍大邻域保留上述局部背景，剩余圆弧线性连接两个端值，斜率仍可取至多 $\kappa/3$。取从零到一的有限剖分，使相邻 $g_{s'} g_s^{-1}$ 足够近恒等，把斜率 $\kappa/3$ 的背景送入斜率 $\kappa$ 的范围。每一步先用变换不变性，再用 (3) 换回下一份延拓，局部常数由整体平移消去。初始 $g_0$ 是旋转，最终用 (3) 换成 $z$。改动始终有斜率至多 $2\kappa$，有限步只需在固定 $n$ 后送 $m$ 趋于无穷。故 (4) 不要求有读数定义在一次大推进所得的整幅剖面上。

## 反复改变剖面

用归一化弧长测度记 $E(y)=\int |y'|^2$。若一个固定剖面满足
$$
        \operatorname{Lip}y\le\kappa/2,\qquad E(y)\le\kappa^2/64 ,
$$
则可得到同类有限分段剖面 $y_*$，其中
$$
   \operatorname{Lip}y_*\le\kappa/2,\quad
   E(y_*)\le E(y)+6\kappa^2/A^2,\quad
   F(y_*)\le F(y)-c\delta/A                                      \tag{5}
$$
且 $c>0$ 是数值常数。

去掉原来各分段的端点后，$|y'|<\kappa/4$ 的开集占至少 $3/4$。取其中有限个不交闭区间，总占比至少 $1/2$。对每个充分大的 $n$，能在这些区间中放入至少 $c_0 n/A$ 个互不相交、角宽 $16\pi A/n$ 的闭区间。用其中心 $\theta_i$、$u=y'(\theta_i)$ 作上一节的 $g_i$，下标现表示区间。置
$$
        Y_i=y(\theta_i)-\log A+\log g_i'\circ g_i^{-1}.
$$
由构造 $Y_i$ 与 $y$ 在中心有相同的值和导数。在该区间内用二阶导数界，
$$
        \|Y_i-y\|_\infty=O_{A,y}(n^{-2}),\qquad
        \|(Y_i-y)'\|_\infty=O_{A,y}(n^{-1}).
$$
在区间中央一半令 $\bar y_n=Y_i$，区间外保持 $y$，两端用线性权重插值。因而 $\bar y_n\to y$ 在所假设的 Lipschitz 范数中成立，各修改区间内斜率至多 $\kappa/3$，且 $g_i([-\pi/n,\pi/n])$ 在中央一半的内部。固定充分大的 $n$，使
$$
     F(\bar y_n)\le F(y)+c_0\delta/(12A),\qquad
     E(\bar y_n)\le E(y)+\kappa^2/A^2 .
$$
这里只在**加入振荡以前**要求对一个既定背景的连续性。

取 (2) 的同一份 $p_m$，令 $w=\sum_i p_m\circ g_i^{-1}$。各项非负且支撑互离，故强次可加性与 (4) 给
$$
 \begin{aligned}
     F(\bar y_n+w)-F(\bar y_n)
      &\le\sum_i\big[F(\bar y_n+p_m\circ g_i^{-1})-F(\bar y_n)\big]\\
      &\le -c_0\delta/(3A)+o(1).
 \end{aligned}
$$
同时 $\operatorname{Lip}w\le2\kappa/A$，$\|w\|_\infty\to0$，故 $\int\bar y_n'w'\to0$。例如对固定分段的导数作分部积分。取充分大的 $m$，$y_*=\bar y_n+w$ 给 (5)，可用 $c=c_0/8$。

从 $y=0$ 开始，(5) 至少可作 $\lfloor A^2/512\rfloor$ 步。每步用新背景取新的 $n,m$ 即可。读数总降幅至少为 $c\delta\lfloor A^2/512\rfloor/A$，对足够大的 $A$ 超出 $2C$，矛盾。得到 (1)。

以上只证不会有保持固定负幅度的周期剖面。应用于排序时恰需这个方向的估计，不要求任意快速振荡有同一极限。
