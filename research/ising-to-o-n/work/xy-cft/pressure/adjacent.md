# 相邻荷比的开半圆比较与带权高阶响应

**研究推导，待复核。** 将[首中算子](../kelvin/port.md)用于两份具有相同整数荷背景的图，允许预置任意实流偏移。所得压缩算子也给出高阶响应的直接上界。[端角扇形](sector.md)中的弧长上限由 $\pi/2$ 提高到 $\pi$，单腿空间连续性随之改进。

## 任意整数背景

取有限铁磁 XY 图，每个外场标签是一个不积分的端点，集合记作 $S$。同一个端点可连若干普通点。用[带荷配分](sector.md#复偏移)的 $Z$，允许全部边各有固定实流偏移，有向边的两方向因子为互逆正数。另在 $S$ 以 $u=e^z$ 再乘外端净荷的权。记
$$
 B(u)=Z(P;z),\qquad A(u)=Z(P+x;z),
     \qquad F(u)=A(u)/B(u),\qquad F_0=F(\mathbf1).
$$
$P$ 为任意内点整数荷，$x$ 为一枚普通正荷，假设 $A(\mathbf1)B(\mathbf1)>0$。把任意与普通点不接触的外端间直接因子先约掉。则 $\operatorname{osc}\arg u<\pi$ 时 $A,B$ 均无零点。此处辐角取同一开半圆中的代表。

确实按[有向边的实稳定逼近](../charge/transport.md#多个割面的上尾正关联)，各有向指数因子取 $(1+c\,v_j/v_i)^N$ 的近似，$c\ge0$ 含 $1/N$ 和实偏移。$v$ 统一表示内点角变量及外端的 $u$。乘单项式清分母后，各因子为非负实线性式的幂。内点角积分即取指定幂的系数，同点的 $P$ 只改指定次数。取系数以微分和正实边界特化实现，保持实稳定或得零多项式。所选有限荷可实现时截断足够大必非零，因为保留任一有效项即可。所得齐次多项式在所有变量在同一开半圆时非零，除回外端的单项式不变。逼近在非零外变量的紧集上局部一致。用 Hurwitz 及全正点的正值即得结论，任意可实现的 $P$ 都一样。

有实 Hilbert 空间 $\mathcal H=\bigoplus_{j\in S}\mathcal H_j$，实单位向量 $e$，正交投影 $\Pi$，$\Pi e=0$。在复化上置 $V=\bigoplus_j u_j I_j$，$[\ ,\ ]$ 是不取共轭的双线性内积。对上述开半圆有
$$
 \boxed{\begin{aligned}
      F(u)/F_0
       &= [e,V e]-[\Pi V e,(\Pi V\Pi)^{-1}\Pi V e]\\
       &= \sum_j u_j\|d_j(u)\|^2,\qquad
 d(u)=e-(\Pi V\Pi)^{-1}\Pi V e .
 \end{aligned}}                                                     \tag{1}
$$
逆只在 $\operatorname{ran}\Pi$ 上取。特别 $\arg F(u)$ 位于同一弧内。

说明[首中算子 (1)](../kelvin/port.md#无外图的分解)的改动。按外端整数荷分别写 $A(u)=\sum_r a_r u^r$、$B(u)=\sum_s b_s u^s$。展开 $a_r b_s$，两份内点物理源为 $P+x,P$。差方向仍只留一枚 $x$，和方向的源多 $2P$。前者从 $x$ 走到第一枚外端 $j$ 后停，披露该段和另一方向。和方向在该段额外的实流偏移权为正，放到共同测度中。余下两份在相同的削弱图上，实流偏移仍相同，原证明中的共同内点荷 $q$ 改成 $P+q$。故仍有
$$
             a_r b_s=\sum_{j\in S}
                   \int c_\lambda(r-e_j)c_\lambda(s)\,d\nu_j(\lambda)
$$
的正分解，$e_j$ 在此处表示第 $j$ 个坐标的单位表。各表允许负整数，移位不改绝对收敛。由有向边重数的指数级数，此式可乘任意实指数权后求和。

令 $\mathcal H_j=L^2(\nu_j)$，
$d_j(u)(\lambda)=\sum_s c_\lambda(s)u^s/(B(u)\sqrt{F_0})$。
于是对全正 $u,w$ 有
$$
               F(u)/F_0=[d(w),Vd(u)] .
$$
特别 $e=d(\mathbf1)$ 为单位向量。令 $\Pi$ 投到所有 $d(w)-e$ 的闭线性张成，则 $\Pi Vd(u)=0$，且 $d(u)-e$ 落在投影空间中。由实指数权可和性，向量也能在开半圆域中全纯延拓，上述恒等式与线性关系保持。取 $w=\bar u$ 给第二个表达式。共同旋转后 $V$ 的实部严格正定，压缩算子及其伴随均有统一下界，所以可解出 $d(u)$，得到 (1)。

## 一枚外端的费用

令 $\pi_j=\|e_j^{\,\mathcal H}\|^2$，上标表示 $e$ 的分量。对 $\operatorname{osc}\arg u<\pi$ 先共同转动至各 $\Re u_j>0$。有
$$
 \boxed{\quad
   \left(\sum_j\frac{\pi_j}{\Re u_j}\right)^{-1}
       \le \Re (F(u)/F_0)
       \le |F(u)/F_0|
       \le \sum_j\frac{\pi_j|u_j|^2}{\Re u_j}.
 \quad}                                                            \tag{2}
$$
首式对 $[e,d(u)]=1$ 用带权 Cauchy 和 (1)。末式对 $[e,Vd(u)]$ 用同一方法，其模平方至多为右端乘 $\Re(F(u)/F_0)$。特别若 $|u_j|=1$ 且辐角在 $[-d/2,d/2]$，则下界至少 $\cos(d/2)$，上界至多 $\sec(d/2)$。

置 $f(t)=\log F(e^t)$。对任意实表 $b$，$D_b f(0)=\pi b$。写 $b$ 也为分块乘算子。由 (1) 的二阶项及高阶余量，
$$
 \boxed{\begin{aligned}
     D_b^2 f(0)&=\operatorname{Var}_\pi b-2\|\Pi b e\|^2,\\
     |D_b^k f(0)|&\le k!\,C^{k}\operatorname{Var}_\pi b\,
                        (\operatorname{osc} b)^{k-2}
                                         \qquad(k\ge2).
 \end{aligned}}                                                     \tag{3}
$$
具体地，对 $b$ 减去 $\pi b$，不改高阶量。$\zeta$ 复且 $|\zeta|\operatorname{osc} b<c$ 时，$V=e^{\zeta b}$ 的压缩逆范数至多二，$\|\Pi V e\|\le C|\zeta|\sqrt{\operatorname{Var}_\pi b}$，且 $|[e,V e]-1|\le C|\zeta|^2\operatorname{Var}_\pi b$。代入 (1)，再取对数，Cauchy 即得。常表直接由一次齐次性处理。重新选定初始实流偏移给任意实 $t$ 处的同一结论，$\pi$ 随之改用当前位置的分配。

## 空间连续性

在[带其它磁腿的移动 (4)](sector.md#带其它磁腿的移动)全部格点假设下，现在允许
$$
                 0\le d<\pi,\qquad
                 0<\eta<(1-d/\pi)\eta_0 .
$$
确实该证明在实流偏移一侧不变。对任意 $d_0<\pi$，逐枚加正荷用 (2)，逐枚加负荷取倒数用同式。由此[复上界 (3)](sector.md#实偏移的逐单位开段)中可取 $B(d_0)=\sec(d_0/2)$。中性且无场端的连通分支仍先独立处理。三线定理及 Cauchy 的证明相同，只将 $d_0$ 的上限改成 $\pi$。这仍不包括覆盖整圈的任意外角。
