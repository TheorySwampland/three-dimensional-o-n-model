# 高扭转通量下释放两枚端角

**有限图推导，待复核。** 只用 [Lee–Yang 端角乘积](../../lee/phase/angle.md)及[双流实相位与四阶恒等式](../../continuity/cumulant.md)。不要求 W 或 H。与[两图换荷](current.md)的记号相接，先把两端都钉在零角，此时两端间的整数净荷 $N$ 自由。把两枚端角分别积分，就只留 $N=0$。也可留任意给定的整数荷 $n$。端角所接的内部边在释放后仍然保留。

## 结论

有限铁磁 XY 图只有两枚端角，可接任意非负强度。固定参考向，$I$ 是各边的整数净流向量，除端点外处处守恒。$N$ 取第一端的净流出，$T=\mathbb E N^2\ge1$，$p_n=\Pr(N=n)$，$\mathbb E_n$ 表相应条件期望。任取实边权 $A$，记
$$
 Y=A\cdot I,\quad \alpha=\mathbb E[YN]/T,\qquad
 L=Y-\alpha N,\quad W_L=\mathbb E L^2,\quad
 M_L=(\mathbb E L^4)^{1/2},\quad
 \delta_L=W_L-\mathbb E_0 Y^2 .
$$
$W_L$ 是以总端荷为一维变量的 Schur 补。$C$ 为绝对常数。有
$$
 \boxed{\begin{aligned}
 0&\le\delta_L\le C T^{-1/2} M_L,\\
 p_n|\mathbb E_n L^2-W_L|&\le p_0\delta_L,\\
 p_n|\mathbb E_n Y-\alpha n|
            &\le C p_0 (|n|/T)\sqrt{\delta_L}.
 \end{aligned}}                                                    \tag{1}
$$
还可直接用第二行于未消去总荷的 $Y$，将 $W_L,\delta_L$ 换成
$\mathbb E Y^2,\mathbb E Y^2-\mathbb E_0Y^2$。$p_n/p_0$ 恰是两端自由图的 $n$ 次谐波。对每个固定 $b<\infty$，当 $|n|\le b\sqrt T$ 且 $T$ 充分大时，$p_n/p_0\ge c_b>0$。

只给二阶矩预算 $W_L\le b$ 时，还有
$$
      p_n|\mathbb E_n e^{\mathrm i L}-\mathbb E e^{\mathrm i L}|
                      \le C_b p_0 T^{-1/4}.                       \tag{2}
$$
即在 $|n|=O(\sqrt T)$ 范围，扣除回归项后可在任意固定组二阶矩有界的线性读数上比较特征函数。(2) 没有总变差结论，也不要求该组读数本身有高斯极限。

## 端角的宽度

对实线性电流读数 $X$，记 $D(X)=-\log\mathbb E e^{\mathrm i X}$，有限图相位配分严格正。以下写 $D(t)=D(tN)$、$\phi(t)=e^{-D(t)}$，下标 $L,N$ 表相应方向导数。记 $V$ 是流的协方差型。由[实相位比较 (3)](../../continuity/cumulant.md#四阶张量)有
$$
       0\le D(X),\qquad D''(X)\preceq V.
$$
特别地 $D(X)\le V(X,X)/2$，且
$|D'_Y(X)|^2\le 2V(Y,Y)D(X)$，最后一式由沿 $Y$ 作二次上界后取极小值得到。因而 $\sqrt D$ 在半范数 $\sqrt V$ 下有 Lipschitz 常数 $1/\sqrt2$，可先对 $\sqrt{D+\epsilon}$ 积分。

由[端角乘积 (3)](../../lee/phase/angle.md#相对转角的零点)，$\phi$ 是
$\prod_j(1-u_j(1-\cos t))$ 的紧集极限，$0<u_j\le1/2$，$\sum_j u_j\to T$。故
$$
 \begin{aligned}
    &D(t)\ge c Tt^2 &&(|t|\le\pi),\\
    &D(t)=Tt^2/2+O(Tt^4),\quad
      0\le T-D_{NN}(t)\le CT t^2 &&(|t|\le1),\\
    &D'(t)\ge T\sin t &&(0\le t\le1).
 \end{aligned}                                                     \tag{3}
$$
逐因子可在 $[-1,1]$ 上对负对数作四阶导数界 $C u_j$。记 $\int$ 为 $[-\pi,\pi]$ 上归一化积分。Fourier 反演给 $p_n=\int\phi(t)e^{-\mathrm i nt}$，所以 $p_0\asymp T^{-1/2}$，且
$$
        \sup_{n\in\mathbb Z}
        \left|\sqrt{2\pi T}\,p_n-e^{-n^2/(2T)}\right|=O(T^{-1}).
$$
这是在 $|t|\le1$ 用 (3) 比较两个指数，余区用高斯界积分。

## 释放的精确缺额

沿 $L$ 作两次导数，有
$$
     H_L(t)=W_L\phi(t)-\mathbb E[L^2 e^{\mathrm i tN}]
       =\phi(t)\big(W_L-D_{LL}(t)+D_L(t)^2\big)\ge0,\qquad
     \int H_L=p_0\delta_L.                                        \tag{4}
$$
任一系数绝对值不超过零阶系数，立即得 (1) 的第二行，推导也可用于 $Y$。又因 $V(L,N)=0$，半正定性给
$$
        |D_{LN}(t)|^2\le (W_L-D_{LL}(t))(T-D_{NN}(t)).
$$
$D_L(0)=0$。取 $0\le t\le1$，得
$$
         |D_L(t)|\le C\sqrt T\int_0^t u\sqrt{W_L-D_{LL}(u)}\,du .
$$
反演 $p_n\mathbb E_n L$ 的绝对值至多 $\int\phi |D_L|\,|\sin nt|$。在上段用 $|\sin nt|\le|n| t$ 与
$\int_u^1 t\phi(t)\,dt\le C\phi(u)/T$，交换积分后该段至多
$$
   \frac{C|n|}{\sqrt T}
   \int_0^1 u\phi(u)\sqrt{W_L-D_{LL}(u)}\,du
          \le C\frac{|n|}T p_0\sqrt{\delta_L}.
$$
末步用 (4) 和 $\int t^2\phi\le Cp_0/T$。负半轴相同，余区对 $\phi D_L^2$ 用 (4)，另一因子用 $\int_{|t|>1}\phi\le C p_0 e^{-cT}$。$n=0$ 用反向对称。得到 (1) 的第三行。

## 余项趋零的速度

取[双流四阶恒等式](../../continuity/cumulant.md#共同无向图)中的合并无向重数 $m$、条件和向读数 $S$。写
$$
          R=\mathbb E[L(S)^2\mid m],\quad
          U=\mathbb E[e^{\mathrm i tN(S)}\mid m].
$$
这里 $L,N$ 均作为线性型作用在和流上。给定 $m$，和向、差向独立同分布。故
$$
 \begin{aligned}
  \mathbb E R&=2W_L,\qquad
        \operatorname{Var} R=2\kappa_4(L),\\
  \mathbb E U&=\phi(t)^2,\qquad
        \operatorname{Var} U=\phi(2t)-\phi(t)^4,\\
  \operatorname{Cov}(R,U)&=2\phi(t)^2(D_{LL}(t)-W_L).
 \end{aligned}
$$
末式是对 $\exp[-D(tN+sL)-D(tN-sL)]$ 在 $s=0$ 取负二阶导数并减去均值乘积。给定 $m$ 仍可全反向，故 $U$ 实。若 $|t|\le T^{-1/4}/2$，由 (3) 得
$\phi(2t)/\phi(t)^4-1\le CT t^4$。Cauchy 给出
$$
 0\le W_L-D_{LL}(t)\le C M_L\sqrt T\,t^2,\qquad
        D_L(t)^2\le C M_L T^{3/2} t^6.
$$
第二项用上一节的混合导数界积分。将这一区间上的 (4) 积分得至多 $C p_0 M_L/\sqrt T$。

余区始终有
$$
      |\mathbb E L^2 e^{\mathrm i tN}|\le C M_L e^{-cD(t)} .
$$
$M_L=0$ 平凡。否则取 $\lambda^2=e^{-D(t)/8}/M_L$，上述期望与
$$
    \lambda^{-2}\left(2\phi(t)-e^{-D(tN+\lambda L)}
                                      -e^{-D(tN-\lambda L)}\right)
$$
相差至多 $C\lambda^2 M_L^2$，由余弦四阶余项即得。由 $\sqrt D$ 的 Lipschitz 界，
$D(tN\pm\lambda L)\ge D(t)/2-C$，得到所列估计。由 (3) 此区间的积分至多 $C p_0 M_L e^{-c\sqrt T}$。合并即证 (1) 第一行。

## 沿总荷方向的特征函数

记 $\widehat N=N/\sqrt T$，
$F(X)=V(X,X)/2-D(X)$，则 $F$ 凸，$0\le F(X)\le V(X,X)/2$，且
$|F'_X(X)|\le2V(X,X)$。取 $a=T^{1/4}$，由 (3) 得 $F(\pm a\widehat N)\le C$。在 $X$ 处用支撑超平面比较这两点，得到
$$
       |F'_{\widehat N}(X)|\le C T^{-1/4}(1+V(X,X)).
$$
沿 $X=L+v\widehat N$ 积分，同时也取 $L=0$，得
$$
 \left|D(L+v\widehat N)-D(L)-D(v\widehat N)\right|
          \le C T^{-1/4}|v|(1+W_L+v^2).
$$
因 $V(L,\widehat N)=0$，二次型部分完全消去。对 $|v|\le\pi\sqrt T$，由 (3) 与 $\sqrt D$ 的 Lipschitz 界，左侧作差的两个非负指数参数各至少 $c v^2-CW_L$。故对应两个负指数函数之差在 $v$ 上的绝对积分至多 $C_b T^{-1/4}$。反演并换回 $t=v/\sqrt T$ 给 (2)。

## 应用的范围

若在一列图上 $T\to\infty$，任意实线性组合 $Y$ 皆有一致四阶矩预算，则 $L$ 也有该预算，因为 (3) 给 $\mathbb E N^4=3T^2+O(T)$，且 $\alpha^2 T\le\mathbb E Y^2$。于是把两端分别释放后，流协方差等于原协方差减去秩一回归项，另有 $O(T^{-1/2})$ 的半正定损失。若只作 $N=1$ 的净向读取，(1) 的误差是 $O(T^{-5/4})$。这里没有把一整片接到同一枚端角的接线释放成逐点自由。后一步可能有多个模式损失，不能由只释放两角直接推出。
