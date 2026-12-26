# 全格弱场上只给少量位置加第二轴

**研究推导，待复核。** 三维普通自由立方盒，固定有限 $N\ge4$，$m_*(\beta)=0$。假设沿一列盒长有[精确中心异常](../oneaxis/reverse.md#必要条件)。取三根正交单位轴 $A,Y,Z$，固定所引异常对应的根 $x$，取 $S=Q_{\lfloor L/8\rfloor}$。下面只用实际指数场。与[稀疏仿射表上的二值选择](binary.md)相比，允许两种场的强度比接近 $L^{3/2}$，并把第二组在每个参考场下的横向响应份额也控制住。

置 $w_*=A_0(\log L/L)^{3/2}$，$A_0$ 为充分大的固定常数。只在 $S$ 上加 $wA$ 时，记
$$
      M(w)=\langle A_x\rangle_w,\qquad
      K_j^0(w)=\langle Z_xZ_j\rangle_w,\qquad
      p_j(w)=wK_j^0(w)/M(w)\quad(j\in S).
$$
由共同转动，$p(w)$ 是概率。用 $p(w)(B)=\sum_{j\in B} p_j(w)$。

## 必要条件

固定
$$
   0<\sigma<3/2,\qquad R=L^{3/2-\sigma},\qquad
       0<e<e'<\min(\sigma,7/90).
$$
在 $L^{-3}\le w\le w_*$ 中有一组 $dw/w$ 长度至少 $c\log L$ 的参数，每个参数都可选一份 $B\subset S$，只在 $S$ 上加
$$
           H_j=w(A+v_jY),\qquad v_j=R\mathbf1_{\{j\in B\}} .
$$
在所得图上记
$$
 \begin{gathered}
  a=\langle A_x\rangle,\quad b=\langle Y_x\rangle,\quad t=b/a,
                        \qquad n_j=w\langle Z_xZ_j\rangle/a,\\
  c_j=-w\operatorname{Cov}(Y_x,A_j)/a,\qquad
  q_j=w\operatorname{Cov}(Y_x,Y_j)/a .
 \end{gathered}
$$
有常数 $\delta>0$，使
$$
 \boxed{\begin{aligned}
   &L^{-e'}\le b\le C L^{-e},\qquad 1-o(1)\le t\le 2/\delta,
                       \qquad w\,\partial_w b\le-\delta b ,\\
   &L^{\sigma-e'-o(1)}\le |B|\le C L^{3/2+\sigma}\log L,
                     \qquad n(B)=t/R,\\
   &\frac{c}{R}\le p(w)(B)
           \le \sup_{L^{-3}\le u\le w_*}p(u)(B)
                               \le C\frac{\log^2 L}{R},\\
   &\sum_{j\in S}(q_j)_+\le C/\log L,\qquad
            \sum_{j\notin B}c_j\ge\delta/2,\qquad
                 \max_{j\in S}n_j\le L^{-3/2+e'+o(1)} .
 \end{aligned}}                                                       \tag{1}
$$
这里的点和只在 $S$ 上，导数中固定 $B$。$n$ 也是概率，且 $|c_j|\le n_j$，所以至少要有 $L^{3/2-e'-o(1)}$ 个未加第二轴的位置给出正的 $c_j$。可以预先再指定一份 $S$ 上的概率 $\nu$，要求 $\nu(B)\le C\log L/R$。不要求 $\nu$ 的原子很小。

## 参考响应沿场强的总变化

在任意有限连通铁磁球面图上取任一非空 $S$，有绝对常数
$$
               \sum_{j\in S}|w\partial_w p_j(w)|\le C.             \tag{2}
$$
事实上任取 $|\xi_j|\le1$，在 $S$ 上加复场 $z(A+v\xi_j Z)$。在 $|z-w|<w/8,\ |v|<1/8$，令
$$
                       U(z,v)=\langle A_x+\mathrm iZ_x\rangle_{z,v}.
$$
由[球面锥源定理](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，它全纯且实部非负。确实沿 $A$ 的实部大于其余分量虚部的模，未施场点先补趋零的正 $A$ 场，再用 Hurwitz 及实参数时的正配分。对根加源 $u(A_x+\mathrm iZ_x)$，该导数方向在闭锥内；对无零逼近多项式用关于 $u$ 的根都在闭左半平面，得对数导数实部非负，再传极限。$U(w,0)=M(w)>0$，故由圆盘 Schwarz 引理，在半径都缩半的两圆盘乘积上 $|U|\le C M(w)$。可先对 $(U-M)/(U+M)$ 沿过中心的复直线使用引理。

由 $Z$ 的反号对称，
$$
                \partial_v U(w,0)=\mathrm i\,w\sum_j\xi_j K_j^0(w).
$$
用 Cauchy 同时控制 $w\partial_z\partial_v U(w,0)$ 和 $w\partial_z U(w,0)$，上界均为 $C M(w)$。代回 $p$ 的商法则再选各 $\xi_j$ 的号，得到 (2)。于是
$$
         \sum_j\sup_{L^{-3}\le u\le w_*}p_j(u)\le C\log L .
$$
将这批上确界归一，再与均匀概率和预选 $\nu$ 各取三分之一混合，记作 $\omega$。它不随当前 $w$ 改变，并有 $p_j(w)\le C\log L\,\omega_j$。

## 极大表与平均选择

取 $\tau=R/\log L$，置
$$
     D(B)=\prod_{j\in B}(1+\tau\omega_j),\qquad
                    F(w)=\max_{B\subset S} b(w,B)/D(B).
$$
有一致估计
$$
                          c M(w)\le F(w)\le C\log^2 L\,M(w).         \tag{3}
$$
上界用[两轴场的半圆比较 (5)](../../../ising-to-o-n/work/ising-ii/semicircle.md#两个不同背景的点态比较)，只取 $E=\mathbb R A$，竖轴取 $Y$，其上加 $wR\mathbf1_B$，零场位置可先补趋零的正数。于是
$$
            (a-M(w))^2+b^2\le b R M(w)p(w)(B).
$$
因 $D(B)\ge1+\tau\omega(B)$，即得上界。特别地，任何极大表都有 $p(w)(B)\ge c/R$，只须再证下界。

为证下界，独立地按 $1/R$ 的概率把各点选入 $B$。$\mathbb E D(B)\le e^{\tau/R}$。证明这里的 $\mathbb E b(w,B)\ge c M(w)$ 即够。按[分块抽样的随机次序](../centerstep/cell.md#随机次序)揭示各点，未揭示时置 $v_j=1$。初值 $a=b=M(\sqrt2 w)/\sqrt2\ge M(w)/2$，由 $|w M'|\le M$，上界也为 $M(w)$。每步把选中的 $v_j$ 改成 $0$ 或 $R$，其增量均值为零，二阶矩至多 $R$。

记当前 $K_j=\langle Z_x Z_j\rangle$。把 $Y_j$ 场再改变 $z$，$|z|\le wR$，则在这段上有
$$
      |\partial_z^2 a|+|\partial_z^2 b|\le C K_j .                 \tag{4}
$$
只需在[单点响应 (4)](../centerstep/cell.md#单点响应)的证明中取 $Z$ 作空轴，仿射权用 $1+uY_j$，测试用 $A_x$ 或 $Y_x$。在 $u=0,\pm1/2$ 均有[最后一轴的协方差支配](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，乘回平方归一因子后是二次以内的多项式。沿 $z$ 改变的横核至多为 $e^{2wR}K_j$，由给定 $Z$ 以外坐标的符号正性。这里 $wR\le L^{-\sigma+o(1)}$。

若剩 $r$ 个点，则由 (4) 两个读数的条件平均增量绝对值均至多
$$
             \frac{Cw^2 R}r\sum_{j\in S}K_j=\frac{Cw R}r\,a .
$$
末式是在每步当前场下用 $A,Z$ 的共同转动。故 $\mathbb E a$ 沿全程至多放大 $\exp(CwR\log(2|S|))=1+o(1)$ 倍，再加总 $b$ 的平均增量即得所需下界。这步没有把指数场的 Bernoulli 混合等同于齐次场。

## 在同一份极大表上逐点翻转

仍有[两轴的一阶恒等式](../centerstep/quadrant.md#有限图的上界及约束)
$$
 \begin{gathered}
       (c_j^2+q_j^2)^{1/2}\le n_j,\quad \sum_j n_j=1,\quad
             R n(B)=t,\quad 1=\sum_j q_j+R\sum_{j\in B}c_j,\\
       w\,\partial_w b=a(P-\sum_j c_j),\qquad P=R\sum_{j\in B}q_j .
 \end{gathered}                                                       \tag{5}
$$
写 $\eta=wR$。若把 $v_j$ 改到另一端，增量为 $\Delta=\pm R$，(4) 给出
$$
          |b'-b-a\Delta q_j|\le C a R\eta n_j .
$$
由极大性与逐点费用，
$$
 \begin{aligned}
     q_j&\le (t/R)\tau\omega_j+C\eta n_j &&(j\notin B),\\
     q_j&\ge (t/R)\frac{\tau\omega_j}{1+\tau\omega_j}
                                -C\eta n_j &&(j\in B).
 \end{aligned}                                                       \tag{6}
$$
由第二式及 $Rn(B)=t$ 得 $P\ge-C\eta t$，又 $P\le t$。第一式及 (5) 给
$$
    \sum_j(q_j)_+\le t/R+t\tau/R+C\eta,\qquad
          1\le t+t/R+t\tau/R+C\eta .
$$
所以 $t\ge1-o(1)$，且 $w\partial_w\log b\ge-2$。

取 $F$ 的可导点，任一极大表的对数斜率就是 $F$ 的对数斜率。若
$$
       L^{-e'}\le F(w)\le L^{-e},\qquad
                         wF'(w)\le-\delta F(w),
$$
则 $P+\delta t\le\sum c_j\le1$，故 $t\le2/\delta$，并有
$\sum_{j\notin B}c_j\ge \delta t-C\eta t-t/R\ge\delta/2$。此时 $a=b/t\ge c_\delta L^{-e'}$，由 $n_j\le w/a$ 得 (1) 最后一项。尤其 $R\max n_j=o(1)$。因此 (6) 第二行和 $q_j\le n_j$ 迫使每个入选点都满足 $\tau\omega_j=o(1)$，包括 $\omega$ 原本可能具有大原子的情形。再求和得
$$
     \tau\omega(B)\le 2(P/t+C\eta)\le C,\qquad
                    1\le D(B)\le e^C .
$$
这就给出 (1) 的 $b$ 上界、点数上界和所有参考场的上界。点数下界由 $Rn(B)=t$ 及最大点权直接得到。

最后由[中心异常的起终点](../centerstep/quadrant.md#固定中心异常的必要条件)，在 $w_p\ge L^{-3}$ 有 $M(w_p)\ge c_x/\log L$，而 $M(w_*)\le C_\theta w_*^\theta$ 对任意 $0<\theta<7/135$ 成立。由 (3)，把 $\log F$ 截在 $-e'\log L$ 和 $-e\log L$ 之间，从 $w_p$ 积到 $w_*$ 得净下降 $(e'-e)\log L$。对数斜率至少为 $-2$，总对数长度至多 $2\log L$，取 $0<\delta<(e'-e)/4$ 即得 (1) 要求的时长。
