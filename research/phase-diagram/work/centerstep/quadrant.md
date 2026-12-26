# 在非负两轴场中只优化横向均值

**研究推导，待复核。** 沿用[中心异常的两轴检验](cap.md)的普通自由盒、$N\ge5$、$S,x,A,Y,Z$ 和 $w_b,w_*$。以 $M(w)$ 表示只在 $S$ 上加 $wA$ 时 $A_x$ 的均值。保留同一支撑的两根坐标，考虑
$$
       H_j=w(A+v_jY),\quad 0\le v_j\le R,\qquad j\in S ,
       \qquad R\ge2 .
$$
其余位置不加场。令
$$
  a=\langle A_x\rangle_H,\qquad b=\langle Y_x\rangle_H,\qquad
  K_j=\langle Z_x Z_j\rangle_H,\qquad
  F(w,R)=\max_{v\in[0,R]^S} b .
$$
本页的优化不加纵向均值。下文只用第一变分，所有比较都在两轴张成的平面内。

## 有限图的上界及约束

在任意有限连通铁磁图（$N\ge5$），非空 $S$ 及 $w>0$ 下，
$$
       \boxed{\qquad \tfrac12 M(w)\le F(w,R)\le R M(w).\qquad}   \tag{1}
$$
任一达到最大值的表上，设
$$
 \begin{aligned}
       &t=b/a,\qquad n_j=wK_j/a,\\
       &c_j=-w\operatorname{Cov}_H(Y_x,A_j)/a,\qquad
        q_j=w\operatorname{Cov}_H(Y_x,Y_j)/a,\\
       &P=\sum_j v_j q_j,\qquad e=\sum_j (-q_j)_+.
 \end{aligned}
$$
则 $n$ 是概率，$t=\sum v_j n_j$，且
$$
  \boxed{\begin{aligned}
     &c_j^2+q_j^2\le n_j^2,\qquad
       q_j>0\ \Longrightarrow\ v_j=R,\qquad
       q_j<0\ \Longrightarrow\ v_j=0,\\
     &P=R\sum_j(q_j)_+\ge0,\qquad
       \sum_j v_j c_j=1+e-P/R,\qquad
       t\ge\frac{1+e}{1+1/R}.
  \end{aligned}}                                                      \tag{2}
$$

先取 $v\equiv1$，得到 $b=M(\sqrt2 w)/\sqrt2$。由纵向协方差的横核支配和 Ward，有 $|wM'(w)|\le M(w)$，故得 (1) 下界。对任意表，按[两份实场的半圆比较 (4)](../../../ising-to-o-n/work/ising-ii/semicircle.md)，以 $K_j^*$ 表只加 $wA$ 的参考核，
$$
      (a-M(w))^2+b^2
       \le \left(\sum_j wv_j\sqrt{K_j K_j^*}\right)^2
       \le b R M(w).
$$
末步用了 $b=\sum wv_j K_j$ 及 $M(w)=\sum wK_j^*$。$a=\sum w K_j>0$ 同样由共同转动，$K_j$ 非负来自未加场的符号。协方差的向量界用[实场配对路 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，即对任一单位向量取协方差再优化。极值处各个 $v_j$ 在区间内的一阶变分给 $q_j$ 的支撑。把所有场按 $A\mapsto Y,\ Y\mapsto-A$ 方向共同转动，求 $b$ 的导数得 $1=\sum_j(q_j+v_j c_j)$。因 $P\le t$ 和 $c_j\le n_j$，随即得到 (2)。

## 固定中心异常的必要条件

设 $m_*(\beta)=0$，在[原立方体](../oneaxis/reverse.md)上有固定中心异常。给定
$$
        0<\theta<7/135,\quad 0<\gamma<7/71,\quad
        0<d<3\theta/2,\quad
        0<\delta(3/2-\gamma)<3\theta/2-d,\qquad R=L^d .
$$
在 $[w_b,w_*]$ 内有 $dw/w$ 长度至少 $c\log L$ 的一组 $w$，其每一个极大表均满足
$$
 \boxed{\begin{aligned}
      &\frac{1+e}{1+1/R}\le t\le 1/\delta,\qquad
            \sum_j c_j\ge P+\delta t,\qquad
            \sum_j(q_j)_+\le R^{-1},\\
      &\sum_{j:\,v_j\le 2/\delta} c_j\ge \delta t/2 .
 \end{aligned}}                                                      \tag{3}
$$
所以总的反向响应可由另一根轴对根横向均值的混合协方差提供。只看第二轴的同轴响应时，它的正部在整个支撑上已经很小。两根轴的根均值同时可观，大横场处的点不能单独给出所需的混合响应。

事实上 $F(w,R)$ 在正紧场区间上 Lipschitz，任一可导点及其任一极大表给
$$
         w \partial_w F = a\left(P-\sum_j c_j\right)
                           \ge -a\ge-(1+1/R)F.
$$
由[两轴检验的起终点](cap.md#极值和导数)，在 $w_p\in[w_b,w_*]$ 有 $M(w_p)\gtrsim1/\log L$，且 $M(w_*)\le C_\theta w_*^\theta$。结合 (1)，
$$
          \log F(w_p,R)-\log F(w_*,R)
            \ge (3\theta/2-d)\log L-O(\log\log L).
$$
积分负对数斜率，所用区间的对数长度至多 $(3/2-\gamma)\log L+O(\log\log L)$，得所要求长度的可导点满足 $w\partial_w F\le-\delta F$。代入即得 (3) 第一行。最后一项只用 $\sum_{v_j>2/\delta} c_j\le\sum_{v_j>2/\delta} n_j\le \delta t/2$。

## 提高对横向均值的权重

一个会将极大表推向大角的改动如下。改取
$$
       F_p(w,R)=\max_{0\le v\le R} a f_p(t),\qquad
             f_p(t)=(1+t^2)^{p/2},\qquad p>2 .
$$
在任一可导点，若 $w\partial_w F_p\le0$，则每个极大表都满足
$$
                 \boxed{\qquad t\ge c_p R .\qquad}                \tag{4}
$$
这里 $R$ 要充分大，仅依赖 $p$。有限图上，此时 $b$ 与 $M(w\sqrt{1+R^2})$ 在只依赖 $p$ 的常数倍内。

先排除 $t=0$。若为零则各 $v_j=0$，目标等于 $M(w)$。取 $v\equiv R$ 给
$$
      (1+R^2)^{(p-1)/2} M(w\sqrt{1+R^2})
                     \ge (1+R^2)^{(p-2)/2}M(w).
$$
后一式仍用 $|w M'|\le M$。在 $t>0$ 处目标对 $m=a A+bY$ 的梯度为 $f'_p(t)G$，其中
$$
      G=\lambda A+Y,\qquad
      \lambda=\frac{1-(p-1)t^2}{pt},\qquad D=\sqrt{1+\lambda^2}.
$$
仅在 $c_j,q_j$ 定义中以 $G\cdot s_x$ 替换 $Y_x$，此时 $c_j^2+q_j^2\le D^2 n_j^2$。同一极值和共同转动计算给
$$
     0\le P\le\min(Dt,\sum_j c_j)\le D,\qquad
     1-\lambda t=\sum_j(q_j+v_j c_j)\le P/R+Dt.
$$
这里 $P\le\sum c_j$ 由斜率条件得到。因此
$$
      \frac{D\min(t,1)}R
        \ge 1-\lambda t-Dt
        =\frac{(1-2/p)(1+t^2)}{1-\lambda t+Dt}\ge c_p>0.
$$
因 $D\min(t,1)\le C_p(1+t)$，得到 (4)。

再令 $M'=M(w\sqrt{1+R^2})$。由极大性与 $c_p R\le t\le R$ 得 $b\ge c'_p M'$。反向用 $w(A+RY)$ 作参考，在半圆比较中 $\sum w K_j^*=M'/\sqrt{1+R^2}$，得到
$$
           (b-M'R/\sqrt{1+R^2})^2
                 \le R^2 a M'/\sqrt{1+R^2}\le C_p b M' ,
$$
故 $b\le C'_p M'$。这个大角范围保留了沿原齐次射线放大场强的可能性，(4) 没有排除反向下降。上述一阶证明也避免了将两轴内的极大性用作新增独立轴的二阶极大性。
