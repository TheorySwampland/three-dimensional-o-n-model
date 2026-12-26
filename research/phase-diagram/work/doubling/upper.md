# 固定荷数时星伸缩增量的严格上界

研究推导，待复核。取任意有限简单图，固定整数 $N\ge2$。一切普通边强位于正紧区间，度有统一上界，根 $i$ 至少有一条普通边。加非负同向场 $h_j X_j$，场强有上界。假设
$$
           h_i\le C_0\max_{j\sim i}h_j ,
$$
允许 $h_i=0$。这包括正齐次场。只在根所在分支至少有一个正场时考虑下述比值。

将根的全部普通边和 $h_i$ 同乘 $\lambda>0$，记
$$
      z=X+\mathrm iY,\quad C_k(\lambda)=\langle z_i^k\rangle_\lambda,
      \qquad R_k(\lambda)=\frac{C_k(\lambda)}{C_{k-1}(\lambda)} .
$$
对每个固定 $k\ge1$，有仅依赖上述界、$N,k$ 的 $\epsilon_k>0$ 使
$$
      \boxed{\qquad
          \left.\partial_{\log\lambda}\log R_k(\lambda)\right|_{\lambda=1}
                               \le 1-\epsilon_k .
              \qquad}                                               \tag{1}
$$
常数不要求随 $k$ 一致。实场集中在根自身而不满足邻点条件时，任意小场下未必有一致的严格余量。

特别在三维偶周期立方盒、正齐次场 $h$ 下，取 $M=C_1(1), C=C_2(1)$，$A=\langle z_i z_j\rangle$ 为任意近邻读数。则
$$
     \boxed{\qquad
     3\beta A/C\ \le\
             3\beta+1-\epsilon_2/2-\frac{h(M^2-C)}{2MC}.
          \qquad}                                                   \tag{2}
$$
由[同号荷的星公式](charge.md#实场中的同号荷)，(1) 正是 $e_{k-1}-e_k\ge\epsilon_k$。取 $k=2$ 直接代入即得 (2)。该公式的推导只用球面分部和两荷源稳定性，对 $N=2$ 也成立。与[根的二荷增速下界](../neutrality/bisector.md#结论)合用，在 $M/h\to\infty$ 时
$$
            \tfrac12+c\ \le\ 3\beta(A/C-1)\ \le\ 1-c
$$
对某个一致 $c>0$ 成立。送 $h\downarrow0$ 也给[零场两枚标签的上界](charge.md#均匀两枚端点标签)额外的 $\epsilon_2/2$ 余量。无需预设发散集连通。

## 一个稳定比值

置 $t=\lambda^2$，$F_k(t)=R_k(\sqrt t)/\sqrt t$。取场所接的公共鬼点为[单类荷源](charge.md#只改变一种荷源)中的唯一目标。对两荷稳定多项式先作 $k-1$ 次该方向的微分，再读下一次的对数导数。和[占用的伯努利表示](occupancy.md#每次插入至多删去一个伯努利变量)相同，$F_k$ 是下列函数在正实轴附近的局部一致极限，
$$
             a+\sum_l\frac{c_l}{t+b_l},\qquad a,b_l,c_l\ge0 .
$$
逼近对每个有限图单独进行。于是
$$
   0\le F_k(1)-F_k(t)\le(t-1)(-F_k'(1)),\qquad t\ge1.
$$
假设 (1) 无一致严格余量，取使其左侧趋于一的图列，则 $-F_k'(1)/F_k(1)\to0$。对每个固定 $\lambda\ge1$ 有
$$
               R_k(\lambda)/R_k(1)\longrightarrow\lambda.           \tag{3}
$$
而 $0<R_k(\lambda)\le1$，由同号插入的逐阶对数凹性及 $C_1\le1$。因此 $R_k(1)\to0$。

## 先关去根场

写 $b_l(\lambda)$ 为将根本身的场置零、其余不改时的 $C_l(\lambda)$，$p=h_i$。以下比较常数统一于**全部** $\lambda\ge1$，
$$
       \boxed{\qquad
         b_l(\lambda)\asymp b_l(1),\qquad
         b_l(1)\ge c_l p\,b_{l-1}(1)\quad (1\le l\le k).
                   \qquad}                                          \tag{4}
$$
令 $D$ 为根及其全体邻点，$a=\max_{j\sim i}h_j$。按[带荷窗口切割](strict.md#切开边界)展开跨边。以 $Z_{\rm out}$ 表示外部自由配分，$E_r$ 表示外部在外侧边界位置插入 $r$ 枚正荷的最大归一矩，位置可重复。$E_0=1$，外侧为空时正阶置零。则有
$$
               b_l(\lambda)\asymp
                 \max_{0\le r\le l}a^{l-r} E_r.                     \tag{5}
$$
零次幂取一。所有变化的边都在 $D$ 内，跨边数与强度有固定上界。

具体地，若外侧边界净荷为 $q$，取 $r=\min(l,\max(0,q))$。外侧至少 $r$ 枚正腿接场，内侧至少 $l-r$ 枚正腿接场。前者删路、后者直接取场腿，分别至多给 $E_r Z_{\rm out}$ 和 $(a|D|)^{l-r} Z_D$，$Z_D$ 是内侧无标签配分。选择这些正腿只付跨边副本总数的固定次多项式，由跨边指数级数吸收。全图无标签配分与 $Z_D Z_{\rm out}$ 之比有固定正上下界，得到上界。

下界只留 $r$ 条指定的跨边副本给外侧正腿，再在内侧场最强的邻点直接取 $l-r$ 枚负场腿。其余场腿、邻点之间的普通边均取零副本，保留根星全部作用。所略作用总强度有界，故此星的无场配分与 $Z_D$ 同阶。给定根自旋后，各邻点独立且相应的 $d$ 荷矩为根处同号 $d$ 荷乘一个严格正常数，随边强 $u\in[\min J,\infty)$ 有正下界。确实这是单球面在场 $u$ 中的同号矩，连续、配对正，且 $u\to\infty$ 时趋一。因此星上根的 $l$ 枚正腿与邻点共 $l$ 枚负腿的归一矩至少为固定正数乘均匀球面 $\mathbb E|z|^{2l}$。跨边与选择场腿只付固定阶乘及常数，得 (5)。由 $p\le C_0 a$，在右式增加一阶至少多出 $a$ 的因子，得到 (4)。

## 在原根恢复场

以 $P_l(x)=\mathbb E_{\mathrm{Haar}}(z^l\mid X=x)$ 表示归一带轴球谐。递推为
$$
    xP_l(x)=\frac{l}{N+2l-2}P_{l-1}(x)
              +\frac{N+l-2}{N+2l-2}P_{l+1}(x)
                 \quad(l\ge1),\qquad x P_0=P_1 .
$$
可将 $X z^l$ 减去 $l|s|^2 z^{l-1}/(N+2l-2)$ 得到调和多项式，再绕场轴平均。关去根场时的边缘仍绕场轴对称，故 $P_l$ 的均值为 $b_l$。当恢复场强 $u=\lambda p$ 时，设
$$
      V_m(\lambda)=\left\langle e^{u X_i}P_m(X_i)
                                  \right\rangle_{\lambda,\,h_i=0} .
$$
则 $R_k=V_k/V_{k-1}$。所有递推系数非负且每行和一。只保留从 $m$ 走到 $r\le m$ 的最短下降项，得 $0\le u\le1$ 时
$$
 \begin{aligned}
     V_m(\lambda)&=(1+O_m(u))
             \sum_{r=0}^m d_{m,r}u^{m-r} b_r(\lambda),\\
     d_{m,r}&=\binom mr\prod_{j=r+1}^m\frac1{N+2j-2}.                 \tag{6}
 \end{aligned}
$$
确实到 $r\le m$ 的其它项至少多走两步，系数和至多相应指数尾。到 $r>m$ 的全部项至多 $(e^u-1)b_m$，因为 $b_r$ 随 $r$ 不增。相同的最短项给出无条件下界 $V_k(1)\ge d_{k,0}p^k$，又 $V_{k-1}(1)\le e^p$。故沿 (3) 的序列 $p\to0$。对每个固定 $\lambda$ 可用 (6)。

## 大星极限

抽取子列使下列有界数收敛，
$$
            \frac{p^{k-r} b_r(1)}{b_k(1)}\longrightarrow w_r
                          \qquad(0\le r\le k).
$$
有界性由 (4)，$w_k=1$。若所有 $r<k$ 都有 $w_r=0$，则对每个固定 $\lambda\ge1$，$V_k(\lambda)/b_k(\lambda)\to1$。对 $k-1$ 阶在 $\lambda=1$ 有 $V_{k-1}(1)\le C b_{k-1}(1)$，由 (4)、(6)。又 $V_{k-1}(\lambda)\ge b_{k-1}(\lambda)$。故按 (4)，$R_k(\lambda)/R_k(1)$ 的上极限受与 $\lambda$ 无关的常数控制，违反 (3)。

否则取 $w_r>0$ 的最小指标 $r_0<k$，这时子列上最终有 $p>0$。按正整数 $\lambda$ 再取共同子列，使
$$
        \frac{p^{k-r} b_r(\lambda)}{b_k(1)}\longrightarrow w_r(\lambda)
                    \asymp w_r .
$$
比较常数与 $\lambda$ 无关，零值两边同时为零。由 (6)，
$$
       \lim\frac{R_k(\lambda)}{\lambda p}
             =\frac{\sum_{r=0}^{k}d_{k,r}\lambda^{k-r} w_r(\lambda)}
                     {\sum_{r=0}^{k-1}d_{k-1,r}\lambda^{k-r}w_r(\lambda)} .
$$
(3) 使右侧对正整数 $\lambda$ 恒定。但让 $\lambda\to\infty$，只有 $r_0$ 的最高幂留下，极限等于
$$
         \frac{d_{k,r_0}}{d_{k-1,r_0}}
                 =\frac{k}{(k-r_0)(N+2k-2)}.
$$
在 $\lambda=1$ 时每个 $r_0\le r<k$ 的系数比都不小于此值，分子还有 $w_k=1$ 对应的严格正项，故比值严格较大。这一矛盾证明 (1)。

## 指定外腿的位置

不加场，固定 $S_i=e_X$，标签位置 $u_1,\ldots,u_k$ 都在根分支且都**不同于根**，彼此可重合。改为记
$$
       C_l(\lambda)=\left\langle\prod_{s=1}^l z_{u_s}
                                \mid S_i=e_X\right\rangle_\lambda ,
             \qquad R_l=C_l/C_{l-1}.
$$
星伸缩改变根的普通边。仍有 (1)，常数保持对各个位置一致。对 $2\le N\le4$ 还成立
$$
         \boxed{\qquad
           c_k\le\left.\partial_{\log\lambda}\log C_k\right|_1
                         \le k-c_k,\qquad c_k>0 .
                \qquad}                                             \tag{7}
$$

确实，稳定比值证明中依次对各处正标签微分，仍可用相同的部分分式。另一方面这次直接有 $C_l(\lambda)\asymp C_l(1)$，比较对 $\lambda\ge1$ 一致。用 (5) 的根和邻点切割，设 $r$ 枚标签在该星以外。外图上它们必须各自接到一枚负边界腿，删去这 $r$ 条路后其余指定腿的绝对矩至多一。故上界采用的外图读数是保留这 $r$ 枚正标签、再加 $r$ 枚指定负边界腿的归一矩对位置取最大值。内图上任意指定腿乘积的模至多一。下界时只需这 $r$ 条跨边副本，星内原标签及跨边末端全为正荷，在根固定沿 $X$ 的纯星上，单球面各阶正荷矩按 (5) 的证明有一致正下界。于是 (3) 不可能成立，证明 (1)，相加得 (7) 上界。

为证下界，将 $i$ 删去，在其邻点加沿 $X$ 的场 $\lambda J_{ij}$。记有标签和无标签配分为 $P(\lambda)$ 和 $Q(\lambda)$。在 $N=3,4$ 由[合并图的差边矩 (1)](merged.md#条件正性)，
$$
       \mathcal W(\lambda)=
             \lambda P'(\lambda)Q(\lambda)
                  -\lambda Q'(\lambda)P(\lambda)
$$
有非负幂系数。这里活动块取 $XY$ 平面，把全部场边的计数差相加即可。$N=2$ 用该证明中双角积分的平方一步，不需分块。另一方面 $P$ 从 $k$ 次幂起，且 $\lambda Q'/Q\le\lambda D_i$。在固定充分小的 $\lambda_0\in(0,1)$ 得 $\mathcal W(\lambda_0)\ge(k/2)P(\lambda_0)Q(\lambda_0)$。由同号星的超额不超过真空超额，即[占用式 (1)](occupancy.md#无场多荷)把 $k$ 枚反腿放到根，或直接由逐次稳定比值，$\lambda P'/P\le k+\lambda D_i$。故 $P(\lambda_0)Q(\lambda_0)$ 至少为 $P(1)Q(1)$ 的固定正倍。取 $\mathcal W(1)\ge\mathcal W(\lambda_0)$ 即证 (7)。

在[开迹命中根的比例](share.md#真正增加一个点的全部入射边)中取 $k=2$，这给 $\tau$ 的一致两侧界 $c\le\tau\le1-c$，无需限定在临界候选温区。一般 $N$ 仍有上侧 $\tau\le1-c$。这些界用于经过根的路径的归一质量，尚未给出绕开根的贡献的相同符号。
