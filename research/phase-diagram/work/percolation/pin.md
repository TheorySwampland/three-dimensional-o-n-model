# 只在三个分量内固定远壁给出自由符号长路

研究推导，待复核。用[纵轴比较](longitudinal.md)的有序点 $\beta$，这里 $N\ge3$。固定
$$
      \phi_0=\pi/6,\qquad b=1/40,\qquad a=1/12,\qquad
     \alpha=n^{-b},\qquad r=\lfloor n^a\rfloor,\qquad
                        l=\lceil C_*\log n\rceil .
$$
对充分大的固定 $C_*$，若有限格盒 $B$ 包含 $z+Q_{\lfloor n/8\rfloor}$，则
$$
 \boxed{\quad
 \sup_{0\le v\le n^{-1/3}}
  \nu\!\left[\Pr^{\rm free}_{B,\,\beta-2\alpha,\,q^{[v]}}
    \left(z+Q_l\not\longleftrightarrow
                 z+\partial_{\rm in} Q_{4r}\right)\right]
                     \le C n^{-2+\delta+3a+b}.
       \quad}                                                       \tag{1}
$$
这里 $\nu$ 是零场磁化沿 $X$ 的纯态，$q=|X|$，符号 FK 只用普通边。事件要求一条实际路，首次抵达内表面前全在 $z+Q_{4r}$ 中，抽图却是在较大的 $B$ 上。此点在去掉小场时要保留。

## 保留空轴的条件图

先用斜场周期律 $\mu=\mu^{\phi_0}$。取 $Z\perp X,Y$，给定 $\mathcal W$ 为 $(X,Y,Z)$ 外的全部分量，剩余半径 $R_i$ 已定。条件图 $\lambda$ 为三分量单位球面，普通边强 $\beta R_i R_j$，齐次斜场乘 $R_i$。$X_i,Y_i,Z_i$ 仍记实际分量，含半径。若 $N=3$ 则 $R_i=1$。

取 $U=Q_{\lfloor n/32\rfloor}$，$S$ 为其外邻点。将 $S$ 上三分量都钉到 $R_j e_Y$，得到内部律 $\lambda^+$。对每张 $\mathcal W$，有
$$
           \lambda^+|_{q_U}\ \preceq\ \lambda|_{q_U}.               \tag{2}
$$
事实上，在 $\lambda$ 中沿 $Y$ 给 $S$ 增加非负场。给定 $q$ 后是 $X$ 符号及 $Y,Z$ 圆周两套图，各有同向非负场，半径分别为 $q_i$ 和 $\sqrt{R_i^2-q_i^2}$。如[两块半径格条件](../resample/spray.md#半径的最大外界和最小外界)，两份配分之积给 $q$ 的正关联。场边也用 Griffiths 及圆周 Ginibre，视作连到同一固定方向的点。$Y_j$ 的条件均值随 $q$ 逐点不增，所以增场后任何关于 $q$ 的递增测试期望不增。送场到无穷得到 (2)。只在三分量条件图使用这一步，$\mathcal W$ 的分布始终保持原样。

对 $z\in Q_{\lfloor n/64\rfloor}$，$W=z+Q_l$，有
$$
        \mathbb E_{\mathcal W}\lambda^+\!\left\{\sum_{i\in W}X_i\le0\right\}
                                                   \le C n^{-10} .  \tag{3}
$$
先在 $S$ 因子中加 $B_0 Y_j$，$B_0=n^{20}$，暂不取极限。写 $\lambda_{t,d}$ 为给 $\lambda$ 再加
$$
           -t\sum_{i\in W} X_i +d\sum_{j\in S}Y_j,\qquad
       0\le t\le t_0=c_0(2l+1)^{-2},\quad 0\le d\le B_0
$$
后的律。令 $K_{t,d}(x,y)=\lambda_{t,d}(Z_x Z_y)$。因为 $Z$ 没有场，可用[两个实场下的平方根比较 (1)](../sign/julia.md#同时在接收端加一个独立变量)，先在 $W$ 改场，再在 $S$ 改场。使用 $K\le1$，得
$$
   \max_{x\in W,j\in S}\sqrt{K_{t,d}(x,j)}
    \le (1+d|S|)(1+t|W|)
                 \max_{x\in W,j\in S}\sqrt{K_{0,0}(x,j)}.          \tag{4}
$$
第一步保留未改场的 $j$ 端，第二步保留 $x$ 端。单位球面版乘回两端半径后，中间场的半径恰好配到两个平方根，故 (4) 也适用于此条件图。零半径可直接删点。由
$\mathbb E_{\mathcal W}K_{0,0}(x,j)=\mu(Z_xZ_j)$ 及[小场位移尾 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#一小正场下的远端)，(4) 右边平方的期望小于任意固定负幂，因为 $\sqrt H\,n\asymp n^{\delta/2}$。

按[实场协方差 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，
$|\operatorname{Cov}_{t,d}(X_x,Y_j)|\le K_{t,d}(x,j)$。将此式在 $(t,d)$ 的矩形上积分求和，得到
$$
 \mathbb E_{\mathcal W}
 \left|\log\lambda_{0,B_0} e^{-t_0\sum_W X_i}
                   -\log\lambda e^{-t_0\sum_W X_i}\right|
                                       \le C_D n^{-D}
$$
对任意固定 $D$ 成立。指数矩本身至多 $e^{t_0|W|}$，对已固定的 $C_*$ 这是多项式。故两份指数矩取 $\mathcal W$ 平均后仍相差任意负幂。未钉壁的一份由[周期小窗 (4)](longitudinal.md#周期角度导数)至多 $Ce^{-cl}$。

最后，在 $\lambda_{0,B_0}$ 下 $j\in S$ 的三分量向量偏离 $R_j e_Y$ 超过 $n^{-4}$ 的概率至多 $Ce^{-c n^{12}}$。给定其它点，去掉有界作用后，纵坐标在 $[-R_j,R_j]$ 上按 $e^{B_0 y}$ 倾斜，偏差平方为 $2R_j(R_j-y)$，若 $R_j<n^{-4}/2$ 无偏差事件，其余直接积分。故除去可忽略事件，内部作用与钉壁版本只差 $O(n^{-2})$，条件概率上下只差 $e^{O(n^{-2})}$ 倍。由 Markov 及增大 $C_*$ 得到 (3)。

## 正场长路与去场

按 $\mathbb E_{\mathcal W}\lambda^+$ 抽内部 $q$。给定它后，$X$ 符号图恰为 $U$ 上自由图带场 $h q_i$，$h=H\sin\phi_0$，因为壁上 $X=0$。写 $\Phi_{q,t}^h$ 为该符号 FK 图的普通边律，普通耦合用 $t q_iq_j$，不把通过鬼点的连接计作实际路径。等价地，每个普通簇 $C$ 贡献 $2\cosh(h\sum_{i\in C}q_i)$，给定普通边后各簇的符号独立，按相应场偏置。

若 $W$ 无普通路至 $z+\partial_{\rm in}Q_{4r}$，所有与 $W$ 相交的普通簇都在 $z+Q_{4r}$ 里。将这些簇的符号同时翻转，密度比至多 $\exp(C h r^3)$，故 $\sum_W X_i\le0$ 的条件概率至少为固定正数。由 (3)，在 $t=\beta$ 时无路的平均概率至多 $C n^{-10}$。用鬼点图的普通边单调性，此上界对 $t\ge\beta$ 也成立，始终按原钉壁律抽 $q$。

对每张固定的 $q$，
$$
 \int_\beta^{\beta+\alpha}\sum_{e\subset U}
               \left(\Phi_{q,t}^h\omega_e-\Phi_{q,t}^0\omega_e\right)dt
                                                  \le C h |U|.     \tag{5}
$$
确实，每边差为 $(1-e^{-2t q_i q_j})/2$ 乘有场及零场的符号二点差。该差非负，故边和至多为 $t$ 乘 $\log[Z_{q,t}(h)/Z_{q,t}(0)]$ 的导数。括号内的配分比在 $1$ 和 $e^{h|U|}$ 之间。这给出 (5)。

给定 $q,t$，有场及零场图保序耦合。若有场能抵达而零场不能，必有 $z+Q_{4r}$ 内一条边不同。对 $z\in Q_{\lfloor n/64\rfloor}$ 及 $t\in[\beta,\beta+\alpha]$ 取均匀平均，每条边只涉及 $C r^3$ 个中心。把零场试验升到 $\beta+\alpha$，由 (5) 及前述有场估计，可选一个确定中心使零场无路概率在原钉壁记录上平均至多
$$
               C n^{-10}+C h r^3/\alpha
                             \le C n^{-2+\delta+3a+b}.              \tag{6}
$$
用 (2) 换回未钉壁记录，无路概率不增。将 $U$ 扩大到以该中心为中心、半径 $\lfloor n/8\rfloor$ 的盒，普通零场自由 FK 支配旧图。周期平移使中心任意。最后按[纵轴比较 (2)](longitudinal.md#两个结论)把角度转到纵轴并扣去温差及振幅余量，继续自由增图即得 (1)。

本证明的空轴只服务于 (4) 和实场协方差。若 $N=2$，同时存在斜场及远壁场时这个空轴消失，不能照用 (4)。
