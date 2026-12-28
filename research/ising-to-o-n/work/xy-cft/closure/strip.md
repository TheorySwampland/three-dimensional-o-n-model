# 单条正底轨道时的逐点慢速区间

**原格研究推导，待复核。** C205 假定 W 失败。在 [C155](regular.md#附近聚点有两阶的零值) 所选的基点 $Q$ 上假定磁解析漂移 $f$ 恒零，且只有一条非磁三次正底轨道 $O$。若对称磁三次层恰好一维，首条件自动成立，因为单射及聚点集连通给出无穷多个趋向中心的实零点。允许任意多的三次激发。用
$$
      e=e_O,\quad B=4\pi\mathcal C,\quad c=B(e,e,e),\qquad
           h(t)=\mathfrak r_{+,O}(Z_t^0)/c_{+,O}
$$
其中 $e$ 是正单位和，$c_{+,O}>0$ 用 [基点行](../extended/slope.md#结论)。先不要求 $c>0$。$c$ 由[正融合](../fixed/fusion.md#结论)非负。另有 $P_{\rm m}B(e)e=0$，因为 [C139 (1)](epoch.md#结论) 中心的 $\widehat e=e_i/|e_i|\to e$，对该中心用 [C136 (7)](joint.md#按实际幅度归一) 即得。

取一段实际访问，两端各去掉 $H$ 长，余段记作 $[0,T]$，原来左端时间也趋于无穷。用当前段内的坐标记
$$
     p=p(t)=H+\min(t,T-t),\quad \tau=p^{-100},\quad
       D=D_*(t),\quad d=\langle e,D e\rangle,\quad q=d+c h/2,
       \qquad M=P_{\rm m}V,\quad X=\langle e,V\rangle,\quad v=|V|.
$$
$H\to\infty$。缩邻域列上用 $o(1)$，固定小邻域版本见末节。$P_A$ 投到 $S_{\rm m}+\mathbb R e$。时间导数均在几乎处处取。

## 结论

有共同的绝对上盖
$$
 \boxed{\begin{aligned}
       |V'+DV|&\le C v^2+C\tau,\qquad \|D'\|\le C v+C\tau,\\
       h&\ge-C\tau,\qquad |(1-P_A)V|\le o(1)v+C\tau,\\
       M&=o(v+h^2)+O(\tau),\qquad
                   X=-q h+o(v+h^2)+O(\tau),\\
       h'&=X+o(v)+O(\tau),\qquad d'=-cX+o(v)+O(\tau).
 \end{aligned}}                                                       \tag{1}
$$
给定固定 $C_0$，在 $|q|\le C_0 |h|$ 处有
$$
 \boxed{\begin{aligned}
       v&\le C_1 h^2+C_1\tau,\qquad \|P_A D\|\le C_1|h|+C_1\tau,\\
       |M'|+|X'+d X|&\le o(1)|h|v+C_1\tau .
 \end{aligned}}                                                       \tag{2}
$$
后面还可在 $|q|\ge C_0 h$、$h\ge0$、$C_0>0$ 时用 (1) 得 $v\asymp |q|h$ 至加性 $O_{C_0}(\tau)$。$h<0$ 时 $v=O(\tau)$。

## 让上盖只回看到对数附近

以下混合距离记成 $D^{\rm mix}_j$，尺度参数写成 $r$，与上面的 $d$ 分开。按 [C137](hull.md#时间权) 取 $N=1,\ \rho=2,\ \gamma=1$，固定 $0<\eta<1/10$ 充分小，在所有实际报告时刻取
$$
          A_j=\max\{D^{\rm mix}_j,w_j^{1/(1+\eta)}\}.
$$
以当前 $t$ 的最近报告时刻 $i$ 为中心，在 $|j-i|\le c_0 p$ 读数，$c_0>0$ 足够小。即使这些时刻已过 $[0,T]$，仍在原段深处。这里原时间至少为 $c_1 p$，原段端距亦至少为 $c_1 p$，尾小于 $p$ 的任意固定负幂。固定 $L_0=1000$。选趋于零的 $\lambda>0$，使
$$
 \begin{gathered}
       \lambda^{-1}\le (\log p)^{1/3},\qquad
       \lambda^{-1}\le(\log(\mathrm e/\max_j A_j))^{1/3},\\
                 \sup(\|D\|+v)=o(\lambda)
 \end{gathered}
$$
在上述窗口成立。报告步为固定的 $\ell$，故末式也可按步用。设
$$
      r=\max\left(p^{-L_0},
                   \max_{|j-i|\le c_0p}A_j e^{-\lambda|i-j|}\right),
                            \qquad \mathscr L=\log(\mathrm e/r).
$$
在任意固定倍数 $\mathscr L$ 步内有 $A_j\le r^{1-o(1)}$，由 [Z75 (2)](../sixshell/summation.md#对同一份参照取折扣峰) 得到同一份正参照的混合距离上盖 $r^{1-o(1)}$。$w_j\le r^{1+\eta/2}$。如为更高带重取较小的速度折扣指数，由更大固定倍数对数段及其外部指数尾可保留此上盖，必要时改用 $\eta/3$。所需余量都远大于 $\mathscr L$。因此 [C134](matching.md#结论)、[C135](speed.md#结论)、C136 以及 [C202 (1)](envelope.md#只用绝对上界的计费) 都可在此使用。最后一项只须用 $A_j\le r^{1-o(1)}$ 及共同上盖，其计费不需要代数折扣式。

除去 $r=p^{-L_0}$ 的情形，设最大位置为 $k$，$b=A_k$。有
$$
      |k-i|\le L_0\lambda^{-1}\log p=o(p),\qquad
               A_j\le b e^{-\lambda|j-k|}\quad(j\text{ 在 }i,k\text{ 之间}).
$$
$k$ 本身的任意固定倍数 $\log(\mathrm e/b)$ 窗口同样可用 $b$ 作上盖。分两种情形。

* 若 $b=w_k^{1/(1+\eta)}$，由[真实速度方程](../extended/matrix.md#结论)，$v_k\ge c_2 b^{1+\eta}$，且 $|v'|\le o(\lambda)v+O(p^{-4L_0})$。积分到 $i$ 后再到 $t$，故
  $$
                  v(t)\ge c_3 r^{1+\eta}.
                                                                    \tag{3}
  $$
  确实从 $k$ 到 $i$ 至多损失 $\exp(o(\lambda)|k-i|)$，加性误差仍可压到 $p^{-2L_0}$。
* 若 $b=D^{\rm mix}_k$，则 [C137 (5) 的峰心论证](hull.md#两种峰)给 $|e_k|=b^{1+o(1)}$。此处核实余量。按 $f=0$，$x_k=z_k$，共同窗口上的柱步为 $O_\epsilon(b^{2-\epsilon})$，在 $k$ 本身混合距离正是 $b$。取见证时可让对角列中需要的窗口倍数 $C$ 趋于无穷足够慢，使 $\lambda C\to0$ 及 $C\le\log(\mathrm e/b)$。则整段仍有 $A_j\le b^{1-o(1)}$，相邻步差按 C135 以 $O(b^{1+\eta/2})$ 计，用共同参数 $b$ 逐步读。故从该见证向 $k$ 的求和仍只付 $o(b^{1+\eta/3})$。按 [C139 (2)](epoch.md#正向行给沿途的共同标尺)，$h(t_k)=b^{1+o(1)}>0$。由同页的实际行微分，
  $$
             |h(t)-h(t_k)|\le C b^{1+\eta}/\lambda+O(p^{-2L_0})
                                         =o(b^{1+\eta/2}).
  $$
  在 $i$ 的 $r$ 窗口，用 C134 (5)–(6) 和 [全纯坐标 (1)](../extended/scalar.md#结论)，得到
  $$
                 h(t)=\langle e,e_i\rangle+o(|e_i|)+O(w_i)+O(r^{2+c_4}),
                  \qquad |P_{\rm hi}e_i|=o(|e_i|)+O(r^{2+c_4}).      \tag{4}
  $$
  实际固定步读数之差为 $O(w_i)+O(p^{-4L_0})$，投影多项式在一的取值趋一，二次行系数 $O(r^{-\kappa/6})$ 乘 $|e_i|=O(r^{1-\epsilon})$ 仍趋零。因 $r\le b$，(4) 给 $e_i=h(t)(e+o(1))$。再按 C137 (5) 末段直接对 $i$ 的指示用单枚高度上盖与正底中位数下盖，得 $|e_i|\le r^{1-o(1)}$，故
  $$
                    h(t)=r^{1+o(1)},\qquad r=b^{1+o(1)}.
                                                                    \tag{5}
  $$
  这一步避免要求预先固定的几何有任意小的幂损失。由 C135，$e_j/h(t)\to e$ 在 $i$ 的每份固定倍数 $\mathscr L$ 窗口一致成立，直接用共同的 $r$ 参数向两侧求和。

## 在两个速度范围读伸缩矩阵

在全段 $w(t)\asymp v(t)$ 至加性 $O(p^{-4L_0})$，固定步的速度变化为 $o(v)+O(p^{-4L_0})$。由真实矩阵式、$P_{\rm m}B(e)e=0$ 和 [正向斜率](../extended/slope.md#结论) 得 (1) 首行、激发速度及末行。

在 (3) 时有 $|e_i|\le C r^{1-\epsilon}$，故 $|e_i|^2=o(v)$。由 C136 (5)–(6) 和 $f=0$，$M=o(v)$，$|X|\sim v$。C136 (5) 还给 $v=o(|e_i|)+o(v)$，因为 $\|D\|=o(1)$。于是 (4) 在此同样适用，且 $|h|\sim |e_i|\gg v$。[真实正号 (2)](../extended/ray.md#两个实际坐标) 及全纯坐标的 $O(w)$ 误差给 $h>0$。投影到 $e$ 时，$D$ 从激发来的块按 C202 为 $O(r^{1-\epsilon})$，因激发不属本荷，乘 $|e_i|$ 后是 $o(v)$。故
$$
         X=-d\,h(1+o(1))+o(v),\qquad |d|\,h=O(v).
$$
此处在 $t_i$ 与 $t$ 之间更换 $D$ 的误差为 $O(v)$ 乘 $|e_i|$。这给出 (1)，且因 $h^2=o(v)$，(2) 所说区间在本情形不会出现。

在 (5) 时由 [C168 (2)](normal.md#结论) 在本窗口可得
$$
        P_{\rm m}D e=o(h),\qquad
                    \|P_A D P_{\rm hi}\|=O(h).
                                                                    \tag{6}
$$
第一式使用 $P_{\rm m}B(e)e=0$。同一论证的适用范围见 [C199 的计数](every.md#计数和带权表)，这里已给每份对数窗口的共同方向和上盖。对 C136 (5)、(7) 用 (4)–(6) 得
$$
         M=o(v+h^2),\qquad X=-d h(1+o(1))-\tfrac c2 h^2+o(v+h^2).
$$
于是 $|d| h\le C(v+h^2)$，得 (1)。若 $|q|\le C_0 h$，则 $v\le C_1 h^2$。由 $|V'|\le o(1)v+O(p^{-4L_0})$，在任意固定倍数 $\mathscr L$ 窗口有 $w_j\le r^{2-o(1)}$。用 [C153 (1)](jacobian.md#两种导数精度) 及 $\widetilde F=0$ 得 $\|P_{\rm m} D P_{\rm m}\|\le C_\epsilon r^{2-\epsilon}=o(h)$。这在换回 $t$ 时只再付 $O(v)$。结合 (6) 和激发速度界即得 (2)。

最后若 $r=p^{-L_0}$，由 (4) 和上盖有 $|h|+v=O(p^{-500})$，(1) 直接成立。在 $|q|\le C_0|h|$ 时，$|d|=O(p^{-500})$，交叉块由 C202 亦为 $O(p^{-500})$。磁对角块用较粗参数 $r^{1/2}$ 重用 C153。实际混合距离上盖、任意固定倍对数窗口速度 $O(r^{1+\eta/2})$ 和余量均够，C151–153 的导数第一式不要求有活动下盖。因此该块也是 $O(p^{-500})$。若 $|q|\ge C_0h$ 且 $h\ge0$，(1) 的最后一份 $o(h^2)$ 可吸收到 $|q|h$ 中，得所言比较。

如 [实际对称矩阵的邻域选择](../extended/matrix.md#取对称部分与插值)，先指定 (1)–(2) 中 $o(1)$ 的小门槛、$C_0$，可固定足够小的邻域及充分晚的起始与去端门槛，使全部式子有共同上盖。若不能，沿缩邻域反例列选最坏时刻，以上窗口论证同时排除各类反例。此时实际正向行沿所有深访问仍趋零，由 [C142 (2)](endpoint.md#附近的任一深访问)，不要求把 $o(1)$ 误读为任意固定邻域内自动趋零。
