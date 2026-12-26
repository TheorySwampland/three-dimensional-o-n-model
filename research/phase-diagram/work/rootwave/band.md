# 用时间频带控制小同面场下的正交谱

研究推导，待复核。三维最近邻单位球面，固定 $N\ge3$ 和有序逆温。给 $X,Y$ 平面沿第一格轴化学势 $\mu=c r$，同面实场 $h=r^{2+\delta}$，$r\downarrow0$，$c>0$ 固定，$\delta>0$ 是充分小的固定数。取一根剩余轴 $U$，记
$$
     F_{c r,h}(x)=\langle U_0 U_x\rangle_{c r,h},\qquad
          S_c^r(p)=r^2\widehat F_{c r,h}(r p),\qquad
          A=m^2/\rho,\qquad m=m_*(\beta),\quad \rho=\rho_*(\beta).
$$
全体平面外记录的律记作 $\Lambda_{c}$，仍依赖 $r$ 和体积。$\Lambda_0$ 表示同一实场、零偏移。先取体极限。

## 结论

由[第一次逆矩 (1)](ledger.md#结论)和[剩余轴谱隙](loaded.md#一份正谱和两份导数)，$S_c^r$ 非负且在全空间一致有界，常数允许依赖 $c$。写 $p=(p_1,p')$，则对任何 $p_1\in\mathbb R$ 及 $0\le W\in L^1(\mathbb R^2)$，
$$
  \boxed{\qquad
      \limsup_{r\downarrow0}\int W(p') S_c^r(p_1,p')\,d^2p'
                  \le\frac A{p_1^2+c^2}\int W(p')\,d^2p'.
      \qquad}                                                       \tag{1}
$$
这里的系数是实际体横向振幅 $A$。本页沿时间方向得到 (1)，[分配正交场波](fine.md)再补入 $|p'|^2$ 并恢复相反方向。与[同阶偏移](yukawa.md)不同，此处 $h/r^2\to0$。

## 每个大块只付很小的熵

给定平面外记录，条件角图的偏移对数增量按[倍增 (3)](equator.md#一张真实的记录表)原样处理，保留实场 $h$ 即可。记 $\mathcal P$ 为同面联合体增压。由[无场余项向正场传递 (1)](dyad.md#结论)对任意充分小的 $\epsilon>0$ 有
$$
 \begin{aligned}
      3\limsup_{V\to\infty}\mathsf D(\Lambda_c\Vert\Lambda_0)/V
        &\le\mathcal P(2cr,h)-4\mathcal P(cr,h)+3\mathcal P(0,h)
                   \le C_{\epsilon,c} r^{3-\epsilon}.
 \end{aligned}                                                      \tag{2}
$$
这里用 $q=3-\epsilon$，$h\le (c r)^{2q/3}$。下文 $L$ 为与 $1/r$ 同阶的二次幂。以边长 $L$ 的立方块铺大周期，每块只需付 $O_{\epsilon,c}(L^\epsilon)$ 的熵。将同时测多于此数的频率。

## 一组零和测试

固定光滑紧支复函数 $a$ 于 $\mathbb R^2$，以及光滑紧支实函数 $b$ 于 $(0,1)$，两者的 $L^2$ 范数都为一。取 $L$ 使 $a_r(y)=r a(r y)$ 支在边长 $L$ 的横向方块内部，离边界至少 $c_a L$，可先平移 $a$。写 $J=\lfloor L^{2\delta}\rfloor$。在一个 $L$ 立方块里，取 $J\le j<2J$，
$$
     b_j(t)=L^{-1/2} b(t/L)e^{2\pi\mathrm i jt/L},\qquad
     w_j(t,y)=b_j(t)a_r(y),\qquad
     Z_j=\sum_{t,y}(\nabla_1 w_j)(t,y)U_{(t,y)},\qquad
     B=\sum_j |Z_j|^2 .
$$
$\nabla_1$ 为时间一步前差分。各表零延拓，支撑离切口足够远。把 $B$ 按三个坐标方向的镜射复制到大周期，得 $B_{\rm all}$。同面偏移图在时间反射并反号 $Y$ 后不变，其余两个反射本身保持图。因此每块的 $B$ 均值相同。

下面证明
$$
                \limsup_{r\downarrow0}
                      \mathbb E_{\Lambda_c} B/J\le A .              \tag{3}
$$
此处及后面的单块均值用体极限。先在大周期用相对熵变分，以 $s B_{\rm all}$ 作测试，$s>0$ 固定充分小。在普通场 $h$ 的未归一化配分上沿各轴压到周期 $2L$，每次使用长 $L$ 段与反射段的核乘积及幂迹比较。段两端可用[高斯切口](entropy.md#两个横向压缩与时间投影)。普通分母至少为 $e^{V p(h)}$，$p(h)$ 是绝对体压强。结合 (2)，有
$$
    s\mathbb E_{\Lambda_c} B
       \le C_{\epsilon,c} L^\epsilon+
          \tfrac18\left[\log Z_{2L}(h)-(2L)^3p(h)
                     +\log\mathbb E_{2L,h} e^{s B_{\rm all}}\right].
                                                                    \tag{4}
$$
右侧的期望只在普通有场的 $2L$ 立方环面，包含八个块。由[立方体小场区间的压强 (5)](../thermal/casimir.md#与体量作差后积分)，其中的压强差至多 $C\log L$。取 $\delta$ 充分小，使 $h\asymp L^{-2-\delta}$ 落在该区间内，且 $\delta<1/1000$。

## 普通图的频带指数矩

在 $2L$ 环面上令 $Z$ 为八块的所有 $Z_j$ 分成实部、虚部的向量，维数 $16J$，$K$ 为其协方差。则
$$
           \|K\|\le C_{a,b},\qquad
                      \operatorname{Tr}K=(8 A+o(1)) J .             \tag{5}
$$
首式可直接由[周期高斯支配 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/torus.md#二块与全图之差)得到。事实上所有系数表都是边表的散度，原边表的任一线性组合的二范数至多为系数向量范数的固定倍，由一维指数的正交性和小块不交即可。因此有 $\mathbb E e^{v\cdot Z}\le e^{C|v|^2}$ 对所有实 $v$ 成立。

对 (5) 次式，记 $\Omega(q)=4\sin^2(q/2)$。每个 $\mathbb E|Z_j|^2$ 是 $\Omega(q_1)\widehat T_{2L,h}(q)$ 按 $w_j$ 的 Fourier 能量求和，$T$ 指普通横向二点。总权重为 $1+o(1)$。除了总重 $o(1)$，所有频率都满足
$$
       |Lq_1-2\pi j|+L|q'|\le\sqrt J .
$$
这是固定光滑包络的离散分部，使用最短频率代表，任意高次尾都一致。被积式处处有界于常数，仍由周期高斯支配。在上述频带，用[周期实场横谱 (3)](../thermal/casimir.md#纵向响应的离散主项)得
$$
     \widehat T_{2L,h}(q)=\frac{A}{|q|^2+\lambda h}
                                   +O(L^{4/3+O(\delta)+\epsilon_0}),
                         \qquad \lambda=m/\rho .
$$
$\epsilon_0,\delta$ 充分小时，乘 $\Omega(q_1)$ 后误差趋零，主项趋于 $A$。反射块只需改变频率符号。得 (5)。

为估计指数矩，对任意实单位方向 $v$，$\zeta v\cdot Z$ 在每点附加的场模至多 $C|\zeta|J^{3/2}L^{-5/2}$。所以在 $|\zeta|\le c h L^{5/2}/J^{3/2}$，由[实场锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)有无零点，取对数在半个圆盘内模至多 $C h L^3$。反号对称、Cauchy 估计给
$$
         \log\mathbb E e^{v'\cdot Z}
             =\tfrac12 {v'}^{\mathsf T}K v'+o(1)
                           \qquad (v'\text{ 实},\ |v'|\le L^{2\delta}),
$$
因为四阶起的尾至多 $C hL^3 (C L^{2\delta}J^{3/2}/(h L^{5/2}))^4=o(1)$。用标准实高斯 $G$ 代 $v'=\sqrt{2s}\,G$。在截断以外，以上全域次高斯界使积分至多 $e^{CJ-c_s L^{4\delta}}$，取 $s$ 足够小。因此
$$
   \log\mathbb E_{2L,h}e^{s B_{\rm all}}
        \le -\tfrac12\log\det(I-2sK)+o(1)
        \le (8 A+o(1))s J+C s^2 J .
$$
代回 (4)，取 $\epsilon<2\delta$，先送 $r\downarrow0$ 再送 $s\downarrow0$，证得 (3)。

## 从读到的时间频带降到偏移尺度

在固定横宽柱上给剩余轴乘横向 Fourier 波，归一时间转移的正谱与[剩余轴隙](termination.md#结论)给
$$
    \widehat F_{cr,h}(q_1,q')=
                  \int\frac{2\sinh E\,d\sigma_{q'}(E)}
                         {2(\cosh E-1)+\Omega(q_1)},
                 \qquad E\ge c r .
$$
该式的比较可传到全格，固定正场时有[局部极限和指数尾](biased.md#局部收敛与指数尾)。由[谱质量 (1)](ledger.md#结论)，总有 $0\le S_c^r\le C_c$。令 $v=r p_1$，$z=2(\cosh(c r)-1)$。凡 $\Omega(q_1)\ge\Omega(v)$，有
$$
      \Omega(q_1)\widehat F_{cr,h}(q_1,q')
         \ge\frac{\Omega(q_1)}{z+\Omega(q_1)}
                          [z+\Omega(v)]\widehat F_{cr,h}(v,q').
$$
左边按 $|\widehat b_j(q_1)|^2 dq_1/(2\pi)$ 积分，前述频带的总权重仍为 $1+o(1)$，且 $\Omega(q_1)/z\to\infty$ 一致。再按 $|\widehat a_r(q')|^2d^2q'/(2\pi)^2$ 积分，左端就是 $\mathbb E_{\Lambda_c}|Z_j|^2$。因此 (3) 给
$$
    \limsup_{r\downarrow0} (c^2+p_1^2)
        \int_{\mathbb R^2} S_c^r(p_1,p') |\widehat a(p')|^2
                                          \frac{d^2p'}{(2\pi)^2}
                    \le A.
$$
这里 $r\widehat a_r(rp')$ 在基本格频区外补零，按二范数趋于 $\widehat a$，用 Riemann 和及 Parseval 即可。最后以光滑紧支函数的 Fourier 变换在二范数逼近 $\sqrt W$ 并用 $S_c^r$ 一致有界，得 (1)。
