# 由同阶距离的纯角核控制小盒内全部碰撞

**研究推导，待复核。** 用[固定物理尺度的涡线角场](../lattice/phase.md#结论) $V=V_1$。其归一与真点单极相同，但先去掉全部 Maxwell 交叉项。记 $V_+=V,\ V_-=\bar V$，普通概率矩核为 $A_{\mathbf b}(\mathbf x)$，$b_i=\pm1$。互异处
$$
  A_{\mathbf b}(\mathbf x)
        =\exp\!\left\{\frac{\pi}{e^2}
                     \sum_{i<j}\frac{b_i b_j}{|x_i-x_j|}\right\}
                         S_{\mathbf b}(\mathbf x)\ge0 ,             \tag{1}
$$
$S$ 是真实磁点矩核。$A$ 可积跨过碰撞，真点核不要求那样做。以下始终是原齐次连续律，可逐列改变质量和可微点或单侧，但质量留在紧段内。$r,L$ 用物理长度。

## 只在同阶距离上假定上界

固定 $0<p<3/2$ 和偶数 $n\ge2$。取每个 $L\ge1$ 一份齐次律及每点单位 $s_L$，$L^p s_L\ge c>0$。置
$$
                   a_L(r)=s_L(L/r)^p,\qquad1\le r\le L .
$$
假设每个固定 $\epsilon>0$ 有
$$
 \sup_{1\le r\le L}
 \frac{1}{(r^3 a_L(r))^n}
 \int_{\substack{x_i\in Q_r\\ \min_{i\ne j}|x_i-x_j|_\infty\ge\epsilon r}}
          S_{\mathbf b}(\mathbf x)\,d^{3n}x
                      \le C_{\epsilon,n},                          \tag{2}
$$
其中 $Q_r$ 为边长 $r$ 的立方，前 $n/2$ 点取正荷，后 $n/2$ 点取负荷。因平移不变只需一只立方。可只对 $r$ 大于某个固定数检验。(1) 在这一区域的指数因子两面有界，故 (2) 也可直接用 $A$。

则对所有上确界至多一、支在任意 $Q_r$ 内的测试 $g$，
$$
        \boxed{\qquad
         \|V(g)\|_{L^n}\le C_n r^3 a_L(r)
                      \qquad (1\le r\le L) .\qquad}                 \tag{3}
$$
对 $r<1$ 右边可改成 $C_n r^{3-\Delta_1}$，其中[短距指数](../lattice/index.md#级数) $\Delta_1<3/2$。特别，归一化 $L^{-3}s_L^{-1}V(g(\cdot/L))$ 在单位盒内去掉任一对点相距小于 $\delta$ 的所有位置，对第 $n$ 阶矩的影响至多
$$
                       C_n\delta^{\,3-2\max(p,\Delta_1)}
                 \qquad(0<\delta\le1).                             \tag{4}
$$
两位置可以同号。各枚磁测试也可以在不同中心的单位盒中。$n$ 在本文固定，无须 (2) 中的常数对阶数有指定增长率。

## 碰撞自举

由 (1) 的非负性，只须估计 $W(r)=\|V(\mathbf1_{Q_r})\|_{L^n}$。有界 Borel 窗可由[原格距极限的可积性](../lattice/phase.md#极限和碰撞)逼近。在固定有界的物理长度区间，用该处最近邻支配给 $W(r)\le C_n r^{3-\Delta_1}$，常数对质量紧段一致。也可用[单侧质量序](../current/unique.md)先取上端质量，再用 (1) 的比值与质量无关。

令 $\epsilon$ 充分小，为一个整数的倒数。把 $Q_r$ 分成 $\epsilon^{-3}$ 个边长 $\epsilon r$ 的小胞。凡某一对距离小于 $\epsilon r$，就有一只小胞，其同心三倍胞包含该对。非负性使得该部分可以在两枚指定腿取三倍胞、其余各腿取整盒后上估。对这份普通概率的乘积用 $n$ 槽 Hölder，不需要同号配对。由 (2)
$$
       W(r)^n\le C_{\epsilon,n}(r^3a_L(r))^n
             +C_n\epsilon^{-3}W(3\epsilon r)^2 W(r)^{n-2}.
                                                                    \tag{5}
$$
关键是第二项常数不依赖 $\epsilon$。若第一项已超过左边一半，得到所需界。否则除以 $W(r)^{n-2}$ 开方。记 $T(r)=W(r)/(r^3a_L(r))$，对 $3\epsilon r\ge1$ 得
$$
             T(r)\le C'_{\epsilon,n}
                       +C'_{n,p}\epsilon^{3/2-p}T(3\epsilon r).
$$
先选择 $\epsilon$ 使末项系数小于 $1/2$。迭代到 $r$ 在固定物理区间，那里 $a_L(r)\ge c r^{-p}$。这证明 (3)。

测量归一化单位盒的一对距离小于 $\delta$ 时，同样只需 $C\delta^{-3}$ 个小胞。由 (3) 及小于一的物理界，每只三倍胞的 $n$ 阶根除以 $L^3s_L$ 后至多 $C_n\delta^{3-\max(p,\Delta_1)}$。当 $\delta L<1$ 且 $p>\Delta_1$ 时，正是用 $(\delta L)^{p-\Delta_1}\le1$。对三倍胞大于 $L$ 的固定大 $\delta$ 直接用整盒界。其余 $n-2$ 槽只付整盒常数。这给 (4)。

## 只需一份远离碰撞检验

证明还表明 (2) 实际只需一个依赖 $n,p$ 的足够小 $\epsilon$。若改用
$$
             \limsup_{L\to\infty}\
                  \sup_{R_0\le r\le L}
$$
且 $R_0$ 可依赖 $\epsilon$，仍完全一样。$r$ 只取固定几何网格也可以。用上方相邻边长的立方控制整盒范数，在 (5) 的小胞处至多多付固定倍率；顶层单独列入 $L$ 即可。
