# 给定全图较低精度的次数

研究推导，待复核。仍在[顺次查看总表](predict.md)的有限图上，保留主动与被动普通半度数 $p,m$ 和 $n=m+K$。这次在给定 $b$ 后独立再抽
$$
             S_j\sim\operatorname{Poi}(s b_j)
                       \qquad (1\le s\le t).
$$
在看 $n$ 前就把整张 $(S,p)$ 给出。允许用这些资料来选取顺序、各点的函数 $f_j$，后续仍按 $n$ 逐点决定。$S$ 与 $K$ 在给定 $b$ 后独立，不是 $K$ 在较早时刻的值。设
$$
    \eta(n_j)=\sqrt{\frac{t}{1+n_j}},\quad
      D_\eta=\operatorname{diag}(\eta(n_j)),\quad
      w_j=f_j(n_j),\quad B_j=\|f_j\|_\infty,\quad
          \sum_j B_j^2\le1 .
$$
$C^0$ 仍只用 $n$ 计算。存在 $C,c,P>0$ 使
$$
   \boxed{\quad
     \mathbb E[w^\mathsf T D_\eta C^0 D_\eta w]
           \le C s L^P\,\mathbb E\sum_j B_j^2
                              +C(1+t+V)^P e^{-c L}
            \qquad (L\ge2,\ t\ge C s L^8).
             \quad}                                                   \tag{1}
$$

沿[大方差方向 (1)](quotient.md#结论)，取 $0<\epsilon\le1$，$1\le s\le t^{1-\epsilon}$，令 $z=\sqrt{t/E_v}\,D_\eta^{-1}v$，在 $E_v=0$ 时取零。有 $\kappa=\kappa(\epsilon)>0$，对每个 $t$ 至多 $\exp(t^\kappa)$ 个这类规则组成的非空族 $\mathcal B_t$，均有
$$
    \boxed{\quad
       \left[E_v\frac{\inf_{w\in\mathcal B_t}
              \|z-w(n,S,p)\|_1^2}{t}\right]_\sigma
                         \gtrsim [E_v]_\sigma .
            \quad}                                                    \tag{2}
$$
括号中的平均包括 $S,p$，规则及 $s$ 关于 $t$ 取可测，允许把预算一换成常数。

## 单点多项式导数

给定 $m,p,S$ 后各点条件独立，$K_j$ 给定 $b_j$ 后仍按原分布。省略单点下标，$b$ 的密度正比于 $b^m a^p\,d\rho_S$，其中
$$
   a=1-b,\qquad \rho_S(db)=b^{S+d/2-1}e^{-s b}db,\qquad
                r(b)=\frac{\sqrt{1+s b}}s.
$$
若 $S\le s+L\sqrt s$，$p\le L$，则对 $\deg Q\le L$ 和 $j\ge0$，
$$
       \int r^j |Q^{(j)}|a^p\,d\rho_S
           \le C L^2(C L^4)^j \int |Q|a^p\,d\rho_S .
                                                                    \tag{3}
$$
给出端点处的细节。取 $R(b)=r(b)/(100L)$，对每个 $0<b<1$ 可从 $b$ 出发，在一侧取长 $R(b)$ 的区间 $I_b\subset[0,1]$，使其上
$$
          y^S e^{-s y}\ge c b^S e^{-s b},\qquad y\ge b/2 .
$$
当 $s b<1/2$ 时向右即可。当 $s b\ge1/2$ 时，$R(b)\le b/2$，按 $S\ge s b$ 或 $S<s b$ 向右或向左。此时对数比下界可用 $S=s b$，损失至多 $C s R(b)^2/b\le C$。若本要向右却到达端点，则改向左，因 $S-s b\le L\sqrt s+sR(b)$，$b\ge1/2$，多损失至多 $C(S-s b)R(b)/b\le C$。

在 $I_b$ 上对 $a^p Q$ 用 Markov 界及最大值旁的小区间，和[全区间的论证](predict.md#单点估计)一样有
$$
     r(b)^j |a^p Q^{(j)}(b)|
       \le \frac{C L^2 (C L^4)^j}{R(b)}
                    \int_{I_b}|(1-y)^p Q(y)|\,dy .
$$
若 $y\in I_b$ 则 $R(y)\asymp R(b)$，$|b-y|\le C R(y)$。按 $\rho_S(db)$ 积分后交换次序，只需
$$
   \int_{\{b:y\in I_b\}} (b/y)^{d/2-1}\,\frac{db}{R(b)}\le C_d .
$$
对 $d\ge2$ 由 $b\le2y$，对 $d=1$ 用 $\sqrt{y/b}\le1+C\sqrt{R(y)/b}$ 即可。这证明了 (3)。

## 单点估计和条件方差

对 $p,S$ 在上述范围、任意有界实 $f$，有同一 $\psi_{p,S,f}$ 使所有 $m\le L$ 满足
$$
 \begin{aligned}
      \mathbb E[\psi_{p,S,f}(b)\mid m,p,S]
              &=\mathbb E[m\eta(n) f(n)\mid m,p,S],\\
            \|\psi_{p,S,f}\|_\infty&\le C\sqrt s L^P\|f\|_\infty .
 \end{aligned}                                                       \tag{4}
$$
确实取 $F(b)=\mathbb E[\eta(K) f(K)]$，$K\sim\operatorname{Poi}(t b)$。用 Poisson 概率比的同一导数计算及 $\mathbb E\eta(K)^2=(1-e^{-t b})/b$，可得
$$
      |F^{(k)}(b)|\le\sqrt{k!}(t/b)^{k/2}b^{-1/2}\|f\|_\infty .
$$
对 $\deg Q\le L$，欲表示的泛函为
$$
       \int a^p \sum_{k=0}^L
            \frac{b^k}{t^k k!}(b Q')^{(k)} F^{(k)}\,d\rho_S .
$$
展开 $(bQ')^{(k)}$，对两项分别用
$$
  \frac{b^{(k+1)/2}}{r^{k+1}}\le s^{(k+1)/2},\qquad
  \frac{b^{(k-1)/2}}{r^k}\le s^{(k+1)/2}\quad(k\ge1).
$$
由 (3)，泛函范数在 $L^1(a^p\rho_S)$ 中至多
$$
        C L^6\sqrt{s}\,\|f\|_\infty
                     \sum_{k=0}^L (C L^4\sqrt{s/t})^k .
$$
若 $t\ge C s L^8$ 即得 (4)，仍用 Hahn–Banach 延拓。对超出范围的 $p,S$ 取 $\psi=0$。

置 $R_j=m_j\eta(n_j) f_j(n_j)-\psi_{p_j,S_j,f_j}(b_j)$。给定 $n$ 后 $m$ 与 $(p,b,S)$ 条件独立。于是
$$
    w^\mathsf T D_\eta C^0 D_\eta w
             \le \mathbb E[(\textstyle\sum_j R_j)^2\mid n,p,S].
                                                                    \tag{5}
$$
给定 $m,p,S$，若所有 $m_j,p_j\le L$，$S_j\le s+L\sqrt{s}$，则按扫描顺序 $R_j$ 是鞅差，条件方差至多 $C s L^P B_j^2$。确实若 $m\ge1$，令 $\gamma=d/2+m+S$，则对 $b^{\gamma-1}a^{p+1}e^{-s b}$ 分部给出
$$
        (\gamma-1)\mathbb E[1/b-1\mid m,p,S]
                         =p+1+s\mathbb E[a\mid m,p,S].
$$
再用 $\eta(m+K)\le\eta(K)$ 即可。普通次数的指数尾和 Poisson 上尾使坏集合概率至多 $C V e^{-cL}$。故由 (5) 和鞅等距得 (1)。

最后，在 $\mathcal N$ 上 $(D_\eta C^0 D_\eta)_{jj}\le C$。证明 (2) 时，仍清零 $B_j>t^{-1/4}$ 的系数。在好集合上，余下鞅差绝对值至多 $C L^P t^{1/4}$，条件方差和至多 $C L^P s$。故 $\sum_j R_j$ 在 $t^{1/2-\epsilon/8}$ 之外的尾至多
$$
    2\exp\{-c L^{-P}\min(t^{3\epsilon/4},t^{1/4-\epsilon/8})\}.
$$
取 $L=\lceil t^{2\kappa}\rceil$，$\kappa$ 充分小，按[扫描族的结尾](predict.md#可以事后从大量扫描中选择)对 (5) 截尾并取并即得 (2)。这个估计仍留有两种资料之间的精度差，尚未证明被动标记的实际方向能用这些规则逼近。
