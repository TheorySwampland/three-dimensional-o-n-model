# 用两色开块约束小一访的两个谐波

**有限图推导，待复核。** 沿用[小一访的两相位分解 (4)](../slow/phase.md#两个角谐波)。任意有限零场铁磁 XY 图列，实际平方半径可以不等，窗 $h,F$ 非负，$v_i\ge0$。设
$$
     U=z_h,\qquad W=z_F,\qquad Q=\sum_i v_i z_i^2=C+\mathrm i S,
       \qquad X_h+\mathrm iY_h=\sqrt2 U,\quad X_F+\mathrm iY_F=\sqrt2 W .
$$
取 $\langle |U|^2\rangle=\langle |W|^2\rangle=1$、$\langle |Q|^2\rangle\le1$、$\langle Q\bar U^2\rangle\to0$。沿任意联合弱极限仍用同名变量。$U=s e^{\mathrm i\alpha}$ 与 $Q=r e^{\mathrm i\theta}$ 独立且各自圆对称，并有
$$
          \mathbb E[W\mid U,Q]=
                   a(s,r)e^{\mathrm i\alpha}
                       +b(s,r)e^{\mathrm i(\theta-\alpha)} .
$$
两实系数在 $s=0$ 处都取零，在 $r=0$ 处 $b=0$。以下约定 $b/r$ 在 $r=0$ 为零，零分母的非负比值在两者皆零时取零。

## 两个条件二阶界

写 $\mathbb E_C$ 为在极限律中给定 $C$ 的条件均值。则几乎处处
$$
\boxed{\begin{aligned}
   \mathbb E_C|W|^2 \ \ge{}&
         (\mathbb E_C[s a])^2+(\mathbb E_C[s b\cos\theta])^2\\
    &+\max\left\{
          \frac{2}{1+2/\pi}
           \frac{(\mathbb E_C[s b S^2/r])^2}{\mathbb E_C S^2},
          \frac{16}{\pi^2}
           \frac{(\mathbb E_C[b S^2/r])^2}{\mathbb E_C S^2}
                      \right\}.
\end{aligned}}                                                       \tag{1}
$$
例如若 $r=s=1$ 几乎处处，两系数是常数，旋转不变性使左边恒为一。取 $C$ 趋于零便得
$$
             a^2+\frac{16}{\pi^2}b^2\le1,\qquad
                4 a^2 b^2\le\pi^2/16 .
                                                                    \tag{2}
$$
特别当 $W$ 也在两个谐波的张成空间中时，$a^2+b^2=1$ 迫使 $b=0$。这是对模长饱和情形的额外限制。一般极限下置 $\rho=\mathbb E\bar U W,\ t=\mathbb E Q\bar U\bar W$、$d=\mathbb E|Q|^2\le1$，有
$$
         \rho^2+\frac{t^2}{2d}
              +\max\left\{\frac{t^2}{(1+2/\pi)d},
                     \frac{8(\mathbb E[r b])^2}{\pi^2 d}\right\}
                            \le1 .                                 \tag{3}
$$
确实 $\rho=\mathbb E s a,\ t=\mathbb E sr b$，在 (1) 中用带权 Cauchy，注意 $\mathbb E C^2=\mathbb E S^2=d/2$，并对均匀角 $\theta$ 平均即可。

## 在开块上看两次不同的投影

先在每张图上给定全部绝对值及两色各自的 Ising 开边。按[两轴的独立符号](../reconnect/sign.md#两轴的独立符号)，有两份独立的等概符号向量 $\sigma,\tau$，非负列 $x,y,u,z$ 和非负矩阵 $L$，使
$$
      X_h=x^\top\sigma,\quad Y_h=y^\top\tau,\quad
      X_F=u^\top\sigma,\quad Y_F=z^\top\tau,\quad
      S=\sigma^\top L\tau .
$$
例如 $x_c=\sum_{i\in c}h_i |X_i|$，$L_{ce}=\sum_{i\in c\cap e}v_i|X_iY_i|$，其中 $c,e$ 分别为第一、第二色的开块。记 $P=\|x\|^2,R=\|y\|^2,D=\|L\|_{\rm HS}^2$，则 $P,R,D$ 分别是 $X_h^2,Y_h^2,S^2$ 的条件均值，$C$ 此时是已知量。按旋转对称性，
$$
             \mathbb E x^\top L y=\mathbb E S X_h Y_h
                      =\tfrac12\langle Q\bar U^2\rangle\to0.       \tag{4}
$$

令 $\psi$ 为固定奇 Lipschitz 函数，先取 $\psi(t)=t$，随后取 $\psi_\epsilon(t)=\max(-1,\min(1,t/\epsilon))$。置
$$
         k(y)=\mathbb E_\tau[\tau\,\psi(y^\top\tau)]
$$
并同样定义 $k(x)$。有 $0\le k(y)_e\le \operatorname{Lip}(\psi)y_e$，只须平均该坐标的两种符号。第一种情形 $k(y)=y$。第二种情形 $\|k(y)\|\le1$，因为各符号在平方可积空间中正交。

在两个开块向量空间的直和中读 $(u,z)$。先投影到 $(x,0),(0,y)$，再看方向
$$
                         d_\psi=(Lk(y),L^\top k(x)).
$$
它和前两个方向的内积都介于零与 $\operatorname{Lip}(\psi)x^\top L y$ 之间。与 $(u,z)$ 的内积正是 $S[X_F\psi(Y_h)+Y_F\psi(X_h)]$ 的符号条件均值。

第一种情况下
$$
 \begin{aligned}
       \|d_\psi\|^2
        &\le D\max(P,R)+\frac{(x^\top L y)^2}{\max(P,R)}\\
        &\le \mathbb E_{\sigma,\tau}
                  [S^2\max(X_h^2,Y_h^2)]+\sqrt D\, x^\top L y .
 \end{aligned}                                                       \tag{5}
$$
首行将矩阵沿 $x,y$ 的单位方向作行列正交分解。含这两个方向的一个交叉系数被计两次，第二次只用较小的 $P,R$。次行用非负系数的符号展开，$\mathbb E_{\sigma,\tau}S^2 X_h^2\ge D P$，另一轴同理。第二种情况下同一分解给出
$$
                     \|d_{\psi_\epsilon}\|^2
                       \le D+\epsilon^{-2}\sqrt D\,x^\top L y .
                                                                    \tag{6}
$$

## 只留极限律中的二阶矩

取任意有界连续实函数 $p,q,l$，自变量均为 $C$。将
$$
         2(u,z)\cdot\big[(p x,q y)+l d_\psi\big]
                   -\big\|(p x,q y)+l d_\psi\big\|^2
$$
用 $\|u\|^2+\|z\|^2$ 上控。先只对 $P,R,D\le M$ 的部分取平均。交叉项及 (5)–(6) 中的末项由 (4) 趋零。线性项及 $p^2 P+q^2 R$ 在去掉这个截断时有一致的 $o_M(1)$ 误差。确实截掉的概率至多 $3/M$。含 $S$ 的线性项用 $S$ 的二阶及两个磁窗的八阶上界，先按符号还原成物理读数再用 Hölder 即可。

平方项只需在保留部分上界。先在 (5) 右端将 $S^2\max(X_h^2,Y_h^2)$ 截到高位，再放开 $P,R,D\le M$ 的限制。截高误差对固定 $M$ 一致趋零，因为在保留部分，两个线性符号和及双线性符号和的固定高矩均仅依赖 $M$ 和阶数。对双线性先在一组符号上用 Khintchine，再对平方和用 Minkowski 和另一组的 Khintchine 即得。对 (6) 中 $D=\mathbb E_{\sigma,\tau}S^2$ 作同样处理。于是先取格点律弱极限，再去高位截断和 $M$ 截断，得到极限律的不等式
$$
 \begin{aligned}
  2\mathbb E|W|^2\ge \mathbb E\big[&
     2p X_F X_h+2qY_F Y_h-p^2-q^2\\
        &+2l S(X_F\psi(Y_h)+Y_F\psi(X_h))-l^2 H_\psi\big] ,
 \end{aligned}
$$
其中第一种情况下 $H_\psi=S^2\max(X_h^2,Y_h^2)$，第二种情况下 $H_\psi=S^2$。$X_h^2,Y_h^2$ 的条件均值已按 $U,Q$ 的独立性换成一。第二种还可送 $\epsilon\downarrow0$，取 $\psi=\operatorname{sgn}$，零点取零。整个证明未用 $|Q|^2$ 一致可积。

上式可对三系数做任意有界可测选择，按相应有限测度逼近即可。每项优化后可用单调截断放开系数。在前两项优化所得是 $\mathbb E_C[X_F X_h]^2+\mathbb E_C[Y_F Y_h]^2$ 的平均。为得到逐 $C$ 的式子，开始时只须给整个平方不等式乘任一有界连续非负的 $C$ 的函数，再取相同极限。用两个谐波并对 $\alpha$ 积分，
$$
 \begin{aligned}
   \mathbb E_C X_F X_h&=\mathbb E_C[s(a+b\cos\theta)],\\
   \mathbb E_C Y_F Y_h&=\mathbb E_C[s(a-b\cos\theta)],\\
   \mathbb E_C[S(X_F\psi(Y_h)+Y_F\psi(X_h))]
      &=
        \begin{cases}
            2\mathbb E_C[s b S^2/r],&\psi(t)=t,\\
            (4\sqrt2/\pi)\mathbb E_C[b S^2/r],&\psi=\operatorname{sgn}.
        \end{cases}
 \end{aligned}
$$
最后一行若 $s=0$，两系数都已取零。第一种情形 $\mathbb E_C H_\psi=(1+2/\pi)\mathbb E_C S^2$，因 $U$ 独立于 $Q$ 且 $\mathbb E s^2=1$。对 $l$ 作同样优化并除以二，即得 (1)。
