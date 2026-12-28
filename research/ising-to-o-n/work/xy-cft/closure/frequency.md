# 有限次取样同时去掉两端的非共振部分

**原格研究推导，待复核。** C180 用 [C179 (4)](particular.md#减后只有异能量源)。$E$ 表全部几何的时间同时增加 $b=\log B$，原格时间从 $s$ 改为 $s+b$，无量纲位置不变，字母层不变。$P$ 为全格期望。以下 $G_s$ 为固定分离点词，可有各自的标号半径，$G_s[Y]_j$ 表将第 $j$ 腿换成局部读数 $Y$。某一腿的本身时间 $s_0$ 允许为 $s$ 的固定有界偏移。$Q^\lambda=1-\sum_{p\le D}W_p\lambda_p$ 用共用终止行且位于相应中心，作为原始操作与时间无关。

## 结论

存在次数和系数一致有界的多项式 $p(E)$，$p(1)=1$，适用于本次有限能带的所有固定几何，使
$$
 \boxed{\begin{aligned}
       p(E)\,P G_s[U_{q,s_0}]_j
            &=P G_s[W_q(s_0) D_q(s_0)]_j+O_\diamond,\\
       p(E)\,A'_s(G_s)&=O_\diamond
                                      \qquad (G_s\ \text{非中性}),\\
       p(E)\,P[G_s\mathcal J_s(\psi;z_s)]&=O_\diamond .
 \end{aligned}}                                                     \tag{1}
$$
取值在 $s=t$ 或任意固定有界偏移处。$D_q(s_0)$ 是以下单一的未知同层矩阵，原格对称等变，
$$
       D_q(s_0)=
          p(E)\big(\lambda_{q,s_0} U_{q,s_0}\big),\qquad
              \|D_q(s_0)\|\le C a d^{-\varepsilon/20}.
$$
$U$ 及 $A'$ 已用平移和原格群平均。$\psi$ 光滑、固定紧支，避开 $G_s$ 的点。各式取样时 $p$ 的系数不变。多项式可对任意预定的一批额外有限能量同时选择。

## 有限矩阵

令 $c_{p q,s}=\lambda_{p,s} U_{q,s}$，$a_{p,s}=A'_s(W_p(s))$。对 $p\ne q$ 或外端 $p>0$，用 C179 (4) 及准确行列换算有
$$
 \begin{aligned}
    c_{p q,s+b}
       &=B^{q-p} T_{p,s} c_{p q,s} T_{q,s}^{-1}
                        +L_{p q,s} z_s+O_\diamond,\\
    a_{p,s+b}
       &=B^p a_{p,s} T_{p,s}^{-1}
                        +M_{p,s} z_s+O_\diamond .
 \end{aligned}                                                       \tag{2}
$$
例如 $L_{p q,s}$ 在相应输入上先取 $\lambda_{p,s}$ 读局部源再用同一个 $B^{q-p} T_{p,s}$ 和右侧逆。$M_{p,s}$ 是外部源配 $W_p(s)$ 再乘 $-B^p T_{p,s}^{-1}$。这两份矩阵、$J_s$、$T_{p,s}$ 在固定几何下有共同上界。相差任意固定步时矩阵差为 $O(d^{\gamma+\eta'})$，某 $\eta'>0$ 即够。实际切口及行的位置均在相应自身单位固定，故由[准确行 (6)](../extended/terminal.md#带投影的全纯读数)及 [C117 普通高带计费](cost.md#长行与普通高带)即可。这里的时间上盖只须在低速对数窗口中应用，辅助带如需改变小包络指数，可用 [C137 时间权](hull.md#时间权)的同一局部上盖。各固定次数矩阵积的差乘 $a d^{-\varepsilon/20}$ 都可收在预留的 $O_\diamond$ 内。

在 (2) 及 $z$ 的递推中，先固定所有对角块于 $s=t$，非对角源系数固定于各自起始时刻。取有限三角矩阵的特征多项式乘积，包含 $J_t$ 及所有
$$
       B^{q-p}(X\mapsto T_{p,t}X T_{q,t}^{-1})\quad(p\ne q),
           \qquad B^p(X\mapsto X T_{p,t}^{-1})\quad(p>0).
$$
即各对角块特征多项式各计一次，按叠置系统中的重数，最后除以在一的值。因极限各根为远离一的固定正数，分母有正下界。按 Cayley–Hamilton 定理，这给出统一的 $p(E)$。对固定次数使用 (2) 后，冻结误差仍为 $O_\diamond$。于是
$$
                   p(E)z_s,\quad p(E)c_{p q,s},\quad
                             p(E)a_{p,s}=O_\diamond               \tag{3}
$$
在相应指标上成立。第一项 $p(E)z_s$ 还可用于 $|s-t|\le 2\omega_0\mathscr L$。此时 $J_s-J_t$ 只需将逐步变化乘 $O(\mathscr L)$，因每一矩阵对应单步，未对跨许多步的转移解作大倍率除法。$p(E)$ 的度固定，取样末端仍有余量。

将 $U_{q,s_0}$ 拆成 $\sum_{p\le D}W_p(s_0)c_{p q,s_0}$ 与 $Q^\lambda U_{q,s_0}$。前一项配其它点时，其余系数仅为普通分离图，在取样步内可固定。由 (3) 只剩 (1) 的同层项。对 $A'_s(G_s)$ 同样先减去所有 $\lambda_{p,s}G_s$ 的列。真空系数为 $P G_s$ 加任意高幂的尾，因为正能量列有[指数小均值](../extended/insertion.md#体积项)，且高余项可传到足够远壁。按 [C168 (3)](normal.md#结论) 和固定倍换算，非中性 $G_s$ 的真空系数为 $O(a)$，故真空项亦可略去。(1) 末行直接用 (3)。

## 高余项

取
$$
                 N=\lfloor\omega_0\mathscr L/b\rfloor .
$$
对第一式中 $Q^\lambda U_{q,s_0}$ 从过去迭代 C179 (4) 共 $N$ 步。早端及每处误差分别付
$$
       C B^{-(D-q-\delta')N}a d^{-\varepsilon/20},\qquad
                   C B^{-(D-q-\delta')m}d^{2\gamma-\varepsilon/2}
$$
至当前的稍大固定壁，$m$ 为该项传递步数，$\delta'>0$ 固定很小。这里用[扣尽后的传递](../extended/terminal.md#扣尽全带后的衰减)及 $T_q^{\pm1}$ 逐步近一。早端按 C176 的 $D$ 选择足够小。残留源为 $m=1,\ldots,N$ 的各项
$$
    B^{qm} Q^\lambda
       \left(\mathcal J_{s_0-mb}((L_{Bc}-L_c)/3;z_{s_0-mb})
                        W_q(s_0-mb)\right)T_q(s_0-mb,mb)^{-1}.
                                                                    \tag{4}
$$
逐份配其余的分离点，除去 $z_{s_0-mb}$ 的系数有上盖 $C B^{-(D-q-\delta')m}$，固定步时间差再多一个 $O(d^{\gamma+\eta'})$ 因子，必要时减小 $\eta'$。这正是 [C117 (4)](cost.md#长行与普通高带) 在普通外点上的版本。若辅助高截止 $D$ 的标记倍率不同，保留能放入的整段辅助标记，首末只差固定倍率。用固定标记的收缩指数除以其自身对数步长，仍是 $D$ 加一严格正余量。矩阵积差逐个望远镜，所多的 $m$ 可由极小的 $\delta'$ 余量支付。故在 (4) 的每一项把 $p(E)$ 移至 $z_{s_0-mb}$，用 (3) 并求和即得 $O_\diamond$。

对外端高余项 $A'_s(Q^\lambda G_s)$ 则从当前向未来迭代相同步数。余项由高带衰减处理，中间各项为
$$
       P\big[(Q^\lambda G_s)
                  \mathcal J_{s+mb}(\Lambda_B-\Lambda;z_{s+mb})\big],
                  \qquad 0\le m<N .
$$
各系数对 $z_{s+mb}$ 的上盖同为 $C B^{-(D-\delta')m}$，差同样另付严格幂。仍用 (3) 消去。若应用 (4) 时出现整格位置，先在固定无量纲配置按真实插值取外测。整格与插值的差只需在已恢复为物理点的项上使用[整格误差](../extended/network.md#标记与单位换算)；早端和未恢复读数的误差只用 $m$。这证明 (1)。
