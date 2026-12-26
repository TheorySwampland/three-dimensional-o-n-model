# 两条真实场路上依次保留横向核

**条件原格推导，待复核。** 取三维最近邻零场自由 XY 的 $\beta_\chi$，假设[全格距非零磁极限 W](../normalization.md)与[标准柱曲率 H](../../os/vector/twist.md)。记 $\Lambda_L(r),\Lambda_{\le s}$ 为[普通桥命中常数 (1)](../wire/hard.md#普通桥的命中常数反控硬端响应)，$L$ 是一次取定的充分大常数。记 $g_s=a_s^2$ 为全格复二点的轴值，$b_s$ 为全格二荷二点轴值的平方根，$\Gamma_s=s^3b_s$。给定有限原格自由子图，$Q_{Ls}$ 内完整，外部可任意删弱键与振幅。$x,y$ 在 $Q_{Ls}$ 外，$\mu_{xy}$ 为质量等于复点积二点的普通桥。写
$$
           H_0=\Gamma_s^{-1}\int T_{Q_{10s}}\,d\mu_{xy}.
$$
允许同点、外端有任意非负权及带实际振幅。

## 结论

设纵场 $h\ge0$ 支在 $Q_s$。用 $K_h,\mu_{xh,h},W_h$ 表[真实横色核、到场实路及两条指定配偶](../wire/field.md)。$C_h$ 为同图中的复荷矩。$F$ 是 $Q_{8s}$ 的均匀概率。取固定 $\theta,\epsilon>0$，令 $M=\Lambda_{\le\theta s}$。有
$$
 \boxed{\begin{aligned}
     W_h(xF\mid yh)
         &=\int K_{p,h}(x,F)\,d\mu_{yh,h}
                            \le C_{\epsilon,\theta}a_s M^{1/2+\epsilon}H_0,\\
     C_h(x+y)&=W_h(xh\mid yh)
                            \le C_{\epsilon,\theta} M^{1+\epsilon} H_0 .
 \end{aligned}}                                                    \tag{1}
$$
第一行的 $p$ 是读完 $y$ 到场的整路后的余半径。常数独立于场强，故第二行适用于 $Q_s$ 全硬钉正。把[原来的三次幂](../wire/hard.md#结论)降到任意稍大于一的幂，仍未得到低于一次的闭合界。

## 经过许多完整小盒的一条真实场路

先给单路用法。$t=s$ 或 $3s$。图可在任何地方削弱。用 $w$ 表起点，在 $Q_{10t}$ 外。考虑实际横路 $\pi=\mu_{wh,h}$，质量是 $m_h(w)$。$K$ 是大整数，取 $r=\lfloor t/K\rfloor\ge1$。在 $Q_{7t}\setminus Q_{5t}$ 中，以步长 $r$ 的格网、半径 $r$ 的小盒 $J$ 覆盖 $5.5t$ 至 $6.5t$ 的径向区间。固定 $L'$ 充分大，可略去若干小盒，保留的每座都须有 $L'J$ 完整，$L'$ 至少为 $L$，亦满足[真实场路 (4)、(5)](../wire/hard.md#一条路必经完整分隔层)和[真实一访 (7)](../wire/field.md#任意弱腿到实际全场)。$K$ 的下限须保证所有 $L'J$ 都在所述大环内。

每条路在上述区间内经预定的间距 $10r$ 的各整数半径时，取首次到达点及覆盖它的一座小盒。并列可事先确定。称 $\mathcal G$ 是至少 $c K$ 座所取小盒得到保留的事件，$c>0$ 为充分小的固定数。设 $F_t$ 是 $Q_{8t}$ 上的均匀概率，$A>4$ 任意固定。下证
$$
 \boxed{\quad
  \pi(\mathcal G)\le C_A
       [K^{A+4}+\Lambda_L(r)K^{3-A}]\ K_h(w,F_t)/a_t .
 \quad}                                                            \tag{2}
$$
这里在右端保留同一张图、同一场下的真实横向核，包括已经有其它已读路径造成任意削弱的情形。

沿用[按层保护](../marked/layers.md)的证明，只对保留盒操作。分成 $O(K^{3\eta})$ 组 $\mathcal J_D$，每组中心留在一座边长 $d=\lfloor t K^{-\eta}\rfloor$ 的格块 $D$ 内，$0<\eta<1/6$ 固定。记 $f_J$ 为 $10J$ 上均匀概率，取
$$
        S_D=\sum_{J\in\mathcal J_D}K_h(w,f_J),\qquad
        U_D=S_D^{-1}\sum_{J\in\mathcal J_D} K_h(w,f_J) f_J .
$$
$S_D=0$ 的格块中，指定横路碰相应小盒的质量为零，因从起点到这些盒没有正权的路。弃去这些组。由 $10J$ 有界重叠，
$$
                \sum_D S_D\le C K^3 K_h(w,F_t).
$$

按组取 $U=U_D$，$F_j=C_h(jU)$。这里 $j$ 枚腿各自独立积分。相对于[同场取阶 (6)–(8)](../marked/aperture.md#取阶及其实际配对)，把标度从 $a_d$ 改成 $a_r$，有
$$
            F_j\le C_{j,\zeta} a_r^j K^{-\eta\zeta}
                        \qquad(0<\zeta<\lambda_j).
$$
确实 $h$ 和 $D$ 相距至少 $3t$，用[共同角转动](../wire.md#两张角表的共同转角)和补边后的硬接线指数给出 $K^{-\eta\zeta}$。剩下的绝对矩由增广图复 Wick 及此处二点 $\le G_\infty+C g_t$ 控制。同一小盒有 $G_\infty(f_J,f_J)\le C g_r$，故对任意混合 $U$ 由 Cauchy 仍有 $G_\infty(U,U)\le C g_r$。不需要 $D$ 中其它位置完整。由[硬接线的高阶指数](../smoothing/ladder.md) $\lambda_j/j\to\infty$，可选固定 $m$ 及逐组的 $0\le k<m$ 满足
$$
  F_k\ge a_r^k K^{-Ak},\quad F_{k+1}\le a_r K^{-A}F_k,\quad
                       F_{k-1}\le a_r^{-1}K^A F_k\quad(k>0).
$$
只须将 $K^{Aj}a_r^{-j}F_j$ 在 $0\le j\le m$ 上取到最大。由读完 $\pi$ 后的亏损，
$$
       \int(F_k-\widehat F_k)\,d\pi
                  \le 2k K_h(w,U)F_{k-1}\quad(k>0).
$$
这是上述 (8) 在撤场前的形式。$k=0$ 亏损为零。$K_h(w,U)\le S_D$，因 $U$ 是对应 $f_J$ 的概率混合。故至少一组出现 $\widehat F_k<F_k/2$ 的路，合计至多 $C_A K^{A+3}K_h(w,F_t)/a_t$。这里 $a_r\gtrsim a_t$。

对余下的 $\mathcal G$ 中的路，忽略所选保留盒少于 $K^{1/2}$ 座的组。至多忽略 $C K^{3\eta+1/2}$ 座，仍有 $\gtrsim K$ 座可用。给定整条路后，在每个可用组中再抽 $k$ 条 $U$ 到场的实路。按[附加路的多次访问 (4)–(6)](../marked/layers.md#沿一枚真路选盒)，这些路碰到至少半数所选保留盒的 $L'$ 倍放大时，质量至多
$$
       C_{n,m} K^{-n/2}(1+\log K)^n a_r F_{k-1}\le F_k/4 ,
$$
取 $n>2(A+1)$，再取 $K$ 大。该页所需的分层计数是任意球 $Q_l$ 中所选中心数 $\lesssim1+l/r$，这里仍成立。额外场点离每组有充分间距，多次访问只用格边上界。于是逐组给出同样的平均保护。

把附加路改为先读，记相应非归一测度为 $\nu$，其后的余半径为 $p$。按[每座盒分别换序](../marked/layers.md#每座盒分别改换次序)，剩余的 $\mathcal G$ 质量乘以 $c'K$ 至多
$$
         \sum_D\sum_{J\in\mathcal J_D}
           \frac1{F_k}\int_{\text{避开 } L'J}
                       \mu^p_{wh,h}\{\text{碰 }J\}\,d\nu .
$$
在每份余图中先以 $\Lambda_L(r)$ 乘实际一访上界。此时 $L'J$ 仍完整，$L'J$ 到场的角曲率由补满格、固定倍率分片及 H 统一控制。用[真实一访 (7) 的第一式](../wire/field.md#任意弱腿到实际全场)，不要把余图的横向核先放大到撤场值。每个 $J$ 的积分在除以 $F_k$ 前至多
$$
 \begin{split}
  &C\frac{\Lambda_L(r)}{g_r}
       \int d\nu(p)\int m_{p',h}(f_J)\,d\mu^p_{w f_J,h}\\
  &\qquad =
    C\frac{\Lambda_L(r)}{g_r}
              \int C_{\widetilde p,h}(kU+f_J)\,d\mu_{w f_J,h}
       \le C\frac{\Lambda_L(r)}{g_r}\,
                  K_h(w,f_J)\,C_h(kU+f_J).
 \end{split}                                                        \tag{3}
$$
第一行已经放开附加路的回避限制，$p'$ 是再读 $w\to f_J$ 后的半径。第二行先读 $w\to f_J$，以 $\widetilde p$ 为余半径，余下 $k+1$ 条场路正是同号复腿的实际配对。只对这个同号矩用 Ginibre。两行换序使用同场的绝对时间，实际方向配偶的因子在两次抽取中相同。故无需假设 $K_{p,h}$ 对余振幅逐份单调。

在组内求和 (3)，除以 $F_k$ 后得到 $C\Lambda_L(r)S_D F_{k+1}/(g_r F_k)$。因此除去异常项后，$\mathcal G$ 的质量至多
$$
           C_A\Lambda_L(r) K^{2-A} K_h(w,F_t)/a_r .
$$
与异常项合计即有 (2)，其中稍放宽了 $K$ 的幂。

## 两条路同时污染许多位置

仍取 $t=s,3s$。在 $W_h(xh\mid yh)$ 中取 $t=s$，在 $W_h(xa\mid yh)$ 中取 $t=3s$、$a\in Q_{8s}$。两条路先任选一条实际到场的路，沿它选盒。若另一条路碰到该路所选盒的 $L'$ 倍放大达到 $c K$ 座，则以任意固定的大数 $B$ 有下列质量上界，
$$
 \begin{cases}
   C_B K^{-B} C_{Q_{9s}}(x+y), &\text{两条都到场},\\
   C_B K^{-B} a_s C_{Q_{27s}}(x+y), &\text{一条到 }a .
 \end{cases}                                                       \tag{4}
$$
这是[同一正场下两路的多盒比较 (1)](../kelvin/field-cut.md#结论)。说明计数。取 $\lambda>1/2$ 如该文，在这 $cK$ 座候选盒中按径向坐标可选出 $\gtrsim_{k,c} K^k$ 组 $k$ 元组，其中心两两间距至少 $c_{k,c}t$。逐个选取并剔除已选半径的充分小固定倍 $t$ 邻域即可。放开沿路选择的限制后，每份这样的元组两路共同访问的代价含有 $C_k K^{-4\lambda k}$，而格网元组总数至多 $C_k K^{3k}$。取 $k(4\lambda-2)>B$ 即得。第二行中 $a$ 在 $Q_{3t}$ 内，允许贴近或位于原来的场中。此处 $K$ 两次使用时可以分别选取。

先将 (4) 中两处硬端都用[原有三次幂界 (3)](../wire/hard.md#结论)放大至 $C_\theta M^3 H_0$。该页应用时将尺度参数分别取 $\theta/9,\theta/27$。在 $Q_{162s}$ 的一访之和可由 $Q_{10s}$ 的一访之和乘常数控制，因[两弱端一访的点态下界](../wire/root.md#结论)在大盒中成立，用 $Q_{10s}$ 各点求和即可。因此 $L$ 起初选到使 $Q_{162s}$ 有所需完整邻域即可。三次幂证明中使用 $\Lambda_L$ 时，可按该文先把小盒比例取到足够小，其 $L$ 倍仍落在给定的完整范围内，没有把当前 $L$ 再乘上 $162$。

## 先一软一硬，再两硬

先给定 $x\to a$，在它的余图中对 $y\to h$ 用 (2)。凡 $L'J$ 没被第一条路触及的盒均可保留。不足 $cK$ 座的情形由 (4) 的第二行处理，在 (4) 中改用另一充分小的正常数即可。写
$$
     D_A(K)=K^{A+4}+M K^{3-A},
$$
要求 $K$ 大到使 $r\le\theta s$。于是
$$
 W_h(xa\mid yh)\le
       \frac{C_A D_A(K)}{a_s} W_h(xa\mid yF_{3s})
                   + C_{B,\theta}K^{-B} a_s M^3 H_0 .
$$
在右端第一项按真实路撤去场，再对 $a$ 按 $F=F_s$ 平均得
$$
      W_h(xF\mid yF_{3s})\le W_0(xF\mid yF_{3s})
                                \lesssim g_s H_0 .
$$
事实上同号双窗 $C(x+y-F-F_{3s})$ 保留两种指定配偶，用[一访上盖双窗](../wire/pair.md#结论)及上节的大盒换算即可。故
$$
          W_h(xF\mid yh)
         \le C_{A,B,\theta} a_s [D_A(K)+K^{-B}M^3] H_0 .             \tag{5}
$$

对两条场路，先给定 $y\to h$，在它的余图上对 $x\to h$ 用 (2)，改取 $t=s$。同一计数用 (4) 的第一行，得
$$
      C_h(x+y)\le
       C_A D_A(K) W_h(xF\mid yh)/a_s
                      + C_{B,\theta} K^{-B} M^3 H_0 .
$$
这里必须是 (5) 中保留场的同一个 $W_h$，这正是 (3) 换序的作用。

最后取 $K$ 为 $\lceil M^{1/(2A+1)}\rceil$ 与一大固定数之大者，$B>4(2A+1)$。因[命中常数只有对数幂损失](../fractal/series.md#小盒接触及两阶接线)，在一切充分大的 $s$ 上可以这样取，且
$$
             D_A(K)\lesssim_{A,\theta} M^{(A+4)/(2A+1)} .
$$
取 $A$ 足够大使两倍这个指数小于 $1+\epsilon$，得到 (1)。有界的 $s$ 时，两硬端用原三次幂界。混合项可把第二条路的场增至 $Q_s$ 上的硬端。先读 $x\to a$ 的整路，只降低振幅。对另一条路，$m_{p,h}(y)\le m_{p,Q_s}(y)$。把 $Q_s$ 钉正后，外部只增加邻接层上的场，其系数按单位振幅计至多 $6\beta_\chi$。故真实横向路求和后，由撤场及补回孔，可用 $\sum_{i\in Q_{2s}} C G_p(y,i)$ 上盖。乘回 $x\to a$，对第一条路撤场，仍得到有界位置数乘零场双窗。只用 $s$ 有界，就有 (5) 所需的常数界。因而两式对一切 $s$ 成立。
