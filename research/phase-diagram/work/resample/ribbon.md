# 沿一条格路比较两端的响应

研究推导，待复核。用[两块近邻响应](sandwich.md)的真实等向零场记号，$N=k+l,\ k,l\in\{1,2\}$。边强在给定正紧区间，最大度有上界。$F(q)$ 为有界逐点不减的测试。记
$$
 C_i=\operatorname{Cov}(F,q_i),\quad A_{ij}=\operatorname{Cov}(F,K_{ij}),
                  \quad B_{ij}=-\operatorname{Cov}(F,H_{ij}).
$$
若 $i,j$ 之间有一条长 $m$ 的路径，则存在只依赖上述界和分量数的 $D>1$，使
$$
 \boxed{\qquad
   D^{-m-1} C_i\ \le\ \min(A_{ij},B_{ij})
       \le \max(A_{ij},B_{ij})\ \le\ D^{m+1} C_i .
       \qquad}                                                       \tag{1}
$$
不必有 $ij$ 这条直接边。特别地，对原图在两点间增加一条新键时，对任意递增测试在零增量处的两组热响应都如此控制。$m=0$ 时直接读 $K_{ii}=q_i/k,\ H_{ii}=(1-q_i)/l$。

## 在低振幅处插入一项

为区别各点，暂以 $w$ 为一处指定位置，给定 $q_w=s$ 的其余表律记作 $\mu_s$，协方差记作 $\operatorname{Cov}_s$，$F_s$ 是代入 $s$ 的测试，$p(s)=\mu_s F_s$。写 $\pi=\mathrm{Beta}(k/2,l/2)$。给定任一位置的其余表仍满足 FKG，随 $s$ 随机增加，且对 $0<s<t<1$，
$$
      R=d\mu_s/d\mu_t\quad\text{递减},\qquad
                              C^{-1}\le R\le C .
$$
递减来自格条件，界来自单点星的有限作用。

取逐点递增的 $U(q)\in[0,1]$。若关于其余坐标 $U_t-a U_s$ 递增，$a>0$，则
$$
   a\operatorname{Cov}_s(F_s,U_s)
       \le C\operatorname{Cov}_t(F_t,U_t)+2[p(t)-p(s)] .             \tag{2}
$$
先用 $\mu_s$ 的正关联，将左端放大到 $\operatorname{Cov}_s(F_s,U_t)$。换成 $F_t$ 只付 $\mu_s(F_t-F_s)\le p(t)-p(s)$。又
$$
   \operatorname{Cov}_s(F_t,U_t)
    =\operatorname{Cov}_t(F_t,R U_t)
              -(\mu_s U_t)\operatorname{Cov}_t(F_t,R).
$$
第一项由 $(C-R)U_t$ 递增而受 $C\operatorname{Cov}_t(F_t,U_t)$ 控制。第二项只付 $\mu_t F_t-\mu_s F_t\le p(t)-p(s)$。

以下取 $U=K_{ij}$ 或它乘上一批不读 $q_w$ 的 $[0,1]$ 值非负递增因子。则对 $s<t$，(2) 中可取
$$
       a=c\quad(w\ne i,j),\qquad a=c\,t/s\quad(w=i\text{ 或 }j).
                                                                    \tag{3}
$$
事实上对 $Z$ 为第一块角配分，$Z^2K_{ij}$ 及所有 $Z^2\partial_{q_r}K_{ij}$ 都有非负幂级数系数。对均值用普通正展开，导数中两角矩的协方差在圆周上用[和差角的平方](drop.md#单角回归)，符号上用[双副本和差变量](../axis/comparison.md#标量比较)。以半径为展开变量时，在每点反号给偶次数；对 $q_r$ 的导数在零处连续。若 $w$ 是端点，$K_{ij}$ 在 $q_w=0$ 恒零，故当 $r\ne w$ 时上述两式中每个非零项都至少含一份 $q_w$。单星改变的配分比有统一界。因此 $K_{ij}(t)-a K_{ij}(s)$ 非负且关于其余各点递增，乘上所述因子仍然如此。另在端点有 $K_{ij}\le C q_i$，因为固定其余角后，本点向量均值的模长至多是 $q_i$ 乘入射边强之和。

当 $U$ 满足 (3)，有
$$
    \operatorname{Cov}(F,U)
       \le C\big[\operatorname{Cov}(F,q_w U)+ C_w\big].             \tag{4}
$$
先分解为给定 $s$ 的条件协方差及条件均值的协方差。后者对任一绝对值有界的第二读数都至多是 $C_w$ 的常数倍。确实对递增 $p$ 按阈值积分，$\mathbb E[s\mid s>r]-\mathbb E[s\mid s\le r]$ 在 $0<r<1$ 有统一正下界。条件协方差的积分在 $s\ge1/4$ 可直接补入 $s$。在 $s<1/4$ 用 (2) 并将 $t$ 按 $\pi$ 在 $[1/2,3/4]$ 上平均；$p(t)-p(s)$ 的这部分双积分至多 $4C_w$，因为 $t-s\ge1/4$。最后
$\int s\operatorname{Cov}_s(F_s,U_s)\,d\pi(s)\le\operatorname{Cov}(F,q_w U)$，
给出 (4)。

## 旋转分部及端点截断

取简单路径 $i=p_0,p_1,\ldots,p_m=j$，$m\ge1$。令
$$
       R_0=\prod_{a=1}^{m-1}q_{p_a},\qquad
       \psi(s)=\min(s/\epsilon,1),\qquad W=\psi(q_i)R_0 ,
$$
其中 $0<\epsilon<1/4$ 是只读图参数上界和下界的小常数。先取光滑 $F$，记 $F_v=\partial_{q_v}F$。用 $X_jY_i$ 的全体转动，测试为 $W(F-\mu F)$。截断处可按分段分部或光滑逼近。得
$$
 \begin{aligned}
  \operatorname{Cov}(F,W K_{ij})={}&\operatorname{Cov}(F,W H_{ij})
       +2\mu\sum_v F_v W K_{jv}H_{iv}\\
      &+2\sum_{a=0}^{m-1}\operatorname{Cov}
                       (F,(\partial_{p_a}W)K_{j p_a}H_{i p_a}).
 \end{aligned}                                                       \tag{5}
$$
$\partial_{p_a}$ 为对该点平方长度求导。若 $U,V$ 是 $[0,1]$ 值的两个递增函数，$H$ 是 $[0,1]$ 值的递减函数，则
$$
 \operatorname{Cov}(F,UH)\le\operatorname{Cov}(F,U),\qquad
 \operatorname{Cov}(F,UV)\le\operatorname{Cov}(F,U)+\operatorname{Cov}(F,V).
$$
只用 $U(1-H)$ 及 $U+V-UV$ 递增。故首项至多 $\epsilon^{-1} C_i+\sum_{a=1}^{m-1} C_{p_a}$，且 (5) 中每个 $a>0$ 的协方差至多再多付 $A_{p_a j}$。第二项逐表用[相邻角点积比较](sandwich.md#将交叉项改到有利的方向)，
$$
         W K_{jv}\le \epsilon^{-1} C^m K_{iv},
        \qquad\mu\sum_v F_v T_{iv}=\alpha C_i .
$$

剩余 $a=0$ 的协方差为
$$
     \operatorname{Cov}\left(F,\psi'(q_i)(1-q_i)U/l\right),
                             \qquad U=R_0 K_{ij}.
$$
第二读数有独立于 $\epsilon$ 的界，因为 $K_{ij}\le C q_i$。按 $q_i=s$ 作条件分解，两份均值的协方差至多付 $C C_i$。给定 $s$ 的协方差平均至多为
$$
     \frac1\epsilon\int_0^\epsilon
                         \operatorname{Cov}_s(F_s,U_s)\,d\pi(s)
       \le C\epsilon^{k/2}\operatorname{Cov}(F,W K_{ij})+C C_i .     \tag{6}
$$
事实上再次将 (2) 在 $t\in[1/2,3/4]$ 平均，端点 (3) 多给因子 $s$，而 $\epsilon^{-1}\int_0^\epsilon s\,d\pi(s)\le C\epsilon^{k/2}$。该 $t$ 区间上 $\psi(t)=1$，可用正关联把条件协方差平均放大到 $\operatorname{Cov}(F,\psi(q_i)U)$。差额 $p(t)-p(s)$ 用 $s/\epsilon\le1$ 即可。选小而固定的 $\epsilon$，即可在 (5) 吸收 (6)。

## 路长常数

对 $R_0$ 的因子及 $q_i$ 依次使用 (4)，其中 $\operatorname{Cov}(F,q_i R_0 K_{ij})$ 可由 $\operatorname{Cov}(F,W K_{ij})$ 的常数倍加 $C C_i$ 控制。确实给定 $q_i$ 后只用 $q_i\le\psi(q_i)$，条件均值项如前处理。

为避免这一做法在每次递推中都损失指数，把 (5) 直接用于**仍带路径权**的量。写
$$
  L_a=\operatorname{Cov}\left(F,
            \psi(q_{p_a})\prod_{a<d<m}q_{p_d}\ K_{p_a j}\right),
                                     \qquad 0\le a<m .
$$
(5) 中 $a>0$ 的导数项含有 $\prod_{a<d<m}q_{p_d}K_{p_a j}$。在该点用 (4) 和上一段的 $\psi$ 比较，故该项实际只须付
$$
             C(L_a+C_{p_a})+
                        \epsilon^{-1} C_i+\sum_{0<d<a} C_{p_d}.
$$
对任一后缀同理。由近邻比较 $C_{p_a}\le C^a C_i$。因此调整固定常数后，
$$
             L_a\le C^{m+1}C_i+C\sum_{a<d<m} L_d ,
$$
反向递推得 $L_0\le C_1^{m+1} C_i$。此时只在最外层沿整条路径去权一次，即得 $A_{ij}$ 的上界。以 $1-q$ 及 $-F$ 交换两块得 $B_{ij}$ 上界。下界用
$A_{ij}\ge g_{ij}C_i/k,\ B_{ij}\ge g_{ij}C_i/l$，再沿路径把各单边角下界相乘，利用 FKG 补回路径上的所有平方半径，得 $g_{ij}\ge c^{m+1}$。一般有界递增测试由逼近得到。
