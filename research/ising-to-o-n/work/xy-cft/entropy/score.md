# 位移对数似然的全部固定阶保持各自的位移幂

沿用[位移相对熵](location-entropy.md)的三维临界自由 XY、标准柱曲率界、真盒与另一真盒或整个半空间、$A,L,x,y,P_x,P_y$。设 $\eta=|x-y|/L$，位移范围仍为 $|x|_\infty,|y|_\infty\le L/8$。本页将该文 (2) 右端的二次方提高到相应矩阶。对每个固定实数 $p\ge2$，
$$
       \boxed{\qquad E_{P_x}
                 \left|\log\frac{dP_x}{dP_y}\right|^p
                          \le C_p A\,\eta^p .
                \qquad}                                              \tag{1}
$$
实际上可以对两端合用任何不看位移的随机核。对每个固定 $\ell>0$，当 $\eta\le c_\ell$ 时有
$$
         D(P_x\Vert P_y)
           =2H^2(P_x,P_y)+O(A\eta^3),\qquad
           H^2(P_x,P_y)=\int(\sqrt{dP_x}-\sqrt{dP_y})^2 .           \tag{2}
$$
第一式的常数不需依赖 $\ell$。相应地，对固定有限物理几何的任意共同弱极限，若 $\eta\le c_\ell$，还得到 Rényi 散度
$$
                 D_{1+\ell}(P_x\Vert P_y)\le C_\ell A\,\eta^2 .      \tag{3}
$$
(3) 只在极限中陈述。下面的格点估计在对数阈值高于 $L$ 时仍只给所有固定对数矩。

## 两个解析函数的乘积

设 $f,g$ 在某个固定中心复盘内全纯，模至多一。在实格点 $j/L$，两个函数均非负。给任意 $0<\lambda<1$，可选固定 $r,c>0$，令 $a$ 为 $[-r,r]$ 内这些节点上的 $fg$ 算术平均，使得
$$
            |f(0)g(z)|\le C_\lambda (a^\lambda+e^{-c L}),
                                         \qquad |z|\le c .           \tag{4}
$$
先取 $\lambda<\lambda_1<1$。至少一半节点有 $fg\le 2a$。在这些节点中可选 $N\le c_1r L$ 个间隔至少 $c_2 r/N$ 的点。在盘 $|z|\le r$ 上作 Lagrange 插值，系数绝对和至多 $B^N$，$B$ 不依赖 $r$。因为每个分母除以 $r^{N-1}$ 后至少是 $(c_2/N)^{N-1}(i-1)!(N-i)!$。用原盘中一条固定圆的 Cauchy 公式，余项至多 $C(C_3 r)^N$。先使 $r$ 足够小，再按 $\log(B^N a)$ 与 $N\log(C_3 r)$ 相等的阶数取整并截在 $c_1rL$，得
$$
                   \sup_{|z|\le r}|f(z)g(z)|
                              \le C(a^{\lambda_1}+e^{-c_4 L}).
$$
具体取 $N=\lfloor\min(c_1rL,\log(1/a)/\log(B/(C_3r)))\rfloor$，只需 $\log(1/(C_3r))/\log(B/(C_3r))>\lambda_1$。$a=0$ 时直接取上限，$N<1$ 用平凡界。

最后在半径 $r$ 的圆上分别对 $\log|f|,\log|g|$ 用次调和平均。$|z|/r$ 足够小时，零及 $z$ 两点的 Poisson 密度都至少为 $\lambda/\lambda_1$。两份对数均非正，故
$$
          \log|f(0)g(z)|
             \le (\lambda/\lambda_1)\log\sup_{|\xi|=r}|f(\xi)g(\xi)|.
$$
得 (4)。零点可用对数截断再取极限。这里先插值整个乘积，避免挑出较小因子时固定损失一半指数。单个有界全纯函数从实段上一致小量到较小复盘，也有第一段的任意 $\lambda_1<1$ 版本。

## 移动时反向调整两侧的热时间

在[整层表示](location-entropy.md#横向的相对小量)中，写
$$
         w=\langle D,T^{m_0}V\rangle,\qquad B=\|D-1\|_2\|V\|_2 ,
$$
其中 $D,V\ge0$，$\int D=1$，$m_0\asymp L$。将 $m_0=a_1+a_2$ 近似对半分。对于一个坐标的位移，取下列二阶空间解析向量
$$
 \begin{array}{c|cc}
                 &F(z)& G(z)\\ \hline
    \text{切向}  &U_{Lz}T^{a_1}D& U_{Lz}T^{a_2}V\\
    \text{法向}  &T^{a_1-Lz}D& T^{a_2+Lz}V .
 \end{array}
$$
切向用[原格谱锥](../../ward/flux/cone.md#联合谱的下界)，法向用正转移的谱演算。两种情形均有固定中心复盘，使其中 $F-1,G$ 的二阶范数分别至多 $\|D-1\|_2,\|V\|_2$。在实格点 $s=j/L$，$F(s),G(s)\ge0$ 且
$$
                             E[F(s)G(s)]=w .
$$
另一方面 $E[F(0)G(s)]$ 正好是该坐标移动 $j$ 格后的配对。法向第一式用了两边热时间之和恒定，因此只涉及整数步的保正性。

缩小固定复盘，取逐样本上界 $A_0=\sup|F-1|$、$B_0=\sup|G|$，均有对应二阶范数界乘绝对常数，见[逐点解析版本](location-entropy.md#横向的相对小量)。在 $A_0\le1/2$ 上，实格点满足 $F(0)G(s)\le3F(s)G(s)$。在其余部分按 $1+A_0$ 和 $B_0$ 归一，用 (4) 及 Hölder，得到对任意 $\lambda<1$，
$$
       E[F(0)G(s)]\le
                C_\lambda\{w+B^{1-\lambda}w^\lambda+B e^{-c_\lambda L}\}
                              \qquad(|s|\le c_\lambda) .            \tag{5}
$$
这里 $E[(1+A_0)B_0;\,A_0>1/2]\le C B$，实节点乘积均值的期望等于 $w$。必要时取反向位移，首项不变。

## 固定事件的任意高相对幂

记 $H(j)=P_{je}(h)$，$0\le h\le1$ 为任意固定联合测试，$w=H(0)$。位移原点可重设。由[一个联合事件的位置导数](location-entropy.md#一个联合事件的位置导数)的分区，(5) 中 $B$ 的总积分至多为 $C(A+Q(h))$，$Q$ 为真实独立边缘积。又由两端相对 $Q$ 的 Hellinger 界，
$$
                     Q(h)\le 2w+C A .
$$
所以在尺度变量 $j/L$ 的固定复盘上，$H$ 有全纯延拓，模至多 $C(A+w)$。在固定小邻域的实节点有 (5) 积分后的同样估计，$B$ 换成 $C(A+w)$ 即可。应用 (4) 首段的单函数插值后，任意 $0<\lambda<1$ 有
$$
   \boxed{\quad
       \sup_{|z|\le c_\lambda}
          \left|\frac{d^2}{dz^2}H(Lz)\right|
           \le C_\lambda(A+w)
             \left[\left(\frac{w}{A+w}\right)^\lambda
                            +e^{-c_\lambda L}\right].
       \quad}                                                        \tag{6}
$$
确实 (5) 及第二次插值的两个指数都可选得使其乘积超过 $\lambda$，最后在更小盘上用 Cauchy 公式。(6) 对共同后处理保持，因 $h$ 可先替换成给出两端真记录后的条件期望。

取 $\eta=|j|/L$，$t>0$，$p_1=H(j)$，假设 $p_1\ge e^t w$ 且 $p_1\le C A$。令 $t_0=\min(1,t)$，取整数 $M=\lceil 4/t_0\rceil$。当 $t_0\ge C_\lambda\eta$ 时，$j,-Mj$ 都在 (6) 的小盘内。由 $H(-Mj)\ge0$ 和二阶 Taylor，
$$
       p_1\le(1+M^{-1})w+
           C_\lambda M\eta^2 A
                  \left[(w/A)^\lambda+e^{-c_\lambda L}\right].
$$
因 $1-(1+M^{-1})e^{-t}\ge c t_0$，代入 $w\le e^{-t}p_1$ 得
$$
        p_1\le C_\lambda A
           \left[(\eta/t_0)^{2/(1-\lambda)} e^{-t\lambda/(1-\lambda)}
                               + e^{-c_\lambda L}\right].          \tag{7}
$$
右端两项可先取较大一项再解，调整常数即可。这一步在小对数阈值下仍保留相应的位移幂。

## 似然尾与各阶矩

对 $P_{je},P_0$ 的同一输出密度取 $h$ 为似然比超过 $e^t$ 的事件。由[位移 Hellinger 二次界](step.md#一格平移)，在 $t_0\ge C_\lambda\eta$ 时 $p_1\le C A\eta^2/t_0^2\le C A$。故 (7) 适用。对任意 $N>0$，把 $\lambda$ 取得足够接近一，得到
$$
  \Pr_{P_x}\left(\log\frac{dP_x}{dP_y}>t\right)
      \le C_N A\left[(\eta/t_0)^N e^{-Nt}+e^{-c_N L}\right],
        \qquad C_N\eta\le t_0,\quad t\le c_N L .                  \tag{8}
$$
这里也允许一般向量位移，分成三个坐标步即可。沿各步取 $t/3$，按从 $P_x$ 出发第一个超过阈值的步分开。换到该步的起始律至多付 $e^t$。先在单步中用更大的 $N$，再把 $c_N L$ 的比例缩小，使第二项亦吸收此费用。交换 $x,y$ 后，对数小于 $-t$ 的事件也有同一上界。两律的有限格距等价性来自原格局部有限能量。

对 $t>c_N L$，由[整半空间的全部反向对数矩](half.md)及[真实密度的矩](nearly.md)，按[两位置的大比值尾](location-entropy.md#大比值事件)有任意固定负幂上界。对共同后处理，似然的正部 $p$ 阶矩不增，因为 $s(\log^+ s)^p$ 凸，负部用反向的正部即可。因 $\eta\ge1/L$ 或两位置相同，且 $A\ge L^{-5}$，高尾对任意固定 $p$ 可以只付 $C_p A\eta^p$。$C_N\eta>1$ 时直接用[二次位移上界](location-entropy.md)的任意固定对数矩及同一凸性，调整常数。

取 $N>p+2$。对 $0<t\le C_N\eta$，只需以[二次位移界](location-entropy.md)的对数二阶矩乘 $(C_N\eta)^{p-2}$。其余区间积分 (8)，得 (1)。对 $s>0$，
$$
 \big|s\log s-s+1-2(\sqrt s-1)^2\big|
                       \le C(1+s)|\log s|^3 .
$$
在一附近作 Taylor，其余区间由初等上界即得。取 $s=dP_x/dP_y$，用 (1) 的三阶界得到 (2)，实际上在全部位移上均保持。

## 极限处的幂

对任意两份固定位置联合律的共同弱极限，先对固定有界连续测试传递 (7)。也可直接用 (8)，对 $P_x$ 与 $e^t P_y$ 的正部质量取上确界，连续测试足以，且该正部质量关于共同弱收敛下半连续。故 (8) 在极限中以同一上界控制正部质量，去掉 $e^{-c_NL}$ 和阈值上限。改以 $t/2$ 作门槛，得高于 $t$ 的**概率**上界，此处只需 $t\ge1$，损失至多固定倍数。两个方向都有，特别推出两律等价。低于一的对数二次项由 Hellinger 界即可。

给定 $\ell>0$，选 $N>2\ell+6$，并取 $\eta\le c_\ell$ 使 $C_N\eta$ 足够小。在 $|\log s|\le1$ 上，$s^{1+\ell}-1-(1+\ell)(s-1)\le C_\ell(\sqrt s-1)^2$，余下区域由上述指数尾积分得到 $C_\ell A\eta^N$。取 $P_y$ 期望再用 $\log(1+a)\le a$，得 (3)。这里邻域可随固定阶数缩小，并未得到某一统一位移邻域上的全阶指数矩。
