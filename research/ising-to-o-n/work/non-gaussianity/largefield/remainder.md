# 在极点尺度撤去最后一段磁源

**研究推导，待复核。** 在任意有限零场铁磁球面图上，原窗方差为一，四阶亏损为 $d$。沿这个窗用 $O(d^{-1/4})$ 的实磁源生成普通桥，读完全部桥以后，典型余图的方差误差为 $O_{\Pr}(\sqrt d)$，四阶亏损仍是 $O_{\Pr}(d)$。允许改成确定的 $O(d^{-1/2})$ 条共表桥。证明使用[强场下的两个鞅](../continuation/hidden/flow.md)，保留一段正比例的余场再比较概率律。这里的尾界不推出 $O(d)$ 的平均四阶亏损。

## 图与记号

固定有限整数 $N\ge2$，单位球面自旋，确定半径可吸收入边强和窗。$M=X_f$ 是一根实轴带非负窗的读数，$X_i=\sqrt2\,s_i^1$，初图 $\langle M^2\rangle_0=1$。记 $a$ 为一组指定普通桥走完以后的[剩余平方半径](../traceaxis/active.md#普通链的绝对时间)。余图的所有磁腿均含实际半径，$f$ 不作二次归一。令
$$
 \begin{gathered}
 P_a(x)=\left\langle e^{\sqrt{2x}M}\right\rangle_a,\qquad
 C_a(x)=(\log P_a)'(x),\qquad B_a(x)=-C_a'(x),\\
 V_a=C_a(0),\quad d_a=B_a(0)=V_a^2-\tfrac13\langle M^4\rangle_a,
 \qquad d=d_0,\quad \tau=\sqrt d .
 \end{gathered}
$$
下标 $0$ 指初图。有限图的零场磁源满足
$$
   P_a(x)=\prod_j(1+\lambda_{aj}x),\qquad
   C_a(x)=\sum_j\frac{\lambda_{aj}}{1+x\lambda_{aj}},\qquad
   B_a(x)=\sum_j\frac{\lambda_{aj}^2}{(1+x\lambda_{aj})^2},
                  \quad \lambda_{aj}\ge0.
$$
这里可用[本单元的锥定理](../../continuity/cone-source.md#实铁磁图)和指数型整函数的 Hadamard 分解。亦可用 [D’Ambrosio 定理 1.1](https://hexagonmath.org/pdf/2612.05780v1#page=1)，余图只改变铁磁边强和非负窗，不含其它外场。单用偶累积量的符号不足以比较下文的对数。$d>0$，因为 $\sum_j\lambda_{0j}=1$。

记 $\Pi_m$ 为 $m$ 条有编号的 $f,f$ 指定桥的共同未归一测度，$p_m=\|\Pi_m\|$。取两类概率律
$$
       \mathcal B(L)=\frac1{P_0(L)}
                  \sum_{m\ge0}\frac{L^m}{m!}\Pi_m,
       \qquad \mathcal P_m=\Pi_m/p_m .
$$
它们保留全部指定路径和实际时间。第一类即沿 $M$ 加强度 $\sqrt{2L}$ 的实场后展开。下文 $A_0<\infty$ 固定，比较常数允许依赖 $A_0$。

## 结论

对 $L\tau\le A_0$、$u\ge1$，
$$
 \boxed{\qquad
 \Pr_{\mathcal B(L)}
      \left\{|V_a-1|+\sqrt{d_a}>u\tau\right\}
                \le C_{A_0}/u .
 \qquad}                                                           \tag{1}
$$
对任意图列 $d\to0$ 和任意整数列 $m\tau\le A_0$，每个固定 $u\ge1$ 也有
$$
 \boxed{\qquad
 \limsup\Pr_{\mathcal P_m}
      \left\{|V_a-1|+\sqrt{d_a}>u\tau\right\}
                \le C_{A_0}/u .
 \qquad}                                                           \tag{2}
$$
于是对 $k\tau\to0$，在上述任一旧桥律下，余图上追加 $k$ 条指定同窗桥，其总质量依概率趋一。确实由[独立抽取不重号](../continuation/hidden/append.md#两次换律)，
$$
 V_a^k\left(1-\binom{k}{2}d_a/V_a^2\right)
              \le\|\Pi_k^a\|\le V_a^k .
$$
这里只用磁源乘积的系数，不用该文对端点阵列的逐项比较。实际平均也趋一，故为一次范数收敛。第一类平均为 $P_0^{(k)}(L)/P_0(L)$，即 $C_0(L)^k$ 乘按权 $\lambda_{0j}/(1+L\lambda_{0j})$ 归一后 $k$ 抽不重号概率，用 $1-C_0(L)\le Ld$ 和 $B_0(L)\le d$ 即可。第二类平均为 $p_{m+k}/p_m$，用下文 (7)。因质量非负，均值和依概率收敛已够。

## 正余场的比较

令 $0<\delta\le1$，$x=\delta/\tau$，$A=L+x$。按 $\mathcal B(A)$ 给每条桥独立均匀标时于 $[0,A]$，按时序读到 $L$。已读记录的概率律记为 $\rho$，无余场时的原律记为 $\nu=\mathcal B(L)$。由[场路密度 (3)](../continuation/hidden/flow.md#加入独立时刻)，
$$
       \ell=\log\frac{d\rho}{d\nu}
            =\log P_a(x)-x+c,\qquad
       c=x-\log P_0(A)+\log P_0(L),\qquad 0\le c\le xAd .
$$
后一个上界用 $1-C_0(y)\le yd$。特别 $c\lesssim\delta$。同页的[两个鞅及二次变差](../continuation/hidden/flow.md#累计一次增量)给
$$
 \begin{aligned}
  \mathbb E_\rho C_a(x)&=C_0(A),\\
  \mathbb E_\rho\left[(C_a(x)-C_0(A))^2+B_a(x)\right]
               &\le 2A B_0(A)/x\le 2Ad/x .
 \end{aligned}                                                      \tag{3}
$$
故以 $\Delta=x(C_a(x)-1)$、$J=x^2B_a(x)$ 记两项，
$$
        |\mathbb E_\rho\Delta|+\mathbb E_\rho(\Delta^2+J)
                         \lesssim \delta .
$$
取 $E=\{J\le1/4,\ |\Delta|\le1\}$，则 $\rho(E^c)\lesssim\delta$。写 $y_j=x\lambda_{aj}/(1+x\lambda_{aj})$，在 $E$ 上每个 $y_j\le1/2$，所以
$$
 \begin{aligned}
  0\le \log P_a(x)-x C_a(x)
       &=\sum_j[-\log(1-y_j)-y_j]\le 2J,\\
  0\le x(V_a-C_a(x))&=\sum_j y_j^2/(1-y_j)\le2J,\qquad
             x\sqrt{d_a}\le2\sqrt J .
 \end{aligned}                                                      \tag{4}
$$
于是 $\mathbb E_\rho[\mathbf1_E\ell]\lesssim\delta$，因为从 $\mathbb E_\rho\Delta$ 中去掉 $E^c$ 的代价至多 $\sqrt{\mathbb E_\rho\Delta^2\,\rho(E^c)}\lesssim\delta$。由 $e^{-\ell}\ge1-\ell$，
$$
           \nu(E)\ge\rho(E)-\mathbb E_\rho[\mathbf1_E\ell]
                           \ge1-C\delta .
$$
在 $E$ 上 $|V_a-1|+\sqrt{d_a}\le3\tau/\delta$，故取 $\delta=3/u$，小 $u$ 调整常数即得 (1)。

另得保留全部已读资料时的比较
$$
 \boxed{\qquad
   \|\rho-\nu\|_{\rm TV}
      \le\mathbb E_\rho\min(1,\ell_+)
      \lesssim\sqrt\delta .
 \qquad}                                                           \tag{5}
$$
这里只需在 $E$ 上用 $\mathbb E_\rho|\Delta|\lesssim\sqrt\delta$。

## 停在第 $m$ 条桥

$p_n=n![y^n]P_0(y)$ 是独立按 $\lambda_{0j}$ 抽取 $n$ 次不重号的概率，故
$$
      0\le p_n-p_{n+1}\le n d .                                    \tag{6}
$$
用并集界即可。对 $m\tau\le A_0$ 有 $p_m\ge c_{A_0}>0$，当 $\tau$ 足够小时一致成立。确实对均值 $2m$ 的 Poisson 计数 $J$，
$\mathbb E p_J=e^{-2m}P_0(2m)\ge e^{-2m^2d}$，因 $\log(1+u)\ge u-u^2/2$。用 $p_m$ 的单调及 $\Pr(J<m)$ 的指数尾处理大 $m$，有界 $m$ 用 (6)。特别
$$
  0\le1-p_{m+k}/p_m\lesssim k(m+k)d,\qquad
  |e^{-A}P_0(A)-p_m|\lesssim\delta+o(1)
                   \quad (A=m+\delta/\tau).                        \tag{7}
$$
后式由 $J\sim{\rm Poisson}(A)$ 时 $\mathbb E|p_J-p_m|\le d\mathbb E[(J+m)|J-m|]$ 和 Cauchy 得到。这里及以下 $o(1)$ 总是固定 $\delta$ 后送 $\tau\to0$。

$m=0$ 显然。令 $m\ge1$，$x_0=\delta/\tau$，$A=m+x_0$。仍从 $\mathcal B(A)$ 开始，停在第 $m$ 次到达，至迟在 $A-x_0/2$ 停。以 $\rho$ 表这份概率律。若停时为 $\sigma$，已读余图为 $a$，$x=A-\sigma\ge x_0/2$。该桥流的 $C_a(x)$ 是鞅，$x B_a(x)$ 是非负上鞅，见[累计一次增量](../continuation/hidden/flow.md#累计一次增量)。$C_a(x)^2-B_a(x)$ 也是鞅，因为它是 $\langle M^4\rangle_{a_0}/3$ 的条件平均，$a_0$ 指读完全部场路后的图。这条等式可直接将 $P_a''(x)/P_a(x)$ 按余下桥数展开。每个有限图可用有界停时。故
$$
 \mathbb E_\rho C_a(x)=C_0(A),\quad
 \mathbb E_\rho[(C_a(x)-C_0(A))^2+B_a(x)]
                              \le 4Ad/x_0 .                        \tag{8}
$$

对照律 $\nu$ 取 $\mathcal P_m$，另给独立的第 $m$ 个单位速率 Poisson 到达时刻 $u$。在 $\rho$ 中确实读到第 $m$ 条时也记该时刻为 $u$。在 $u<A-x_0/2$ 的这部分上，
$$
     \ell=\log\frac{d\rho}{d\nu}
             =\log P_a(A-u)-(A-u)+\log\frac{p_m}{e^{-A}P_0(A)} .    \tag{9}
$$
事实上只保留第 $m$ 个时刻时，$\rho$ 的密度为
$u^{m-1}\,du\,d\Pi_m P_a(A-u)/((m-1)!\,P_0(A))$，除以 $\nu$ 的密度即得。末项按 (7) 为 $O(\delta)+o(1)$，也用了 $e^{-A}P_0(A)\ge e^{-A^2d/2}$。

在 $\rho$ 下，整份时刻表相对单位速率 Poisson 的密度为 $p_J/(e^{-A}P_0(A))\le e^{A^2d/2}$，其中 $J$ 是总数。因此读到了第 $m$ 条且 $|u-m|\le x_0/2$ 的事件 $I$ 在 $\rho$ 下概率为 $1-o(1)$，这是因为单位速率时第 $m$ 个时刻方差为 $m$。同样 $\mathbb E_\rho[\mathbf1_I (u-m)^2]\lesssim m$。在 $I$ 上取 $\Delta=x(C_a(x)-1),J'=x^2B_a(x)$，则
$$
  \mathbb E_\rho[\mathbf1_I(\Delta^2+J')]\lesssim\delta,\qquad
       |\mathbb E_\rho[\mathbf1_I\Delta]|\lesssim\delta+o(1).
$$
第一式用 $x\le3x_0/2$ 及 (8)。第二式先将 $x$ 换成 $x_0$，代价由 Cauchy 至多 $C\sqrt{m(Ad/x_0+A^2d^2)}=o(1)$。再用 (8) 及 $\rho(I^c)=o(1)$。由此令 $E=I\cap\{J'\le1/4,\ |\Delta|\le1\}$，用 (4)、(9) 及同样的截断得到 $\nu(E)\ge1-C\delta-o(1)$。该事件上 $|V_a-1|+\sqrt{d_a}\le6\tau/\delta$，给出 (2)。

本结论不要求三维几何或 Wick 反设。应用到三维时可按[指定端点和有限偶周期列](../continuation/trace/posterior.md#单层实验)逐图使用。没有把高斯自由场的红外定标用于余图磁根。
