# 有任意非磁三次正底时，驻定律较大的那一侧没有稀有峰

**研究推导，待复核。** 用[共同势和后验](../joining/order.md)、[两份地方比较](../joining/thin.md)和[驻定端的弱矩谱割线](../extended/pivot.md#距离和结论)。取相同的窗口 (1)，实际轴为 $q_j$，固定正驻定字母律为 $p$。允许任意 $1<\rho<\infty$、$a\ge4$ 和任意物理荷。每一端使用自己的完整报告环估计，只有驻定端使用[内外两球的任意加法幂](highmix.md#任意指定的加性幂)。实际端无需原始真角的空间衰减。

## 正向差只付驻定端的罕见概率

存在 $\tau>0,\ x>0$。任给 $M>0$ 及 $C_f<\infty$，可选充分大的固定倍对数窗口、充分小的固定折扣和共同实参数邻域，使 $|j|\le C_f\mathscr L$ 时，对任一有限表 $D$ 支在 $B_{\lfloor d^{-x}\rfloor}$ 的字母中，
$$
 \boxed{\begin{aligned}
              p(\Gamma)-q_j(\Gamma)
                            &\le d^{2\tau}p(\Gamma)+d^{2M}
                                      &&(\Gamma\text{ 只读 }D),\\
         p\!\left\{\log(p_D/q_{j,D})>d^\tau\right\}
                             &\le d^M .
 \end{aligned}}                                                    \tag{1}
$$
$\mathscr L=\log(e/d)$，$x$ 可依赖 $a$，$\tau$ 不随 $M,a$ 变化。允许包含该盒的任意共同私有处理。反向还没有包括在 (1) 内。

取
$$
          y=1/(100a),\qquad x=y/4,\qquad
          k=\lceil y\mathscr L/(2\log b)\rceil,\qquad h=b^k,
       \qquad R=\lfloor d^{-y}\rfloor .
$$
将 $\Gamma$ 经 $k$ 步正向通道读在细端 $q=q_{j-k}$，用 $F$ 表相应的 $[0,1]$ 测试，保留各次自己的私有数。细层支撑半宽至多 $C h d^{-x}=o(R)$。在此细端沿[对数方向的几何](signed.md#同一外圈的两份记录)取 $L$ 为 $\mathscr L^2$ 上整为奇数，地方半宽 $m=C_1 L^4$，$\Lambda=B_{8R}$，$C=B_{2R}$，$I=B_{3R+2L}$ 和 $W=\Lambda\setminus C$。先证明有只读 $W$ 的事件 $O$ 以及 $J_z=z+B_m$ 上各一份事件 $B_z$，使
$$
     p(O)\le d^{1/5},\qquad
     \sup_z p(B_z)\le d^{1/3},\qquad
     \left(1-\frac{q_\Lambda}{p_\Lambda}\right)_+
          \le C d^{1/3}+\mathbf1_O+\sum_{z\in I}\mathbf1_{B_z}
                                      +\mathbf1_N                 \tag{2}
$$
且 $p(N)\le d^{2M+3}$。只在无撇项要较大的这一侧，上界中的密度使用 $p$ 自身。

先用 (2)。$p(O F)\le2p(O)p(F)+d^{2M+4}$ 由两支撑的严格幂隙和[内端与全部外部](../leaf/separate.md#有限个因子及任意一份外测)给出。对每个 $z$，删掉 $\Gamma$ 的末位中祖先细胞碰到 $z+B_{2h}$ 的位置，换成全部续字中的最大值。相应读数记为 $F^+\ge F$，只去掉固定数目的终端字母，故 $p(F^+)\le C_b p(F)$，由[末层正底](../precision/double.md#与一枚镜像相碰)。现在 $B_z$ 在内端，$F^+$ 在全部外部，同样有
$$
             p(B_z F)\le 2C_b p(B_z)p(F)+d^{2M+4}.
$$
在这里必须只给 $p$ 的边缘付费。事实上
$$
    (p-q_j)(\Gamma)=(p-q)F
               \le E_p\!\left[F\left(1-q_\Lambda/p_\Lambda\right)_+\right].
$$
按 $|I|\le C R^3$ 合计，用 $p(F)=p(\Gamma)$，得 (1) 首行，可取 $\tau=1/20$。第二行在所给事件上用 $1-e^{-d^\tau}\ge d^\tau/2$ 即得，$M$ 较小时先取大。对共同私有处理先按该处理平均，用同一密度不等式或直接以 $F$ 作有界非负测试。

## 取得局部有号量

取内部时刻 $i=j-k$。对[驻定端的整胞分解 (5)](../extended/pivot.md#以驻定端为唯一参照)，令
$$
           V_i=C_p((F_q)^\sharp-F^p)
                 =U_c B_t^i z+\widetilde N_i+\widetilde E_i.
$$
这里 $|z|\le C d$，固定小折扣及实域可使 $\|B_t^i\|\le d^{-1/20}$。$\widetilde E_i$ 在 $p$ 的一阶至多 $C d^\gamma$，$\gamma>1$，$\widetilde N_i=\sum_\alpha(\tau_{e_\alpha}-1)Z_\alpha$ 的原函数在 $n\gg\mathscr L$ 有 $C d^{-C}e^{-cn}$ 的一阶层尾。设 $c=p((F_q)^\sharp-F^p)$。取
$$
         T=\Pi^p_{3L}F^p-\Pi^q_{3L}F_q+c+
                       \sum_\alpha(\tau_{e_\alpha}-1)\Pi^p_L Z_\alpha.
$$
在 $J_0$ 及各同心 $B_n$、$0\le n\le3L$ 检查 $p/q$ 在 $[1/2,2]$ 内，失败事件记 $D_0'$。令 $B_0=D_0'\cup\{|T|>d^{1/2}\}$，实用时 $B_z$ 为其平移。此处没有要求对数超过很大阈值才作坏点。

由输入混合矩和数据处理，逐盒失败概率在两律下合计至多 $C(1+m)^C d^{19\rho/20}$，只须将固定窗口内的折扣取足够小。通过时直至 $3L$ 的各个预测层在 $\sharp$ 中直接读原值，故由[逐层搬运](../equator/overlap.md#将一份实际变量读在另一份律上)
$$
                 E_p[|T|\mathbf1_{(D_0')^c}]
                         \le C d^{19/20}+C d^{-C}e^{-c L}.
$$
好集的 $J_0$ 支配使这份一阶也适用于 $q$。故任一侧 $B_z$ 概率至多 $d^{1/3}$。在两表只在 $C$ 内不同时，常数及普通平移差求和恰消去，留下[精确差 (3)](signed.md#不截掉实际差)。若需要可取空间群平均，坏点集合并有限多个像。

## 外圈与同表试验

记 $\ell_\Lambda=\log(p_\Lambda/q_\Lambda)$、$S_I=\sum_{z\in I}\tau_zT$。令
$$
                 D_*=\{|\ell_\Lambda|>d^{1/2}\}
                                     \cup\bigcup_{z\in I}B_z .
$$
由输入直接有 $\|g_\Lambda\|_\rho\le C R^a d^{19/20}$，$g_\Lambda=(p_\Lambda-q_\Lambda)/(p_\Lambda+q_\Lambda)$。所以
$$
            (p+q)(D_*)\le C d^{\rho(19/20-1/2-1/100)}
                                      +C R^3 d^{1/3}.
$$
先给外圈 $W$，若 $p_W/q_W\notin[1/2,2]$ 或同外圈的 $D_*^c$ 质量在 $\min(p_\Lambda,q_\Lambda)$ 下小于 $\max(p_W,q_W)/4$，计入 $O$。这个外圈事件在任一侧有 $d^{1/5}$ 上盖。确实前一项按混合矩直接估计，后一项按 $\min(p,q)$ 的总质量亏损和 $D_*$ 的两边质量估计。

在 $O^c$ 上给定外圈，将无撇表取 $p_\Lambda$ 本身，限制到所有 $B_z$ 不发生。有撇表从同外圈的上述共同质量归一抽取，因而其两边整盒支配倍数至多四。无撇表相对于 $q$ 的每个地方表有二倍支配，故[两侧方向相减](signed.md#同一外圈的两份记录)在[共同次序](../joining/order.md)及[两端地方试验](../joining/thin.md)下给
$$
              \ell_\Lambda(Y)-\ell_\Lambda(Y')
                     \le S_I(Y)-S_I(Y')+d^{2M+4},
$$
除去至多 $d^{2M+3}$ 的对子质量。此处无撇边缘仍是原先限制过的 $p$。右边两和的模均至多 $C R^3 d^{1/2}$，且 $|\ell_\Lambda(Y')|\le d^{1/2}$。于是无撇表在 $p$ 下除去上述质量后有 $\ell_\Lambda\le C d^{1/3}$。由 $1-e^{-v}\le v$ 于 $v\ge0$ 得 (2)。
