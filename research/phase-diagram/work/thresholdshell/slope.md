# 一条有限增压带上的统一检验

研究推导，待复核。三维最近邻球面，固定任意有限 $N\ge2$。取 $a\in\mathcal D_N$，$a<b$，假定整个 $J=[a,b]$ 上 $m_*=0$。特别允许 $a=\beta_*$、$\beta_*<b<\beta_c$，中间无需判别哪些点可和。下文用增压带的正斜率直接支付周期零模。

## 结论

取 $R=2^j$，固定充分大的常数 $L,C_0$，设
$$
    u_j=(L/R)^3,\qquad
    n_j=\left\lceil C_0 R^{3/2} d_N(R)\right\rceil_{\rm even},
    \qquad
    d_N(R)=\begin{cases}1& N\le4,\\ \log(2R)& N\ge5.\end{cases}
$$
在同一边长 $n_j$ 的偶周期上取 $u\in[u_j/8,u_j]$，由每点增压 $P_n(\beta,h)=u$ 定正场 $h=b_{\beta,n}(u)$，磁化记为 $M_n$。如[两盒位移检验](../response/offset.md#结论)，令 $z$ 为从 $Q_{R/8}$ 和 $R e_1+Q_{R/8}$ 各独立均匀取一点之差。写
$$
      V_R(\beta;z,u)
       =\frac{\langle W_{R,z}^\circ\rangle_{\beta,h,n}
                    -\langle W_{R,z}^\circ\rangle_{\beta,0,n}}{hM_n}
$$
为[有限周期的两处薄壳读数](../response/finite.md)，函数采用[未知参数版](../response/parameter.md)，固定 $0<c<1/3$ 的内半径幂和精度六。改变 $\beta$ 或 $u$ 不改该函数。取
$$
        I_j=\frac1{\log 8}\int_{u_j/8}^{u_j}
               \mathbb E_z\int_a^b
                   R\,\frac{h^2}{u}\,V_R(\beta;z,u)\,d\beta\,
                                                     \frac{du}{u}.
$$
则对任意 $\varepsilon>0$，$L,C_0$ 取充分大后有
$$
   \boxed{\qquad
     \liminf_{k\to\infty}\frac1k
             \sum_{j=j_0}^{k}\min\{I_j,4|J|\}
                       \ge (18/64-\varepsilon)|J| .
           \qquad}                                                  \tag{1}
$$
$j_0$ 为固定充分大整数。因而 $I_j\ge |J|/8$ 必须出现在正下密度的二进半径上。截断使得即使只有一个可和右端就足以产生很大的单项，也不能用孤立的特别大值支付整个平均。与[无权的两个分支](../response/alternative.md)相比，这里把温度方向改用 $h^2/u$ 权，在全段发散时所需周期从 $R^{39}$ 缩至上列量级。该检验还在任何 $a\in\mathcal D_N$ 上适用，只需从 $a$ 到 $b$ 都无磁化。

## 只用有限周期的格点下界

在本节令 $n=n_j$，$u$ 在所述带上，写
$$
         q=hM_n/u,\qquad A=u/h,\qquad 1\le q\le 2 .
$$
最后一个双边界仅用有限图 Lee–Yang 乘积。固定很小的 $\delta>0$。对 $B=Q_{R/8}$，$\bar s_B$ 为盒平均。任意单位向量 $v$，由[逐点棋盘 (7)](../anisotropy/range.md#增压与一个行列式)得到
$$
      \Pr_{\beta,0,n}\{v\cdot\bar s_B> t A\}
                                     \le e^{-(t-1)|B|u}.
$$
取球面上有限网，使每个向量的模至多为其与网点的最大内积的 $1+\delta$ 倍。用并集界再对 $t>1$ 积分，得
$$
       \langle|\bar s_B|^2\rangle_{\beta,0,n}
        \le A^2(1+\delta)^2
             \left[1+C_{N,\delta}
                 \left(\frac1{|B|u}+\frac1{(|B|u)^2}\right)\right]
        \le (1+4\delta) A^2                                      \tag{2}
$$
只需最后取 $L$ 充分大，因 $|B|u\gtrsim L^3$。这里在 $A$ 的单位上积分，尾项保留 $A^2$。

令 $D_{z,n}$ 为长键点积的有场减零场。两盒互为中垂面的反射像，故有场态用反射正性、零场态用 Cauchy，
$$
             \mathbb E_z D_{z,n}\ge M_n^2-(1+4\delta) A^2 .
$$
于是[有限导数式 (3)](../response/finite.md#有限体积导数)给
$$
 \begin{aligned}
     \mathbb E_z\,R(h^2/u)V_R
       &\ge \partial_\beta\left(\frac{R h^2}{2u}\right)
                +3\left(q-\frac{1+4\delta}{q}\right)
                            -O\left(\frac{R^{-5}h^2}{u^2}\right)\\
       &\ge \partial_\beta\left(\frac{R h^2}{2u}\right)
                +6\partial_{\log u}\log\frac{u}{b_{\beta,n}(u)}
                                      -12\delta-O_L(R^{-2}).         \tag{3}
 \end{aligned}
$$
这里 $q-q^{-1}\ge2(1-1/q)$，且 $1-1/q$ 是所示对数导数。误差中 $h^2/u\lesssim1$，可在棋盘下界或直接由单点配分的高温展开得到。具体在零场给定一个轴的绝对投影与其余分量后，符号为铁磁 Ising，$e^{h\sum X_i}$ 的条件平均至少为 $\prod\cosh(h|X_i|)$。用 Jensen 及 $\mathbb E X_i^2=1/N$ 即有 $P_n(\beta,h)\gtrsim h^2$ 于 $h\le1$。

## 在压强反函数上换周期

令 $b_\beta(u)$ 为体增压反函数。由[窄层撤场的周期误差 (1)](../rootwave/pressure.md#全温度的实场)在两侧 $P_\beta=(1\pm\delta/2)u$ 比较，取 $C_0$ 充分大，有
$$
        |\log b_{\beta,n_j}(u)-\log b_\beta(u)|\le 2\delta .
$$
确实误差除以 $u$ 至多为 $C((d_N(n_j)/(n_j\sqrt u))^2+d_N(n_j)/(n_j\sqrt u))$，而同温反函数随增压的相对变化受凸性控制。没有对有限周期导数直接作极限估计。

沿温度积分时，(3) 的第一项至少为 $-C R u^{3/8}$，因为 $a\in\mathcal D_N$ 及[真实场下界](../disorder/average.md#任意分量数下的弱场幂次下界)给 $b_a(u)\lesssim u^{11/16}$。此误差为 $O_L(R^{-1/8})$。再按 $\log u$ 积分，反函数只需在两个端点换成体极限，得到
$$
      I_j\ \ge\
        \frac6{\log 8}\int_a^b
        \log\frac{u_j/b_\beta(u_j)}{u_{j+1}/b_\beta(u_{j+1})}\,d\beta
                        -C\delta |J|-O_L(R^{-1/8}) .                \tag{4}
$$
体极限也有 $1\le q\le2$，故正项至多为 $3|J|$，用 $\min\{I_j,4|J|\}$ 仍保留 (4)。

最后在 $j$ 上相加。由[无磁化时一致弱场上界](../sampling/sparse.md)，三分量起用[一致幂界](../anisotropy/combine.md)，XY 用[终点估计 (3)](../response/cut.md#结论)及 Ginibre，有 $P_\beta(h)\lesssim h^{1+3/61}$，故
$$
                       u/b_\beta(u)\lesssim u^{3/64}.
$$
在固定的第一档 $u_{j_0}/b_\beta(u_{j_0})$ 有统一正下界。于是 (4) 的首项取平均后下极限至少为 $6(3/64)|J|$。令 $\delta$ 按 $\varepsilon$ 取定即得 (1)。

这个下界不预设有场反应斜率在每个温度或每个小场离零。尚须为同一个归一化的薄壳期望差给出严格较小的上界，或者排除正下密度的增长。
