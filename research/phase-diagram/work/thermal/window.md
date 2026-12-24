# 冻结记录后的热响应区间

用[冻结场压强](frozen.md)的记号。固定三维原模型的有序点 $\beta$，原场 $H\ge0$ 沿 $T$，在 $k$ 根横轴张成的空间 $E$ 内取一根 $X$。原模型选取半径表后，在方向图中另用逆温度 $t$，且只加场 $hX$。写每点冻结压强为 $f_H(t,h)$，压强增量
$$
             P_H(t,h)=f_H(t,h)-f_H(t,0).
$$
省略 $k$。本页允许 $1\le k\le N-1$，当使用条件图的单调性时限定 $k=1,2$。研究推导，待复核。

## 结论

在 $H,h$ 充分小、$h>0$ 时置
$$
             B_H(h)=\min\{A^{3/5}h^{6/5},m h^2/H\}.
$$
第二项在 $H=0$ 取正无穷。存在 $c,C,s_0>0$ 使
$$
 \boxed{\begin{aligned}
   0\le P_H(\beta+s,h)&\le C(B_H(h)+s^2),
                                         &&|s|\le s_0,\\
   c B_H(h)\le P_H(\beta+s,h)&\le C B_H(h),
                                         &&|s|\le c\sqrt{B_H(h)}.
 \end{aligned}}                                                      \tag{1}
$$
这里及以下常数可依赖固定有序 $\beta,N$。对任一根号区间内的 $s$，按 $h$ 比较割线还给出体磁化与 $B_H(h)/h$ 同阶。$s=o(\sqrt{B_H(h)})$ 时温度变化对该增量只带来相对 $o(1)$ 的误差。

特别地在 $H=0$，令 $m_k(t)=\partial_{h,+}f_0(t,0)$，则对任意 $k$ 和 $0<|s|\le s_0$，
$$
 \boxed{\begin{aligned}
      m_k(\beta+s)&\le C |s|^{1/3},\\
     \liminf_{Q\uparrow\mathbb Z^3}
       \frac1{|Q|}\left\langle\left(\sum_{i\in Q}r_i n_i^X\right)^2
                  \right\rangle_{Q,r,\beta+s}^{\rm free}
                      &\ge c |s|^{-4/3}\quad\text{几乎处处}.
 \end{aligned}}                                                     \tag{2}
$$
有限盒二阶矩在 $h=0$ 读取。$k=1,2$ 时冻结方向图的有序阈值恰为 $\beta$，并有
$$
                  c m s\le m_k(\beta+s)\le C s^{1/3},
                           \qquad 0<s\le s_0 .                      \tag{3}
$$
下界在 $k=1$ 已有[平方振幅比较 (6)](../../../ising-to-o-n/work/phase-diagram/rotation.md#五对固定记录变温的直接推论)。下述论证将它传到冻结两根横轴的圆周图。上述阈值是给定同一张半径表时的阈值。原模型同时改变半径表的律，(3) 不包含这一变化。

## 一条共同的切线

写 $p_t(U)$ 为原 $N$ 分量模型逆温度 $t$、场长 $U$ 时的压强，$e_\beta(H)=\partial_\beta p_\beta(H)$。记
$$
     e_E=\sum_{j=1}^3\nu_H(P_E s_0\cdot P_Es_{e_j}).
$$
对 $U\ge0$，有
$$
 \begin{aligned}
   0\le{}& f_H(\beta+s,h)-f_H(\beta,0)-s e_E\\
      \le{}& p_{\beta+s}(\sqrt{U^2+h^2})-p_\beta(H)
                                  -s e_\beta(H)-(U-H)M(H).
 \end{aligned}                                                       \tag{4}
$$
给定 $E^\perp$ 上的所有坐标，在[条件表示 (5)](frozen.md#压强极限和条件表示)的指数里加入 $s$ 乘盒内 $E$ 部分的点积总和。按条件 Jensen，原来 $X$ 均值为零，故得到下界。为证上界，另加完全可见的 $E^\perp$ 部分键能改变量与 $(U-H)\sum T_i$，对数外扣回它们的均值。对剩余指数用 Jensen 去条件，按边界面积换成自由盒压强之差，合并两份能量项即得 (4)。取 $h=0,U=H$ 可见 $f_H(\cdot,0)$ 在 $\beta$ 的导数恰为 $e_E$。

在 $\beta$ 的充分小有序邻域，原图总能量每单位体积方差有一致上界，见[有序相不变量 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#三体极限和温度的一致性)。因而在 $V_0=\sqrt{U^2+h^2}\ge H$，(4) 上界至多为
$$
     C s^2 + |s|\,|e_\beta(V_0)-e_\beta(H)|
              +p_\beta(V_0)-p_\beta(H)-(U-H)M(H).
$$
这里可固定正场后在有限周期盒沿温度积分再送体极限，零场用连续性。再用[纵向方差的平方根上界](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/goldstone.md#结论)和协方差 Cauchy，
$$
 \begin{aligned}
   |e_\beta(V_0)-e_\beta(H)|&\le C(V_0^{3/4}-H^{3/4}),\\
   p_\beta(V_0)-p_\beta(H)-(U-H)M(H)
                &\le (V_0-U) M(H)+ C(V_0-H)^{3/2}.
 \end{aligned}
$$
第一式可先在任意正场区间用相应周期盒界，最后送下端趋零。取 $U=\max(H,h^{4/5})$。若 $H\le h^{4/5}$，则 $V_0\le C h^{4/5}$，$V_0-U\le C h^{6/5}$。若 $H\ge h^{4/5}$，则 $V_0-U=V_0-H\le h^2/(2H)$。两种情形下 (4) 右侧均至多是 $C(s^2+B_H(h))$。

## 两侧的温度

令 $B=B_H(h)$。上节估计给出在 $|s|\le\sqrt B$ 内，$f_H(\beta+s,h)$ 与共同仿射函数 $f_H(\beta,0)+s e_E$ 的差在 $[0,C B]$。对 $f_H(\beta+s,0)$ 同样成立，且此时上界仅需 $Cs^2$。按 $s$ 的凸性，两份扣掉该仿射函数后的压强在 $|s|\le\sqrt B/2$ 上每个左右导数绝对值至多 $2C\sqrt B$。因此
$$
        |P_H(\beta+s,h)-P_H(\beta,h)|
                     \le 4 C|s|\sqrt B .
$$
用[冻结压强 (3)](frozen.md#结论)得 (1)。给定 $s$，取 $h=K|s|^{5/3}$ 且 $K$ 充分大，$H=0$ 时便有 $P_0(\beta+s,h)\asymp |s|^2$。由 $m_k(\beta+s)\le P_0(\beta+s,h)/h$ 得 (2) 首式。

对有限自由方向盒的 $S=\sum r_i n_i^X$，由[球面 Lee–Yang 定理](../../../ising-to-o-n/work/continuity/cone-source.md)有
$$
                         \log\langle e^{h S}\rangle
                                       \le h^2\langle S^2\rangle/2 .
$$
确实 $\langle e^{z S}\rangle$ 为偶的指数型整函数，所有零点纯虚，按相反两根配对作乘积，逐因子用 $\log(1+x)\le x$。$k=1$ 用经典 Ising Lee–Yang 定理，零半径可以删去。对数除以体积送极限，以同一个 $h$ 即得 (2) 次式。

## 条件有序的起点

原磁化方向转为 $T\cos\phi+X\sin\phi$，$0\le\phi\le\pi/2$。以 $r^\phi$ 表示该态上 $E$ 的投影长度，$f^\phi(t,h)$ 表示固定此记录后的方向压强。对所有 $k$，
$$
                    \partial_{h,+} f^\phi(\beta,0)=m\sin\phi .       \tag{5}
$$
在 $t=\beta$，对给定 $E^\perp$ 的条件指数矩用 Jensen，下界为 $m h\sin\phi$。如 (4) 在 $H=0$ 取上界，补进 $U\sum T_i$，需扣的量为 $mU\cos\phi$。$\phi>0$ 时取 $U=h\cot\phi$，令 $h\downarrow0$，右导数上界也为 $m\sin\phi$。$\phi=0$ 已由 (1) 给出。

原模型 $N\ge3$ 时，[平方振幅耦合 (1)–(2)](../../../ising-to-o-n/work/phase-diagram/rotation.md#一结论)给出
$$
                r_i^0\le r_i^\phi\le e^{6\beta\phi}r_i^0
                               \qquad(\text{所有 }i).
$$
事实上只有 $X_i^2$ 改变，$E$ 中其它坐标的平方不动。$N=2$ 只有 $k=1$，所引证明在此仍可逐步使用。具体地单符号正边界恢复的上下界由[同一条件指数矩论证](../../../ising-to-o-n/work/phase-diagram/trim.md#一条件正边界读数)得出，有限窗两轴平方的先验为一维 Beta 密度，速度仍为两根条件正磁化乘积的两倍，$X_i$ 的条件均值至多 $6\beta X_i^2$。有限维流及极限步骤无需第三轴。

$k=1,2$ 时方向压强增量随各边强和各非负场单调，由符号 Griffiths 或圆周 Ginibre 在有限盒成立。$s>0$ 取
$$
             \phi=\min\left(\frac\pi2,\frac{\log(1+s/\beta)}{12\beta}\right).
$$
则 $(\beta+s)(r_i^0)^2\ge\beta (r_i^\phi)^2$，故对 $h>0$，
$$
  P_0(\beta+s,h)
         \ge f^\phi(\beta,h\sqrt{\beta/(\beta+s)})-f^\phi(\beta,0).
$$
两边除以 $h$ 后撤场，用 (5) 得 (3) 的下界。对 $t\le\beta$，由同一单调性及 $m_k(\beta)=0$ 即得 $m_k(t)=0$。
