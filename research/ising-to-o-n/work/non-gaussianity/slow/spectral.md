# 由低一次的 Appell 范数控制紧接的一次

**研究推导，待复核。** 对给定早期历史的振幅窗，若已知所有低次 Appell 张量的锐方向二阶矩界，则紧接的一次至多额外付一个与次数无关的 $n$ 的固定幂。使用[多个高频槽](multiband.md)，只对一枚低频槽枚举格胞。这个结论可以用在一批矩阵的共同停时上。没有说明在连续报告时如何去掉最后的固定幂。

## 结论

采用[多个高频槽的结论](multiband.md#结论)的 $I,R,n$，后方真面与 $I$ 的间隙至少 $R/n^{C_0}$，$C_0$ 固定。令 $E_s$ 表给定该页实际资料后的条件均值，读数已归一为 $Q=q_I/\sqrt Y$。记
$$
   \mathcal A_j=\left.\nabla_z^{\otimes j}
                \frac{\exp(z\cdot Q)}{E_s\exp(z\cdot Q)}\right|_{z=0},
   \qquad
   L_j=\sup_{\|T\|_{\rm HS}=1}
              \left(E_s|\langle T,\mathcal A_j\rangle|^2\right)^{1/2}.
$$
约定 $L_0=1$。$L_j^2$ 是[加噪判据](../arrival/gram.md)中未加噪张量二阶矩的算子范数，除去了 $Y^j$。张量可不对称。

任给 $P>0,\ B>0$，有只依赖固定参数的 $C$，使除概率 $O_P(n^{-P})$ 外，在所有时刻同时有下列推论。对于任意 $1\le k\le n$ 和任意 $n^{-B}\le a\le1$，
$$
   \boxed{\qquad
    L_j\le j!\,a^j\ \ (1\le j\le k)
      \quad\Longrightarrow\quad
                  L_{k+1}\le n^C (k+1)!\,a^{k+1}.
         \qquad}                                                   \tag{1}
$$
特别 $k\ge n^\kappa$ 且 $\kappa>0$ 固定时，额外的 $n^C$ 在开 $k+1$ 次方后趋一。无需假设报告给定的 $Q$ 各方向有同一高阶矩常数。

## 方向上的粗四阶矩

以下使用[多个高频槽 (3)](multiband.md#结论)的同一批好历史，上限预先取到 $4n+4$。用 $\|\cdot\|_{p,s}$ 记当前条件范数，$K_j$ 记 $Q$ 在该条件律下的累积量。粗界给出
$$
    L_j\le n^{C j},\qquad
    \|K_j\|_{\rm op}\le n^{C j}
$$
于对应范围，第二式 $j\ge2$，可将槽任意分成两个非空组。对任意单位向量 $u$ 置 $X_u=u\cdot(Q-E_s Q)$，则
$$
           \|X_u\|_{2k+2,s}\le n^C .
$$
确实其 $j$ 阶标量累积量的模至多为 $n^{Cj}$，直接按分拆求矩，至多再乘 $(2k+2)^{2k+2}$，开根即可。

对任意 $k$ 次表 $T$ 还有
$$
        \|\langle T,\mathcal A_k\rangle\|_{4,s}
                          \le n^{C k}\|T\|_{\rm HS}.                \tag{2}
$$
令 $V(z)=\log E_s e^{z\cdot Q}$，$U(z)=e^{z\cdot Q-V(z)}$。用形式恒等式
$$
             U(z)U(w)=U(z+w)e^{V(z+w)-V(z)-V(w)} .
$$
对 $z,w$ 各取 $k$ 次导数，再分别与 $T$ 配对。每项有一份 $\mathcal A_l$，其余标签在若干 $K_{j_i}$ 内，每一块都碰到两边。把 $T$ 展成矩阵，行取保留给 $\mathcal A_l$ 的标签，列取交给累积量的标签。于是 $\mathcal A_l$ 的系数表是两份这种矩阵与中间累积量算子张量积的收缩。范数至多
$$
                 \|T\|_{\rm HS}^2\prod_i\|K_{j_i}\|_{\rm op}
                   \le \|T\|_{\rm HS}^2 n^{C(2k-l)} .
$$
对没有累积量的项用张量积的 Hilbert–Schmidt 范数。再对 $\mathcal A_l$ 用 $L_l$，按不超过 $(Ck)^{Ck}$ 个项相加，即得平方多项式的二阶界，从而有 (2)。

## 一枚给定方向

设 (1) 的假设成立。对单位向量 $u$，以 $K_{r+1}(u)$ 表对一个槽与 $u$ 缩并后的 $r$ 次表。则
$$
          K_{r+1}(u)=E_s[X_u\mathcal A_r],\qquad
      \|K_{r+1}(u)\|_{\rm HS}\le L_1 L_r\le r!\,a^{r+1}
                    \qquad (1\le r\le k).
$$
等式由 $E_s[X_u U(z)]=\partial_u V(z)-\partial_u V(0)$ 得到，范数按任意单位表取 Cauchy。将 $U$ 沿 $u$ 求导，再取 $k$ 阶系数，与对称表 $T$ 缩并有
$$
 \begin{aligned}
   \langle u\otimes T,\mathcal A_{k+1}\rangle
       &=X_u\langle T,\mathcal A_k\rangle\\
       &\quad -\sum_{r=1}^k\binom kr
             \langle T,K_{r+1}(u)\otimes\mathcal A_{k-r}\rangle .
 \end{aligned}
$$
求和部分的二阶范数至多为
$$
      \|T\|_{\rm HS}\sum_{r=1}^k\binom kr r!\,a^{r+1}
                                   (k-r)!\,a^{k-r}
               =k\,k!\,a^{k+1}\|T\|_{\rm HS}.
$$
第一项按 $p=k+1,\ p'=p/(p-1)$ 用 Hölder，其二阶范数至多为
$$
 \begin{aligned}
           \|X_u\|_{2p,s}\|\langle T,\mathcal A_k\rangle\|_{2p',s}
         &\le n^C
             \big(k!\,a^k\big)^{1-2/p}
                  (n^{C k})^{2/p}\|T\|_{\rm HS}\\
         &\le n^{C'} k!\,a^{k+1}\|T\|_{\rm HS}.
 \end{aligned}
$$
第一行用二阶和 (2) 插值。最后只损失 $a^{-(1+2k/p)}\le n^{3B}$ 及 $n$ 的固定幂。因此对任一固定槽已取定单位方向的表，得到了所需上界。非对称 $T$ 可先对称化。

## 只枚举一枚低频槽

固定 $A>0$ 充分大，只依赖 $B$ 和[频率估计 (3)](multiband.md#结论)中的常数。取 $d$ 为不大于 $R n^{-A}$ 的最大二进整数，若无则取一。对一个 $k+1$ 次的单位表，先取各槽全部在 $1-P_d$ 中的部分。若 $d=1$ 则此部分为零，否则对 $G_{k+1,k+1}$ 的两组共 $2(k+1)$ 个槽全用 (3)，得此部分所给二阶范数至多
$$
                   n^{C(k+1)}(d/R)^{c(k+1)}
                               \le n^{-B(k+1)}\le a^{k+1}.
$$
其余部分按第一个落在 $P_d$ 中的槽分开，有 $k+1$ 份。每份用 $P_d$ 像内的正交基展开这一个槽，基的个数至多
$$
                        C(1+R/d)^3\le C' n^{3A}.
$$
其余 $k$ 个槽组成的系数表的范数平方和不超过一。对各项用上节给定方向的界，按 Cauchy 相加只须再付 $C n^{3A/2}$。最后合并 $k+1$ 份，得到 (1)。
