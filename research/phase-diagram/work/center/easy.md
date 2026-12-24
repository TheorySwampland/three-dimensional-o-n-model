# 联合调整正场和易平面并回到自由盒

**研究推导，待复核。** 三维单位球面最近邻铁磁，固定 $N\ge4$，$\beta>0$，$m_*(\beta)=0$。在 $\beta$ 保持不变时，记加入齐次单点项
$$
                   h X+s(X^2+W^2)
$$
以后的体压强为 $P(s,h)$。$X,W$ 为两根正交坐标，$Y$ 是任一平面外坐标。$\partial_h P(0,h)=M(h)$ 是各向同性正场磁化。

## 结论

有
$$
 \boxed{\qquad
       M(h)\le C h^{1/29},\qquad
       0\le P(s,0)-P(0,0)-2s/N\le C s^{15/13},
                    \qquad 0<h,s\le1 .
       \qquad}                                                       \tag{1}
$$
这里使用[逐点撤去记录的方差估计](leave.md)，它在整个易平面区间成立。第一式将[各向同性记录熵证明](../anisotropy/modulus.md)中的两个对数省去，第二式允许将[平面偏移的交换](exchange.md)中控制两张表距离的幂次加倍。特别地，**$N\ge16$ 在每个零磁化温度，普通自由居中立方盒沿全部整数半边长在固定原点局部收敛到唯一平移不变 Gibbs 态**，详见末节。

## 各向同性轴

先取 $s=0$，写 $A(h)=\mu_{0,h}(X_0^2-Y_0^2)$，这里用[各向同性正场态](../../../ising-to-o-n/work/continuity/face.md)。有
$$
                  M(h)^4\le A(h)\le M(h)^2,
$$
由给定 $X,Y$ 平面半径后的[整数谐波](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)下界及[同号源的符号](../../../ising-to-o-n/work/center-plane/charge.md#全图的二阶符号)。并且 $A(h)=1-N\mu_{0,h}Y_0^2$。在 $M(h)>h^{1/14}$ 的开集内，取一个连通分量的任意紧子区间，有限偶周期图上对 $A_L$ 求场导数。由[方差 (1)](leave.md#易平面图上逐点撤去一枚记录)和 $\operatorname{Var}\sum X_i\le V M_L/h$，
$$
                 h|A_L'(h)|\le C h^{1/8}M_L^{3/8}+o_V(1).
$$
有限图正场磁化随场不减，收敛到连续的 $M$，故充分大图上一致满足所需前提。先积分再送图趋于无穷。若分量左端 $b=0$，$A(0+)=0$。否则 $A(b)\le M(b)^2=(b M(b))^{2/15}$。在开集以外也有 $A(h)\le M(h)^2\le(h M(h))^{2/15}$。合并并用磁化不减，有
$$
         M(h)^4\le A(h)\le
                 C\left[(hM(h))^{2/15}+h^{1/8}M(h)^{3/8}\right].
$$
分别用右端两项求解都给 $M(h)\le C h^{1/29}$。代回还得
$$
                     A(h)\le C(h M(h))^{2/15}.                       \tag{2}
$$
这里保留了实际 $h M(h)$，因后文要按这个乘积选场。

## 使两个量的乘积不再增加

取偶周期立方图，$V=L^3$，记每点对数配分为 $P_L(s,h)$，本节简记
$$
             M=\partial_h P_L,\qquad
             B=\partial_s P_L-2/N
                     = (N-2)(1/N-\mu_{s,h,L}Y_0^2).
$$
各量均在有限图上计算。取小常数 $u>0$，置 $\delta=u^{30}$。在 $0\le s\le c u^{26}$ 上令
$$
      h(s)=\min\{u^{28},\ \text{使 }h M(s,h)=\delta\text{ 的正解}\}.
$$
由有限图严格凸性及 $M(s,h)\to1$ 当 $h\to\infty$，此解唯一且光滑。实际场曲线绝对连续且 $\delta\le h(s)\le u^{28}$。在曲线上仍用 $M,B$，以点表示沿曲线的导数。后文固定 $u$，再送体积无穷，故所有场在正紧区间内。

在 $s=0$，由 (2) 和各向同性正场的一致收敛，
$$
      M\le C_0 u+o_V(1),\qquad B\le C u^4+o_V(1).
$$
第一式在 $hM=\delta$ 处由 $M^{30}\le C h M$，在截断处直接用 $M\le u^2$。第二式用 $B=(N-2) A/N$。

称 $M>u^2$ 的开集为第一段，允许有多个分量。其上 $hM=\delta$，并且
$h=\delta/M<M^{14}$。记偏导用下标。在该段上，[逐点撤去记录](leave.md)及协方差 Cauchy 给
$$
 \begin{aligned}
    0\le B_s &\le C h^{-3/4}M^{-1/4}+o_V(1),\\
    |M_s|=|B_h|&\le C h^{-7/8} M^{3/8}+o_V(1).
 \end{aligned}
$$
确实 $B_s$ 是平面半径平方总和的每体积方差；把它用平面外每根轴平方总和的方差控制即可。$M_h\le M/h$ 由空轴 $W$ 的[实场比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)与共同旋转。沿曲线有
$$
 \begin{aligned}
       \dot M&=\frac{M_s}{1+h M_h/M},&
       |\dot M|&\le C\delta^{-7/8}M^{5/4}+o_V(1),\\
       \dot B&= B_s-\frac{h(M_s)^2}{M+h M_h},&
       \dot B&\le C\delta^{-3/4} M^{1/2}+o_V(1).
 \end{aligned}                                                       \tag{3}
$$
在其余部分总有 $M\le u^2$。若从 $s=0$ 起到首次达到 $2C_0 u$，中途最后一次进入第一段后，按 (3) 的第一行磁化至多增加
$C c u^{26}\delta^{-7/8}(2C_0u)^{5/4}+o_V(1)=C'c u+o_V(1)$。
故取足够小的固定 $c>0$，在所有充分大图上全段 $M\le2C_0 u$。代回 (3)，第一段上
$$
            \dot B\le C u^{-22}+o_V(1),\qquad
            M|\dot h|=h|\dot M|\le C u^4+o_V(1).                   \tag{4}
$$
其余位置 $h=u^{28}$，所以 $\dot h=0$ 几乎处处。

## 到截断处的估计

对 $M\le u^2$ 处，使用[易块的高斯观测 (2)](../anisotropy/noise.md#二次易轴的推论)。令该文的 $U=(X,W)$，分别对两轴和同一点取值，$T=Y$。常数模式上
$$
       \mu(\bar X^2+\bar W^2)\le M^2+2M/(h V)
$$
由刚用过的协方差界和 $h\sum_j K_{ij}=M$。由此在 $s\ge V^{-1/2}$ 的截断部分，
$$
        \frac{N}{N-2}B
          =\mu(X_0^2+W_0^2-2Y_0^2)
          \le M^2+C\sqrt{s}+o_V(1)\le C u^4+o_V(1).
$$
为免在 $s\downarrow0$ 时使用不一致的误差，在 $s\le V^{-1/2}$ 上直接由 $s=0$ 控制。确实[对 $X$ 隐符号的投影估计](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)给 $B_s\le C/h$，曲线上处处有 $\dot B\le B_s$（按几乎处处理解），这段只增加 $o_V(1)$。现在从每个第一段的左端用 (4) 积分，得到整段
$$
                          B\le C u^4+o_V(1).
$$

因此
$$
  \frac{d}{ds}[P_L(s,h(s))-2s/N]
                =B+M\dot h\le C u^4+o_V(1) .
$$
初值 $P_L(0,h(0))-P_L(0,0)\le h(0)M(0,h(0))\le\delta$，终点撤场只会降低配分。取 $s=c u^{26}$，积分并送体积趋于无穷，得到 (1) 的压强上界。下界由零场的凸性及旋转不变性。

## 两份偏移间的输运与固定中心

在[两种偏移律](exchange.md#两个不同平面的倾斜)间，$V A_t$ 是同一 $Z$ 下各点各平面半径平方的一次输运距离，且
$$
               A_t=\frac{2N}{N-2}
              \big[V^{-1}\lambda_k\sum_i x_{ik}-2/N\big].
$$
取易平面恰为 $k$。由 (1) 及 $D(\lambda_k\Vert\mu)\le C V t^2$，
$$
           \limsup_V A_t\le C\left[t^2/s+s^{2/13}\right]
                              \le C' t^{4/15}
                            \qquad(s=t^{26/15}).
$$
因此[交换角配分](exchange.md#角配分的交换)的结果加强为，任意固定 $p>1$、$v=2^j p t\le1$、$j\ge0$ 整数，
$$
            f(t)\le\frac p m f(v)+ C_p t^{4/15}/v^2,\qquad
             f(t)=2g(t)/t^2,\quad m=\lfloor N/2\rfloor .
$$
故 $f(t)\le C_\nu\log^{-\nu}(2/t)$ 对 $\nu<\log m/\log(15/2)$ 成立。$m\ge8$ 时可取 $\nu>1$，即得所述固定中心结论。该方法尚未覆盖 $5\le N\le15$，也没有处理任意 Gibbs 外界。
