# 原格方向测度在高频上的集中

**条件定理，研究推导待复核。** 沿用[局部方向测度](meter.md)和[半波极限](half-wave.md)的条件。以下高频极限用的仍是固定能量上实现平移的同一测度。测量本身与输入频率无关，也不用总能量作分母。对任意连续角函数取得全部有限次乘积，二次角矩的首项给光线上的无迹守恒张量。

## 结论

取 $D_r=(-r,r)^2$，$U=D_{r-\delta}$，$W=D_{r+\delta}$，$0<\delta<r/4$。在[测度构造 (2)](meter.md#原格定理)中取支撑于 $|t|<\delta/8$ 的充分短时间窗。用 $\widehat M(g)$ 表在所有物理带的极限作用，$\widehat M(g;T,y)$ 表在时间 $T$、空间 $y$ 的平移。记
$$
     \mathcal M(g;f)=\frac1{|D_r|}\int f(T,y)\widehat M(g;T,y)
                                                        \,dT\,d^2y ,
$$
其中 $f$ 为光滑紧支实函数，$g$ 为圆周上的连续实函数。也允许固定实时间只积空间。记
$$
          s(g;f)(x,k)=|k|\,g(k/|k|)
                      \int f(T,x+T k/|k|)\,dT.                      \tag{1}
$$
固定时间情形相应省去时间积分。

用[半波输入](half-wave.md#频带) $J=jW_\beta$，$\beta$ 为正半轴上紧支光滑的剩余能量轮廓，$\chi$ 为正半轴上紧支光滑频带，$D_0=-i\nabla$。对任意预先固定的测量表，按[空间 Fourier 量子化](symbol.md#局部读数与目标)有
$$
 \boxed{\quad
  \limsup_{r\downarrow0}\limsup_{\delta\downarrow0}
  \limsup_{N\to\infty}\limsup_{\tau\downarrow0}
   \left\|\prod_{i=1}^{l}(\tau\mathcal M(g_i;f_i))\,
                          J\chi(\tau|D_0|)
      -J\,\mathrm{Op}_\tau
                 \left(\chi(|k|)\prod_{i=1}^{l} s(g_i;f_i)\right)
          \right\|=0 .
 \quad}                                                             \tag{2}
$$
范数从整个空间 $L^2$ 到全部物理带极限空间。故可另张量任意恒等。每个 $r,\delta,N$ 只选一份方向测度，格距极限在一切所示极限之前。对每个固定 $\tau$，使用有限物理带核心上的实际作用，任意多次作用可先用跨带估计再撤去中间物理带截止。

特别地，$g(n)=v_\mu v_\nu$，$v=(1,n)$ 时，(1) 是
$V_\mu(k)V_\nu(k)/|k|$ 乘光线积分，$V(k)=(|k|,k)$。故有[同一守恒关系](symbol.md#局部读数与目标)，允许任意重叠时空窗及任意其它固定次数的方向测量。更一般地，
$$
                 s(g;\partial_T f)+\sum_{i=1}^2 s(n_i g;\partial_i f)=0 .
$$
固定 $\tau$ 以前没有对 $\widehat M(g)$ 施加任何频率截止。公式的 $\tau$ 是将能量换成输入的频率单位。

## 零阶与一阶的输入

先取 $T=0$。写 $\chi_0(k)$ 为支在某一固定紧环带内的任意光滑乘子，
$$
        B=J\chi_0(\tau D_0)\psi ,
$$
$\psi$ 支在 $D_{r-2\delta}$ 内，或支在 $\overline D_{r+2\delta}$ 外，外侧允许无穷远恒为常数。均取 $|\psi|\le1$。在内侧，
$$
 \begin{split}
          \tau\widehat M(1)B
               &= J (|k|\chi_0)(\tau D_0)\psi+o_{\rm op}(1),\\
          \tau\widehat M(n_i)B
               &= a_N J (k_i\chi_0)(\tau D_0)\psi+o_{\rm op}(1),
                \qquad a_N=(1-1/N)^2 .                              \tag{3}
 \end{split}
$$
在外侧两式左端为 $o_{\rm op}(1)$。这里及下文先固定 $r,\delta,N$ 再送 $\tau\downarrow0$。

确实，用[测度零阶与一阶 (2)](meter.md#原格定理)，剪裁误差已在物理带极限消失，余下是三分量的真实小时间平移平均以及常数。内侧输入经 $e^{-it\widehat H}$ 后，其单磁空间表示只需将 $\beta(l)$ 换成 $e^{-itl}\beta(l)$，再对空间输入施行 $e^{-it|D_0|}$。当 $|t|\le\delta/8$，半波核在原支撑的 $\delta/4$ 邻域以外为任意幂小的算子范数，因[核的非驻相分部](half-wave.md#实现任意紧时间窗)在此处有固定余量，用核的绝对行和即可。可再插一个稍宽的频带，恒一于原频带附近，故可在该空间邻域后用[内外两侧公式](symbol.md#内外两式和空间积分)，包括整块外部。紧族轮廓对这段时间一致，得到 (3)。

## 方向投影

取 $P=\mathbf1_{\tau\widehat H\le M}$，$M$ 稍大于 $\chi_0$ 支撑的最大半径，故 $PB=B$。在 $P$ 中定义列算子
$$
          L u=\big((\tau P\widehat L_jP)^{1/2}u\big)_j
$$
并在 $1-P$ 上置零。$\widehat L_j$ 表[原格测度](meter.md)在方向 $n^{(j)}$ 上的质量。记 $\mathbf n_i$ 为列空间中按各自方向第 $i$ 坐标的对角乘子，则
$$
          L^*g(\mathbf n)L=\tau P\widehat M(g)P,\qquad
          \limsup_{\tau\downarrow0}\|L\|^2\le M.
$$
最后一步用 $\widehat M(1)\le\widehat H+C_{r,\delta,N}$。

在输入空间上取 $q_i$ 为实 Fourier 乘子，频率 $\tau p$ 在 $\chi_0$ 支撑邻域上时等于 $p_i/|p|$，其余处取平滑紧支截止，满足 $\sum_i q_i^2\le1$。写 $B_K=J(|k|\chi_0)(\tau D_0)\psi$。则在内侧，
$$
          L^* L B = B_K+o_{\rm op}(1),\qquad
          L^*\mathbf n_i L B=a_N B_K q_i+o_{\rm op}(1).
$$
这是 (3) 加上 $[q_i,\psi]=O_{\rm op}(\tau)$。又 $[B^*B_K,q_i]=O_{\rm op}(\tau)$，因为 $J^*J$ 在空间上是有界 Fourier 乘子，见[半波 (1)](half-wave.md#频带)。因此
$$
  \begin{split}
     &\sum_{i=1}^2(\mathbf n_i L B-LB q_i)^*
                          (\mathbf n_i L B-LB q_i)\\
     &= B^* L^* L B+\sum_i q_i B^* L^* L B q_i
               -2\Re\sum_i B^*L^*\mathbf n_i L B q_i\\
     &= 2(1-a_N) B^* B_K +o_{\rm op}(1).                            \tag{4}
  \end{split}
$$
这里 $\Re$ 为取自伴部。未把 $L$ 本身近似成位置乘子。第一项已是正型，因而它控制全部角方向的误差。

给定固定角多项式 $g$，用 (4) 逐个把 $\mathbf n_i$ 推到 $B$ 的右端，得到
$$
 \limsup_{\tau\downarrow0}
       \big\|\tau\widehat M(g)B
               -J (|k|g(k/|k|)\chi_0)(\tau D_0)\psi\big\|
                      \le C_g\sqrt{1-a_N}.                          \tag{5}
$$
确实先在输出带 $P$ 上乘 $L^*$，再用零阶公式和换序。$1-P$ 的输出由[测度跨带界 (1)](meter.md#原格定理)趋零，因为 $\beta$ 紧支、$M$ 有严格余量。常数可依赖频带和 $\beta$ 的范数。外侧直接由 $L^*LB=o_{\rm op}(1)$ 知 $LB=o_{\rm op}(1)$，故任意有界 $g$ 的输出趋零。内侧的一般连续 $g$ 用角多项式一致逼近，只须取 $N$ 后继极限，界 $\limsup\|L\|^2\le M$ 与 $N$ 无关。

## 空间、时间及任意次序

对固定 $r,\delta$ 的分割，先取 $N$ 后继极限，把 (5) 用于内侧及外侧。变动实际测试中心 $y$ 时，误差由共同平移一致。剩余部分支在矩形边缘宽 $O(\delta)$ 的环上。由 $P$ 内的范数界和输出带余项，该部分对单位输入 $v$ 的代价在先送 $\tau$ 的上极限中至多
$$
       C\|f(T,\cdot)\|_2 |D_{r+3\delta}\setminus D_{r-3\delta}|^{1/2}/|D_r|.
$$
这是用[空间分割的 Cauchy 估计](symbol.md#内外两式和空间积分)，$C$ 可取与 $N,\delta$ 无关。时间平移再按半波公式，空间符号变为 $x+T k/|k|$，由[固定实时间的 Fourier 换序](symbol.md#固定实时间与乘积)得到 (1)，先将 $f$ 在空间和均匀方窗 $\mathbf1_{D_r}/|D_r|$ 卷积。各步对 $T$ 紧集一致。

最后解释乘积中未动的算子范数。取包含所有稍宽频带的物理能窗 $\tau\widehat H\le M_0$。每一项 $\tau\mathcal M(g;f)$ 在两端都压到更大的固定窗 $M_1>M_0$ 后，范数的 $\tau$ 上极限至多 $M_1\|g\|_\infty\|f\|_1/|D_r|$。这是方向测度正性及零阶上界的直接推论。对原来的有限乘积，可以把所有中间输出也截在 $M_1$，损失在固定 $r,\delta,N$ 下趋零。具体地，在 $M_0,M_1$ 间等分 $l+1$ 段。任一步越过一个整段时，[伸缩指数界](meter.md#原格定理)的格间求和给任意幂小，允许输出乘任意固定阶 $1+\tau\widehat H$ 的幂。此前的右端由有限个固定窗控制，左端其余每项至多再用一阶图范数，故能逐步截取。平移及紧支积分不改此衰减。

在固定 $r$ 下，左端未动的各项因而可用与 $\delta,N$ 无关的上极限范数。右端产生的空间符号可按前引乘积证明补稍宽的频率截止，归纳给出 (2) 在 $f$ 换为卷积、$g$ 为角多项式时的结论。对一般连续 $g$，在固定 $r$ 时一致逼近即可。最后送 $r\downarrow0$ 时只剩通常的空间卷积近似，$g$ 的连续性已足够。此证明也说明任意不同极化的有限线性组合及额外辅助空间可用同一测量表。

(3) 只用三分量的局域实现，(4) 只用正方向测度的前两阶矩。在该高频带上，高阶角矩因此不依赖有限角离散的细节。固定能量输入没有此集中机制，特别是 (2) 仍不能代替原磁定标的应力 Ward 等式。
