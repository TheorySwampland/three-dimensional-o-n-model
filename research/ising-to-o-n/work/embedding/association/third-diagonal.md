# 单臂三荷读数的同点发散

三维最近邻零场铁磁 XY，普通自由立方盒的热力学极限，固定 $\beta_\chi\le\beta\le\beta_m$。沿用[多标记的驻留估计](residence-power.md)和[异根耗尽](three-shell.md)的记号。写
$$
             F(i,j)=a_{3o-i-j},\qquad d(v)=F(v,v),\qquad
             t(v)=A(v)/G(v).
$$
$F$ 是普通单臂的一荷系数，$o$ 是原点。此处无须另取二荷极限。

## 结论

固定 $1/2<\lambda<3/2$，令
$$
 M_j=\max_{0\le h\le j}2^{-\lambda(j-h)} r_h^{3/2}\sqrt{k(r_h)},
 \qquad r_j=2^j,\qquad
 \mathcal I=\{j\ge0:M_j=r_j^{3/2}\sqrt{k(r_j)}\}.
$$
给各纪录 $j\in\mathcal I$ 取 $V_j=\{r_j/8\le |v|\le r_j/4\}$，只须考虑 $r_j\ge16$。有
$$
 \boxed{\qquad
       \sum_{j\in\mathcal I}\ \sum_{v\in V_j}
                         \frac{d(v)}{t(v)}=\infty .
 \qquad}                                                            \tag{1}
$$
因此在全部格点上也有同一发散。每一项都不超过 $K(v)$，由[三荷与一荷二荷的乘积](three-loss.md#三荷与一荷二荷的乘积)。这里证明的是其中保留三荷读数的和也发散，并容许丢掉远离荷二正规尺度的指标。

由[二荷背景的一访三角式](second-residence.md#结论)，若 $b$ 满足该式，则 $2b(v) A(v)\ge d(v)$，故 (1) 也给出所有这类函数的逐点下确界与 $G$ 的乘积和发散。与[二荷背景的分端增益](second-minimum.md)中的共同下界相比，这里无须说明 $b$ 来自哪一类极限，代价是与 $G$ 而非与 $A$ 相乘。

## 反向移动一枚普通端

取 $h\in\mathcal I$，$r=r_h$，$v\in V_h$。小半径时可把 $V_h$ 改成 $\{r e_1\}$，以下估计放大固定常数仍成立。简记
$$
           g=g(r),\qquad a=\sqrt{k(r)} .
$$
由[正规壳比较 (3)](residence-power.md#结论)，$G(v)\asymp g\asymp X_r/r^3$，$A(v)\asymp a$，$K(v)\asymp a^2$。对任意 $|j|\ge r$ 令
$$
            W_v(j)=a_{2o+j-2v},\qquad U_v(j)=a_{2v+j-2o}.
$$
则
$$
                       W_v(j)\gtrsim a^2 .                            \tag{2}
$$
事实上，由[两份独立图上的 Ginibre 乘积界](../../infrared/charged.md#证明)用于 $j-x$ 和 $2o-2v$，除以 $G(x)^2$ 再送 $x$ 远，得
$$
                      W_v(j)U_v(j)\ge K(v)^2 .
$$
另一方面取两份流 $2v+j-2o-x$ 与 $v-o$，差向为 $v+j-o-x$。交换通向 $o$ 的迹，除以 $G(x)$ 后送远，得
$$
 \begin{aligned}
 G(v) U_v(j)
    &\le A(v) H_{vj}(o) + K(v) a_{v+j-o}\\
    &\le A(v)\big[G(v)A(j)+G(j)A(v)\big]
                                    + K(v)\big[G(v)+G(j)\big].
 \end{aligned}
$$
第二行用[同号三角](three-shell.md#不同根的一次损失)及复 Wick 上界。$G(j)\lesssim g$，$A(j)\lesssim a$，所以 $U_v(j)\lesssim a^2$，证得 (2)。这一比较也允许 $j$ 远大于 $r$。

## 从同点读数控制外壳

在背景 $2o-v-x$ 上取从 $o$ 到 $v$ 的开迹，再送 $x$ 远。极限核为
$$
     L_{jl}=\frac{a_{2o+j-v-l}}{A(v)},\qquad
     L_{ov}=\frac{d(v)}{A(v)},\qquad
     L_{oj}=\frac{F(v,j)}{A(v)},\qquad
     L_{jv}=\frac{W_v(j)}{A(v)} .
$$
对 $s\ge r$，取 $E_s=\{j:s\le |j|<2s\}$，写 $A_s=A(s e_1)$，只用整数 $s$。有
$$
  \boxed{\qquad
   \sum_{j\in E_s} F(v,j)
          \ \lesssim\ \frac{d(v)}{a}
                      \left[X_s+s^3\,\frac{A_s}a\,g\right] .
   \qquad}                                                         \tag{3}
$$
先由[背景配对 (4)](harmonic-chart.md#背景下的配对)在 $o-x$ 上添两对普通端 $o-v$ 及 $j-l$ 得
$$
          L_{jl}\le a_{o+j-l}+\frac{A(l)}{A(v)} a_{o+j-v}.
$$
故 $j\in E_s$ 时
$$
 \begin{aligned}
    \sum_{l\in E_s}L_{jl}
      &\le\sum_{l\in E_s}
         \left[G(j-l)+G(l)+\frac{A(l)}{A(v)}(G(j-v)+G(v))\right]\\
      &\lesssim X_s + s^3\,\frac{A_s}a\,g.
 \end{aligned}
$$
这里 $|v|\le r/4$，所以 $|j-v|\ge3r/4$。小半径的替代选取用 $G\le1$ 即可。由 (2) 有 $L_{jv}\gtrsim a$。在[两访 (3)](second-minimum.md#分端的一次及两次访问)中取权 $1/L_{jv}$，得
$$
       \left(\sum_{j\in E_s}F(v,j)\right)^2
                 \le 4 d(v)\sum_{j\in E_s}
                 \frac{F(v,j)}{L_{jv}}\sum_{l\in E_s}L_{jl}.
$$
这正给出 (3)。这里只需在任意固定壳上先写出一、二访的有限和，再依次送自由盒和远端。

## 把两枚负荷移向较早的纪录

对任意 $i,j,v$ 有
$$
             F(i,j) A(v)\le F(i,v) A(j)+F(j,v) A(i).                 \tag{4}
$$
取 $3o-i-j-x$ 与 $2o-v-x$ 两份流，在差向 $o+v-i-j$ 上反转从 $v$ 起的开迹，再送 $x$ 远即可。重合点仍保留标号。

以下证每个二进半径 $s=r_l$ 的估计。固定整数 $N\ge 1$，令 $\mathcal P(s,N)$ 是 $i\in E_s,\ |j|\ge |i|,\ N\le |j-i|\le2N$ 的有序对，置
$$
        T(s,N)=N^{-3}\sum_{(i,j)\in\mathcal P(s,N)} F(i,j).
$$
取 $h$ 为不超过 $l$ 的最后一个 $\mathcal I$ 指标，$r=r_h$。则
$$
 \boxed{\quad
    T(s,N)\lesssim (r/s)^{\lambda-1/2}
                            \sum_{v\in V_h}\frac{d(v)}{t(v)} ,
       \qquad
         \lim_{N\to\infty} T(s,N)=0\quad(s\text{ 固定}).
       \quad}                                                      \tag{5}
$$

先固定 $v\in V_h$。若 $N\le4s$，两点均在 $s\le|\cdot|\le10s$。固定一端后另一端至多有 $C N^3$ 种选择。由 (4) 与各点 $A\le A_s$，再用 (3) 在至多四个连续壳上估计，
$$
               T(s,N)\lesssim
                  \frac{d(v)}{a^2}
                      \left[A_s X_s +s^3 A_s^2\,g/a\right] .         \tag{6}
$$
若 $N>4s$，第二点在 $N/2\le|j|\le3N$。设 $A' = A_{\lfloor N/2\rfloor}$。在 (4) 第一项对 $i$ 用 (3)，第二项对 $j$ 用 (3)，得
$$
       T(s,N)\lesssim\frac{d(v)}{a^2}
          \left[A'\left(X_s+s^3 A_s\,g/a\right)
                   +(s/N)^3 A_s\left(X_N+N^3 A'\,g/a\right)\right].
$$
因 $A'\le A_s$，$X_N\lesssim (N/s)^2 X_s$，仍得 (6)。固定 $s$ 时 $A'\to0$，且 $(s/N)^3 X_N\to0$，故此式同时证明 (5) 的极限。

由 $h$ 的选取，$M_l=(r/s)^\lambda M_h$，因此[一访界 (1)](residence-power.md#结论)给
$$
      \frac{A_s}{a}\lesssim (r/s)^{3/2+\lambda},\qquad
      \frac{X_s}{r^3g}\lesssim(s/r)^2 .
$$
将 (6) 右侧除以 $r^3 d(v)g/a$，剩下的两项分别至多是 $C(r/s)^{\lambda-1/2}$ 和 $C(r/s)^{2\lambda}$。对 $v\in V_h$ 平均得到 (5)，因为 $|V_h|\asymp r^3$，$t(v)\asymp a/g$。这一步正是取 $\lambda>1/2$ 的原因。

## 求和

若 (1) 左侧有限，则 (5) 对全部二进 $s$ 有与 $N$ 无关的可和上界。确实先按其最后纪录 $r$ 分组，每组只用一次几何求和。故 $\sum_{s=2^l,\ l\ge0} T(s,N)\to0$。$i=o$ 的额外项平均也趋零，因为 $F(o,j)=A(j)$。由 $F$ 对称，得到
$$
                     N^{-3}\sum_{N\le|i-j|\le2N} F(i,j)\to0 .
$$
这违反[异根耗尽 (1)](three-shell.md#不同根的一次损失)在 $N\le|u|\le2N$ 上给出的 $\sum_i F(i,i+u)\ge c_\beta>0$。故 (1) 成立。
