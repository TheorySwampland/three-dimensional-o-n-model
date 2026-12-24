# 一枚混合二荷的下界和任意分量的首入带代价

**研究推导，待复核。** 先在任意有限零场铁磁球面图上取 $N\ge2$，各顶点平方半径表任意。置 $z=s^1+\mathrm i s^2$，端窗都含实际半径，用非负窗。记
$$
   V(u,v)=\langle z_u\bar z_v\rangle,\qquad
   H_f(u,v)=\langle z_u z_v\bar z_f^2\rangle,\qquad
   M(f,v)=\langle |z_f|^2|z_v|^2\rangle .
$$

## 有限图

有
$$
   \boxed{\quad
   \begin{aligned}
       V(v,f)^4 &\le H_f(v,v)M(f,v),\\
       V(u,f)V(v,f)^3
            &\le 4H_f(u,v)M(f,v)
             \le 8H_f(u,v)V(f,f)V(v,v).
   \end{aligned}
   \quad}                                                          \tag{1}
$$
第一式可从[两份独立圆周图的余弦比较](../../infrared/charged.md#证明)得到。固定所有点的平面振幅，角度是零场 XY。记 $C(P)$ 为该图整数荷 $P$ 的角度矩。对任意两个偶极 $P,Q$，
$$
                   C(P)^2 C(Q)^2\le C(P+Q) C(P-Q).
$$
确实在两份独立图上，对 $\cos(P\cdot(\theta+\theta'))$ 和 $\cos(Q\cdot(\theta-\theta'))$ 用 Ginibre 即得。取 $P=x-y,\ Q=x'-y'$，各端依次乘 $v_x,f_y,v_{x'},f_{y'}$ 及相应振幅。开平方后求和，用 Cauchy，便得给定振幅时
$$
                     V(v,f)^2\le\sqrt{H_f(v,v)M(f,v)} .
$$
再对振幅用 Jensen 和 Cauchy 得第一式。完全相同的证明给任意非负系数的有限平面荷单项式之和 $P$ 以 $|\langle P\rangle|^4\le\langle P^2\rangle\langle |P|^2\rangle$。此处允许单项式还带依赖全体振幅的有界非负函数。

第二式用[常数一根式交换](../reconnect/exchange.md#结论)。在两张表 $z_u\bar z_f$ 和 $z_v^2\bar z_f^2$ 各抽出一枚共同的 $\bar z_f$。给第一张表的 $z_u$ 交换，只有两枚 $z_v$ 可选，故
$$
            V(u,f)H_f(v,v)\le 4V(v,f)H_f(u,v).
$$
乘上第一式便得。末步 $M(f,v)\le2V(f,f)V(v,v)$ 由 Cauchy 及各单窗的四阶上界。全程不要求振幅律正关联。若初始模型还有一个零场平面角图的分解，则第一式只须给定该平面振幅后为非负耦合 XY。

## 到首入时刻的额外费用

沿用[首入带 (2)](entry.md#结论)的记号及假设，在 $N\ge5$ 时可将该式第二项改为
$$
                 \boxed{\qquad (s/R)^{2/3-\eta},\qquad
                                   0<\eta<2/3 .\qquad}             \tag{2}
$$
在 $N=3,4$ 仍用该处的 $s/R$。给定任一前缀，在当前图设
$$
       a=\frac{V(u,f)}{V(u,v)},\qquad
       \rho=aV(v,f),\quad
       b=\frac{H_f(u,v)}{V(u,v)},\quad
                           \sigma=V(f,f).
$$
于是 (1) 给出
$$
                        \rho^3\le 8 a^2 b\,\sigma V(v,v).
$$
取 $A_1=\langle X_u X_v X_f^2\rangle/V(u,v)$，$X=\sqrt2s^1$。若 $A_1\le2$，由[反向估计 (1)](return.md#有限图的一次反向估计)有 $\sigma\lesssim1+\rho$。故给定小常数 $\delta>0$，只要 $\rho>\delta$ 且 $A_1\le2$，必有
$$
                    a^{2/3} b^{1/3} V(v,v)^{1/3}\gtrsim_\delta1 .
$$
对任一停止规则，[换端和两端接入](entry.md#转到同轴两腿)给
$$
          \mathbb E_{\mathbb P}\mathbf1_\tau a\lesssim\sqrt{s/R},
      \qquad
          \mathbb E_{\mathbb P}\mathbf1_\tau b\lesssim s/R .
$$
第二项亦可直接把 $\langle z_u z_v\bar z_f^2\rangle$ 的两条路拼到原前缀，去掉停止要求后至多为 $H_f(w,v)/V(w,v)$。故 Hölder 给 $\mathbb E_{\mathbb P}[\mathbf1_\tau a^{2/3} b^{1/3}]\lesssim(s/R)^{2/3}$。在 $V(v,v)\le(R/s)^{3\eta}$ 时用 Markov，在其余部分用[当前图的终点矩](entry.md#更高分量数)任意固定阶，得到 (2)。对 $A_1>2$ 及 $\rho\le\delta$ 的项沿用该页的证明。

在这一估计中，若能把 (1) 第二式的左侧改成 $V(u,f)^2V(v,f)^2$，而右侧的 $M(f,v)$ 换成 $\langle z_u\bar z_v|z_f|^2\rangle$，则 $b$ 会直接控制 $\rho^2/(1+\rho)$。这个对称形式在给定平面振幅时可同样从两份圆周图导出。在放开振幅时，所需的是两个不同角度响应的乘积下界，不能再用同一个随机量的 Jensen。本页没有给出这一强形式的一般分量证明。
