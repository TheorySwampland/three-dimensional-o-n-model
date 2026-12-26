# 同一普通无限臂上几乎全部异根损失处的两个强读数

**研究推导，待复核。** 在[有限桥切口](survive.md)的三维 $\beta_\chi$ 零场自由 XY 上，假设 $Y_R=R^{o(1)}$。本页把桥的目标移到无穷，读数只涉及一条无限臂。还使整组不同根的损失集中在两项读数同时大的切口。这里 $A(w)$ 为普通无限臂从零出发到 $w$ 的一访概率，$t(w)=A(w)/G(w)$，$d_R=b_R/a_R$，均沿用前文记号。

## 结论

从原点运行[普通无限臂](../../xy-threshold/arm.md)，位置 $I_s$、到时刻 $s$ 的剩余平方半径 $q(s)$、$p=\sqrt q$。对有限处改变的 $q$ 置
$$
   F_w(q)=p_w\lim_{|b|\to\infty}G^p(w,b)/G(b),\qquad
   B_w(q)=\frac{p_w}{|S_R|}\sum_{\substack{j\in S_R\\ j\ne w}}
                        \partial_{q_w}F_j(q),\quad
   S_R=\{j:R/8\le |j|\le R/4\}.
$$
有 $0\le F_w\le p_w$，$0\le B_w\lesssim R^{-3/2+o(1)}$ 由[键导数 (6)](survive.md#单点损失保留切口的响应)。$F_w$ 衡量当前位置向无穷远的普通腿在余图上保留多少，$B_w$ 衡量从 $S_R$ 出发的同一类读数对当前位置的一次削弱有多敏感。

存在下密度为正的一组二进指标 $n$，$R=2^n$ 为固定超三半的普通增长纪录，及 $\epsilon_R\downarrow0$，使
$$
 \begin{aligned}
   D_R &=\{w:R^{1-\epsilon_R}\le |w|\le R^{1+\epsilon_R}\},\\
   E_R(w,q)&=\{w\in D_R,\ F_w(q)\ge R^{-\epsilon_R},\
                                 B_w(q)\ge R^{-3/2-\epsilon_R}\}
 \end{aligned}
$$
满足
$$
 \boxed{\begin{aligned}
  &\mathbb E_0\int_0^\infty \mathbf1_{E_R(I_s,q(s))}
                    \frac{B_{I_s}(q(s))}{p_{I_s}(s)}\,ds\longrightarrow1,\\
  &\mathbb P_0\left\{\int_0^\infty
           \mathbf1_{E_R(I_s,q(s))}\,ds\ge R^{3/2-\epsilon_R}\right\}
                     \longrightarrow1 .
 \end{aligned}}                                                     \tag{1}
$$
首行的随机变量逐条臂至多为一，所以也在所有有限阶矩趋于一。此处 $\epsilon_R$ 可再放慢；无须逐个 $R$ 重抽无限臂。

另取从零到 $w$ 的普通有限桥，在读完末次停留的余图上测量。对任意固定 $k,l\ge0$ 且 $k+l\ge1$，
$$
 \boxed{\qquad
  \frac1{R^3}\sum_{w\in D_R}
      \mathbb E_{0w}\big[F_w(q)^k (R^{3/2}B_w(q))^l\big]
                                  =d_R R^{o(1)} .
 \qquad}                                                            \tag{2}
$$
零次幂表示省略该因子。特别每个正整数阶都与一阶同幂，任意两者的正整数混合矩也不损失幂次。[相对幂降](../drift/power.md)已有 $d_R\lesssim R^{-\delta}$。尚缺在原图中排除 (1) 或 (2) 的估计。

## 双向选择与外尾

置
$$
       a_n^*=\max_{0\le i\le n}\log_2(X_{2^i}/2^{3i/2}).
$$
由[前缀下界](../drift/record.md#全部前缀)及普通倍增，$c n\le a_n^*\le M n$ 对充分大 $n$ 成立，增量在 $[0,M]$ 内。取足够小的固定 $\sigma>0$，有下密度为正的 $n$ 同时满足
$$
 \begin{array}{ll}
 a_n^*-a_j^*\ge\sigma(n-j) & (j\le n),\\
 a_j^*-a_n^*\ge \sigma(j-n)-M &(j\ge n).
 \end{array}                                                       \tag{3}
$$
具体地，在 $1,\ldots,N$ 看增量总和。写 $b_i^*=a_i^*-\sigma i$。第一式失败的指标分成低于前最大值的连续段，在这些段内原增量的总和至多 $\sigma N$。第二式只需 $b_{n-1}^*$ 是从 $n-1$ 起的后缀最小值。否则从第一个失败位置 $n$ 起，取至该后缀的最小位置 $k\ge n$，整段 $[n,k]$ 的原增量之和至多 $\sigma(k-n+1)$。再从未覆盖的下一个失败位置开始。若末段越过 $N$，仍有 $k\lesssim_M N/c$，因为 $\sigma<c/2$。故两类例外上的增量之和为 $O_{c,M}(\sigma N)$，小于总增量一半，得证。

第一式给当前 $n$ 真正刷新 $a_n^*$，且 $X_r/X_R\lesssim (r/R)^{3/2+\sigma}$。所以按[两向纪录传递 (1)、(5)](record.md)，
$$
           b_R=R^{-3/2+o(1)},\qquad d_R\asymp \tau_R
                                   = 2^{-a_n^*}R^{o(1)} .
$$
在任意大 $v$ 上还有
$$
       t(v)\le 2^{-a_{\lfloor\log_2 |v|\rfloor}^*}
                                      |v|^{o(1)} .                  \tag{4}
$$
为证，固定任意小 $\zeta>0$，以 $2^h\le |v|^{1-\zeta}$ 取最大二进半径，在 $[0,h]$ 取实现 $a_h^*$ 的位置，记对应半径为 $s$。由线性增幅 $s\to\infty$，且 $s$ 为三半普通纪录。在[小锥 (3)–(5)](../drift/cone.md)用这个 $s$。锥内 $G\gtrsim a_s$，$A\lesssim b_s$，二荷包络 $\mathcal B_\rho(s)\lesssim b_s$ 可取某个固定 $3/2<\rho<3$。因为 $s\ll |v|/\log^2 |v|$，[二点相对平移](../stress/mass.md#二点相对平移)适用。故对任意大的固定标记阶 $m$ 有
$$
          t(v)\lesssim_m |v|^{2/m} b_s/a_s
                  \le |v|^{2/m+o(1)} 2^{-a_h^*}.
$$
从 $h$ 到 $\lfloor\log_2 |v|\rfloor$ 的增量至多 $M\zeta\log_2|v|+O(M)$。令 $m$ 增大、$\zeta$ 降到零即得 (4)。

由[异根损失 (2)](../../embedding/association/three-shell.md#不同根的一次损失)，对每个 $j$，
$$
        1=\sum_w G(w)\mathbb E_{0w}
                                 [F_w(q)\partial_{q_w} F_j(q)] .   \tag{5}
$$
暂固定任意小 $\epsilon>0$。对 $j$ 在 $S_R$ 上平均，只在 $R^{1-\epsilon}\le|w|\le R^{1+\epsilon}$、$w\ne j$ 求和，(5) 仍为 $1-o(1)$。事实上 $|w|<R^{1-\epsilon}$ 由 $O(A(w)A(w-j))$ 及[一访上界 (4)](survive.md#给外纪录配一枚稍小的内纪录)求和。$w=j$ 只付 $O(A(j))$。在 $|w|>R^{1+\epsilon}$ 用[异根尾项 (4)](../../embedding/association/three-shell.md#无正则性假设的壳估计)的证明，限制两点 $|w|,|w-j|>R^{1+\epsilon}/2$。这保留互换对称性及全部行和上界，故只付
$$
        \frac{C}{\tau_R}\sum_{|v|>R^{1+\epsilon}/2}
                       t(v)(K(v)+A(v)^2)=o(1).
$$
最后一步将 (3)、(4) 代入，半径 $r$ 的倍壳至多付 $(R/r)^\sigma r^{o(1)}$。

## 在同一条臂上筛选

设 $a=R^{-2\epsilon}$。在上述中段，先删去 $F_w/p_w<a$ 的损失。按[异根展开](../../embedding/association/three-shell.md#不同根的一次损失)，把 $F_w$ 放大为 $p_w$ 后每点仍至多付 $C A(w)A(w-j)$。故删去部分仅为 $a R^{o(1)}$，因为 $A$ 的平方在半径 $R^{1+\epsilon}$ 的固定倍数盒内总和为 $R^{o(1)}$。

以下回到无限臂，每时刻只读 $j\ne I_s$ 的平均损失，速率正是 $B_{I_s}/p_{I_s}$。在 $w$ 上 $p_w<a$ 的时间内，$ds/p_w$ 积分至多 $2a$。由 $B_w\lesssim R^{-3/2+o(1)}$ 及中段的期望被访点数至多 $R^{3(1+\epsilon)/2+o(1)}$，这部分总损失的期望为 $o(1)$。当 $p_w\ge a$ 而 $B_w<a^2 R^{-3/2}$，用每点总时间至多一，同样只有 $o(1)$。余下 $F_w\ge a^2$，速率至多 $R^{-3/2+2\epsilon+o(1)}$。因 $F_j$ 的下降在每条臂上至多一，删减后总损失依概率趋一，所需时间至少 $R^{3/2-2\epsilon-o(1)}$。令 $\epsilon\downarrow0$ 并对角选取，取 $\epsilon_R$ 为所用 $\epsilon$ 的四倍，即得 (1)。

## 完整桥上的混合矩

在 $\epsilon_R$ 的中段内，$G(w)\le g_R R^{o(1)}$，由普通纪录及轴向单调性。由 (1) 的首式在每个切口按 (5) 拆开，有
$$
       1-o(1)\le g_R R^{-3/2+o(1)}
               \sum_{w\in D_R}\mathbb P_{0w}(E_R(w,q)) .
$$
这里用 $F_w/p_w\le1$。这就给 (2) 的下界。上界只需控制两种一阶矩，因为 $F_w\le1$ 和 $R^{3/2}B_w\le R^{o(1)}$。第一种由[完整桥的额外远腿 (5)](../../embedding/association/exact-cost.md#用一次切开插入第二根远腿)为 $t(w)/2$。第二种用上述去掉 $F_w/p_w$ 的异根上界，
$$
               \mathbb E_{0w} B_w\lesssim
                     t(w)\frac1{|S_R|}\sum_{j\in S_R} A(w-j)
                     \le t(w) R^{-3/2+o(1)} .
$$
在 $D_R$ 上 (4) 给 $t(w)\le d_R R^{o(1)}$。两种一阶矩均合要求，且 $\#D_R\le R^{3+o(1)}$，得证。
