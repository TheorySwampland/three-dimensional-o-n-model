# 固定真实半径后的被动权

研究推导，待复核。取[双实场的次数模型](dual.md)，场为 $fX+fZ$，$f=h/\sqrt2$，$d=N-2\ge1$。在每个 $i$ 有活动平面的平方半径 $a_i$，余下 $d$ 个坐标的平方和为 $1-a_i$。用 $\lambda$ 表示**真实自旋**给出的整张 $a$ 表的边缘律。下文先只固定 $a$，没有固定各个被动坐标。

## 固定半径的次数过程

写 $C(t)=2tI+J$。取[按轴的细表](wick.md) $\mathbf n$，$n_l$ 是各轴在 $l$ 处的总次数，$b_l=n_l^1$。协方差为 $C(t)$ 的独立高斯轴中，第一轴的均值是 $f$，其它轴的均值是零。写 $Z_\alpha(n^\alpha)$ 为相应的高斯次数权。给定 $a$ 后细表的概率正比于
$$
       \prod_l\left[(1-a_l)^{n_l}
               \frac{\prod_{\alpha=1}^d(1/2)_{n_l^\alpha}}
                         {(d/2)_{n_l}}\right]
                      \prod_{\alpha=1}^d Z_\alpha(n^\alpha).
$$
这由[高斯分割](diagonal.md#同一张表的两个读数)在固定长度时直接展开。以下用 $\mu_t^a$ 表示把这份分布投到总次数表 $n$ 后的律，$+j$ 表示总次数在 $j$ 处增一。固定 $t_0>3\beta$，令
$$
 \begin{aligned}
   s_i(t,\mathbf n)&=\frac{\mathbb E_G[g_i P_b]}{Z_1(b)},&
   y_i(t,\mathbf n)&=\frac{\mathbb E_G[\partial_i P_b]}{Z_1(b)},\\
   W_i(t,n)&=\mathbb E\!\left[f+\sum_l C_{il}(t_0)y_l(t,\mathbf n)\mid n\right],&
   \bar W_i(a)&=f+\sum_l C_{il}(t_0)\mathbb E[Z_l\mid a] .
 \end{aligned}
$$
右下角 $Z_l$ 是自旋第一根被动轴。上式从细表对总表的条件期望不读 $a$，因为权中含 $a$ 的因子只读 $n$。令 $\widehat s_i(t,n)=\mathbb E[s_i(t,\mathbf n)\mid n]$。则
$$
         \mu_t^a W_i=\bar W_i(a),\qquad
         W_i\le \widehat s_i\le (t/t_0)W_i \quad(t\ge t_0).
                                                                    \tag{1}
$$
事实上求和全部次数恢复被动块的指数配分。偏移第一高斯轴在 $l$ 的均值，微分后给 $\mu_t^a(\mathbb E[y_l\mid n])=\mathbb E[Z_l\mid a]$。比较由 $s_i=f+\sum_l C_{il}(t)y_l$ 及 $y_l\ge0$ 得到。

令 $\nu_{i,t}^a=W_i\mu_t^a/\bar W_i$。有精确表示
$$
  \boxed{\quad
   \bar W_i D(\nu_{i,t_0}^a\Vert\mu_{t_0}^a)
       =\int_{t_0}^\infty
          \sum_j (1-a_j)\,\mu_t^a\!\left[
                 \Psi(W_i,W_{i,+j})\right]dt,\qquad
           \Psi(x,y)=x\log(x/y)-x+y .
        \quad}                                                       \tag{2}
$$
这里 $a$ 几乎处处在开立方中，过程只变动被动块。两份概率都按同一前向方程演化，$j$ 处总次数以速率 $1-a_j$ 增一。事实上在细表上，第 $\alpha$ 根轴的跳率是
$$
              (1-a_j)\frac{n_j^\alpha+1/2}{n_j+d/2}.
$$
这是[细表方程](dual.md#逆向熵和两种检验)中不再平均半径的版本。高斯热算子作用于次数权时将次数退一，作用于带 $\partial_i$ 的分子时亦然。归一化的对数导数为 $\sum_j(1-a_j)$。各轴速率之和只读 $a$，故投影到总表仍有相同方程。于是熵的负导数由[逆向鞅的公式](reverse.md#熵和时钟的方向)给出。

说明 (2) 的无穷时间端。在固定 $a$ 后，两份初始计数分布共同卷积各点独立的参数 $(t-t_0)(1-a_j)$ 的 Poisson 数，所得总变差趋零。对固定的两个计数向量，这由单坐标 Poisson 最大点概率趋零及整数移位的望远镜和给出。对两份初始概率平均即可。故在给定 $a$ 的普通计数律下，$W_i(t)$ 依 $L^1$ 趋于常数 $\bar W_i$。同时 $W_i(t)$ 的二次矩不超过初始二次矩，因为它是初值给定当前总次数的条件均值。在固定有限图上该初始矩有限，由[被动单点上界](dual.md#给所选高斯轴加均值)和次数矩即得。于是 $W_i\log W_i$ 一致可积，得到 (2)。保留各轴次数会在无穷时间读出被动块内部各坐标平方，故这里有意只用总表。

## 强制的事件

沿[弱场原幂同阶序列](pressure.md)，$M=u^5$，$h\asymp u^{11}$，$h(M-h M')\gtrsim u^{16}$。固定 $i$，令 $x(a),A(a),D(a)$ 是活动圆周在 $i$ 的一、二、三次角荷期望，均乘回实际半径。在 $\lambda$ 下取事件
$$
                     H=\{x(a)\ge c u\}.
$$
常数 $c>0$ 充分小时，对任意 $N\ge3$，
$$
 \boxed{\begin{aligned}
      \lambda(H)&\lesssim u^6,&
              \lambda(\bar W_i\mathbf1_H)&\asymp u^{11},\\
      \lambda\!\left[\mathbf1_H\,
         \mu_{t_0}^a\big(W_i\mathbf1_{W_i\ge c' u^3}\big)\right]
                                      &\gtrsim u^{11}
                       &&\text{某个 } c'>0 .
 \end{aligned}}                                                       \tag{3}
$$

确实，先让 $t$ 在 $[t_0,2t_0]$ 上均匀，先抽总表，再抽取与之相容的真实半径。按[双场的强制读数](dual.md#原幂同阶时的强制读数)，有一件只依赖总表及 $t$ 的事，其上 $W_i\ge c_1 u^3$、$m_i\asymp u$、$A_i\asymp u^4$，且这件事的 $W_i$ 加权质量至少为 $c_2u^{11}$。这里先保留 $m_i\asymp u,A_i\asymp U_i\asymp u^4$ 的部分，按 $U_i$ 的平方估计它的未加权概率至多为 $C u^8$，故可对总表上的 $W_i$ 直接截断。$m_i,A_i$ 恰是给定总表后 $x,A$ 的条件均值。因 $x^4\le A$，条件下 $x\ge c u$ 的概率有统一正下界，用 Hölder 即可。因此左下角的高值下界先在这段时间平均成立，门槛取 $c_1u^3$。固定 $a$ 后，$W_i(t)$ 是普通过程中初值给定当前总表的条件均值。将凸函数 $(W_i-c_1 u^3/2)_+$ 传回 $t_0$ 即得 (3) 第二行。又
$$
              x^4\le A,\qquad
              \lambda A\le M^2,\qquad
              \lambda(\bar W_i A)\lesssim M^3 ,
$$
最后一步在 $t_0$ 按 (1) 和[带权同号矩](dual.md#给所选高斯轴加均值)计算，因而第一行亦证。

## 三、四分量的两种可能

用 $L=\log(1/u)$。当 $N=3,4$ 时，必有 $\lambda(H)\asymp u^6$，且
$$
 \boxed{\quad
     u^6\operatorname{Ent}_\lambda(\bar W_i)
         +\lambda\!\left[\mathbf1_H\,\bar W_i
                               D(\nu_{i,t_0}^a\Vert\mu_{t_0}^a)\right]
                               \gtrsim u^{11} L .
         \quad}                                                      \tag{4}
$$
第二项由 (2) 给出。这里 $\operatorname{Ent}_\lambda B=\lambda[B\log(B/\lambda B)]$。因而或是真实被动磁化的熵达到 $M L$ 量级，或是给定整个半径表后，高磁化部分的次数信息仍须给出对数级相对熵。

确实，此时 $a$ 满足 FKG 格条件，$x$ 随 $a$ 递增，$\bar W_i$ 随 $a$ 递减，分别由圆周 Ginibre 或单轴 Griffiths 及[两块的格条件](reveal.md#三根轴和一个有序坐标)得到。由 $\lambda\bar W_i\asymp M$ 和 (3) 即得事件概率的下界。另一方面由 (3) 及 $v\log(v/M)\ge-M/e$，
$$
        \lambda\big[\mathbf1_H\mu_{t_0}^a(W_i\log(W_i/M))\big]
                                        \gtrsim u^{11}L .
$$
将 $\log(W_i/M)$ 拆为 $\log(W_i/\bar W_i)+\log(\bar W_i/M)$，第一项给出 (4) 的第二项，另一项只留正部。因 $v\log_+(v/M)$ 递增，FKG 使该正部贡献至多为
$$
     \lambda(H)\lambda[\bar W_i\log_+(\bar W_i/M)]
        \lesssim u^6\big(\operatorname{Ent}_\lambda(\bar W_i)+M\big).
$$
最后的 $O(u^{11})$ 可吸收。

这里没有把一般维数的正交补当成圆周。特别在 $N=4$，给定第二张圆周的长度仍未指定这张圆周内部的两个实坐标各自的平方。
