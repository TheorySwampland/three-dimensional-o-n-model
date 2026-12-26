# 顺次查看总表的大方差方向

研究推导，待复核。沿用[去次数归一](family.md)和[普通次数的大方差方向](quotient.md)的实场、有限图及符号。先给有限图估计，最后再取弱场极限。$m$ 为被动普通半度数，$C^0=\operatorname{Cov}(m\mid n)$。以下令
$$
          g(b)=1\quad\text{或}\quad g(b)=(b+1/t)^{-1/2},
       \qquad h_j=\mathbb E[g(b_j)\mid n],\quad D_h=\operatorname{diag}h .
$$

## 逐个决定系数

给定 $t$，按任意顺序各看一次 $n_j$。在看该次的数前，允许根据已看过的所有数决定这一次的点 $j$ 和任意有界实函数 $f_j$，然后取 $w_j=f_j(n_j)$，以后不再改动。写 $B_j=\|f_j\|_\infty$。假定 $\sum_j B_j^2\le1$ 对每种历史都成立。只依固定图参数和维数的常数 $C,P,c>0$ 可使
$$
 \boxed{\quad
 \mathbb E[w^\mathsf T D_h C^0 D_h w]
   \le C L^P\,\mathbb E\sum_j B_j^2+C(1+t+V)^P e^{-cL}
              \qquad(L\ge2,\ t\ge C L^6).
          \quad}                                                     \tag{1}
$$
若 $f_j$ 限为常函数，只需 $t\ge1$。例如取任意事先确定的点集 $S$，先看 $S$ 外的全部数。这时可在 $S$ 上选择单位向量，得到
$$
  \mathbb E\left\|
      \mathbb E[(D_h C^0 D_h)_{S,S}\mid n_{S^c}]\right\|_{\rm op}
                  \le C\log^P(2+t+V) .
$$
这里选择条件期望矩阵的最大特征向量并在 $S^c$ 补零。

### 单点估计

在真实半径下另抽活动普通半度数 $p$。由[两块的次数展开](direction.md#大半径部分的真实计数)，给定 $m,p$，各点独立且
$$
   b_j\sim\operatorname{Beta}(d/2+m_j,1+p_j),\qquad
           n_j=m_j+K_j,\qquad K_j\mid b_j\sim\operatorname{Poi}(t b_j).
$$
注意到给定 $n$ 后 $m$ 和 $(b,p)$ 条件独立，因联合密度中被动部分为 $B_0(m)\prod_j t^{n_j-m_j} b_j^{n_j}e^{-t b_j}/(n_j-m_j)!$。所有单点 $m_j,p_j$ 都有统一指数尾，将该点相应普通作用参数放大固定倍即可。

先把 $j$ 省略。对每个 $p\le L$ 和函数 $f$，构造同一个有界函数 $\psi_{p,f}(b)$，使对所有 $m\le L$ 都有
$$
  \mathbb E[\psi_{p,f}(b)\mid m,p]
       =\mathbb E[f(m+K)\,m g(b)\mid m,p],\qquad
      \|\psi_{p,f}\|_\infty\le C L^P\|f\|_\infty .
                                                                    \tag{2}
$$
遇 $p>L$ 改用零。取 $\rho(db)=b^{d/2-1}db$，$a=1-b$，$F(b)=\mathbb E f(\operatorname{Poi}(t b))$。在次数至多 $L$ 的实多项式 $Q$ 上，令
$$
   \mathcal T(Q)=
   \int_0^1 g(b) a^p
       \sum_{k=0}^{L} \frac{b^k}{t^k k!}
         (b Q'(b))^{(k)} F^{(k)}(b)\,\rho(db).
$$
在 $Q=b^m$ 时，和式就是 $m b^m\mathbb E f(m+K)$，因 $\mathbb E f(m+K)=(1+t^{-1}\partial_b)^m F$。于是只须将这个泛函表示为 $\int \psi_{p,f} Q a^p\,d\rho$。

对 $b>0$，
$$
          |F^{(k)}(b)|\le\sqrt{k!}(t/b)^{k/2}\|f\|_\infty .
$$
确实 $K\sim\operatorname{Poi}(t b)$ 时，概率比 $R_s=e^{-t s}(1+s/b)^K$ 满足 $\mathbb E R_s R_r=e^{t s r/b}$。在零点各求 $k$ 次导后用 Cauchy 即得。另一方面
$$
 \|a^p Q^{(j)}\|_\infty\le (C L^3)^j\|a^p Q\|_\infty,\qquad
 \|a^p Q\|_\infty\le C L^{C_d}\int |Q|a^p\,d\rho .
$$
第一式每步都对 $a^p Q^{(j-1)}$ 用次数至多 $2L$ 的 Markov 导数界。若 $p\ge1$，导数中多出的 $p a^{p-1}Q^{(j-1)}$ 至多再付 $p$ 倍同样的界，因乘 $a^p$ 后在 $1$ 处为零。第二式在最大点旁取长度 $c/L^2$ 的区间积分即可。用 $g b\le1$ 和 $k\ge1$ 时 $g b^{k/2}\le1$，再展开 $(bQ')^{(k)}=b Q^{(k+1)}+kQ^{(k)}$，得到
$$
  |\mathcal T(Q)|
     \le C L^{C_d} \sum_{k=0}^L (C L^3/\sqrt t)^k
                   \|f\|_\infty\int |Q|a^p\,d\rho .
$$
取 $t\ge C L^6$ 可将和式控为常数。若 $f$ 为常函数，只需第零项。对 $L^1(a^p\rho)$ 用 Hahn–Banach 延拓和对偶即得 (2)。每个固定规则只有可数种已看历史，无须对全体有界函数同时选择。也可使 $\psi$ 对 $f$ 线性，只多付 $L+1$ 的因子。在上述多项式空间的单位球中取行列式绝对值最大的基，其各坐标泛函范数至多一，延拓这些泛函后按 $\mathcal T$ 在基上的值线性组合即可。

### 从估计误差到条件协方差

置
$$
       R=\sum_j R_j,\qquad
          R_j=f_j(n_j)m_j g(b_j)-\psi_{p_j,f_j}(b_j).
$$
给定 $m,n$，由条件独立得 $\mathbb E[R\mid m,n]=w^\mathsf T D_h m-r(n)$，其中 $r$ 不读 $m$。因而
$$
                 w^\mathsf T D_h C^0 D_h w\le\mathbb E[R^2\mid n].
                                                                    \tag{3}
$$
反过来，先给定 $m,p$。在 $\mathcal A=\{\max_j(m_j\vee p_j)\le L\}$ 上，按扫描次序逐个揭示 $(b_j,K_j)$，(2) 使 $R_j$ 为鞅差，条件方差至多 $C L^P B_j^2$。确实在 $m_j\ge1$ 时
$$
              m_j^2\,\mathbb E[b_j^{-1}\mid m,p]
                      =m_j^2\frac{d/2+m_j+p_j}{d/2+m_j-1}
                      \le C L^2 ,
$$
而 $m_j=0$ 时无此项。在 $\mathcal A^c$ 上用 $g\le\sqrt t$ 和普通次数的指数尾，得 $\mathbb E[R^2\mathbf1_{\mathcal A^c}]\le C(1+t+V)^P e^{-cL}$，这里及下文可增大 $P$、减小 $c$。鞅等距给出 (1)。

## 可以事后从大量扫描中选择

取 $g=(b+1/t)^{-1/2}$。沿[大方差方向 (1)](quotient.md#结论)的假设，取同一 $\sigma$ 和积分 $[\,\cdot\,]_\sigma$，令 $z=\sqrt{t/E_v}\,D_h^{-1}v$，在 $E_v=0$ 处取零。存在固定 $\kappa>0$，使每个 $t$ 事先选取的非空扫描规则族 $\mathcal B_t$ 若满足 $|\mathcal B_t|\le\exp(t^\kappa)$，则
$$
   \boxed{\qquad
      \left[E_v\frac{\inf_{w\in\mathcal B_t}\|z-w(n)\|_1^2}{t}
      \right]_\sigma\gtrsim [E_v]_\sigma .
            \qquad}                                                  \tag{4}
$$
规则关于 $t$ 取可测，允许各规则的平方和预算为任意同一常数。和[确定表族 (6)](family.md#不可从较小的族中选出)相比，这里每个规则均可自行依次选择下一点且可用该点的全部单点函数。

证明时把 $B_j>t^{-1/4}$ 的系数改为零，仍然观察该数以决定后续步骤。改动共 $O(t^{1/2})$ 处，按[对角界 (5)](family.md#给定表后的归一)，在 $\mathcal N$ 上改动部分的平方型为 $O(t^{1/2})$。对改动后的规则，给定 $m,p$ 在 $\mathcal A$ 上时，鞅差绝对值至多 $C L^P t^{1/4}$，条件方差之和至多 $C L^P$。故取 $s=t^{3/8}$ 有
$$
       \Pr(|R|>s\mid m,p)\le 2\exp[-c t^{1/8}/L^P].
$$
这里用鞅 Bernstein 界，亦可在 $|\theta|\le c L^{-P}t^{-1/4}$ 下逐个将条件矩母函数界为 $\exp(C\theta^2 L^P B_j^2)$。取 $L=\lceil t^{2\kappa}\rceil$，$\kappa$ 充分小，使 $t\ge C L^6$ 且 $t^{1/8}/L^P\ge t^{2\kappa}$ 对大 $t$ 成立。用 (3) 和坏集合上的二阶矩，
$$
     \Pr(w^\mathsf T D_h C^0 D_h w>2s^2)
        \le s^{-2}\mathbb E[R^2\mathbf1_{|R|>s}]
        \le C(1+V+t)^P e^{-c t^{2\kappa}} .
$$
其中在 $\mathcal A$ 上 $R$ 本身有多项式上界。取并后在 $\mathcal N$ 上所有原规则的平方型同时为 $O(t^{3/4})$，例外对所用积分只给任意高阶小量，因 $V$ 为 $u^{-1}$ 的多项式且 $t\ge\sigma$。按对角界，误差向量的平方型至多 $C\|z-w(n)\|_1^2$，故由二次型三角不等式及 $v^\mathsf T C^0 v=(E_v/t)z^\mathsf T D_h C^0D_h z$ 即得 (4)。

这仍没有处理看完整张表后再共同修改大量已看位置的系数。一般的被动标记对数差分允许这种依赖。
