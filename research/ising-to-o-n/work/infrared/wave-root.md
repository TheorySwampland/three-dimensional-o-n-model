# 标记高斯多项式的根与新增一点

固定 $N\ge2$。取实对称正定逆 $M$ 矩阵 $A$，$\mathcal D=A^{-1}$。对每个指标取 $X_i\in\mathbb R^N$，各列独立且为中心高斯，单列协方差为 $A$。以下 $X$ 的平方和复化后始终双线性。取全部指标组成标记集 $K$。假设
$\mathcal D\mathbf1\ge0$。
定义
$$
     P(x)=\mathbb E\prod_{i\in K}
      (X_i+\mathrm i x_{i0} e_0+\sum_{\alpha=1}^{N-1}x_{i\alpha}e_\alpha)^2,
       \qquad p(t)=P(t\mathbf1,0).
$$
$p$ 是次数 $2|K|$ 的偶多项式，所有根实且非零。事实上从各点 $-x_{i0}^2+\sum_{\alpha>0}x_{i\alpha}^2$ 的乘积出发，用[波算子闭包](../continuity/cone-heat.md#陈述)实现高斯积分。$A$ 有逐项非负的分解 $A=\sum_l a_l a_l^\top$，因为精度的 Cholesky 消元保留非对角非正，三角因子的逆逐项非负。每个 $a_l$ 给一个满足球条件的作用。常数项显然正。

## 根处公式

在任一正单根 $t$ 计算下式，所有导数均代入 $(t\mathbf1,0)$。记
$$
 \begin{aligned}
  Q_{ij}&=(\partial_{i0}\partial_{j0}
                    -\sum_{\alpha>0}\partial_{i\alpha}\partial_{j\alpha})P,\\
  H_{ij}&=\frac{Q_{ij}}{t p'(t)},\qquad
                  q_i=\frac{\partial_{i0} P}{p'(t)} .
 \end{aligned}
$$
则
$$
 \boxed{\qquad
          \sum_j A_{ij} H_{ij}=q_i,\qquad q_i\ge0,\qquad
                           \sum_i q_i=1 .
 \qquad}                                                               \tag{1}
$$
在点 $i$ 的平方因子用二次齐次性，再将其中的 $X_i$ 高斯分部，得到
$2P=t\partial_{i0}P-\sum_j A_{ij}Q_{ij}$。
这里波算子前是**负号**。$q_i\ge0$ 由实稳定性得到，将 $x_{i0}$ 增加小的正虚部，单根的一阶位移为负虚方向的 $q_i$ 倍，不可能进入上半平面。求和等于一是链式法则。

新增一点 $c$，协方差和时间分量的均值方向分别为
$$
  A_+=\begin{pmatrix} A&v\\v^\top&a\end{pmatrix},\qquad
                  U_+=(\mathbf1,u).
$$
假设 $A_+$ 仍是逆 $M$ 矩阵且 $A_+^{-1}U_+\ge0$，则
$w=\mathcal D v\ge0,\ u\ge\sum_i w_i$。以下假设 $u>0$。
写 $p_+(t)$ 为同时标记新点、各时间均值取 $\mathrm i t U_+$ 的多项式。高斯分部两次给
$$
     p_+(t)=(Na-t^2u^2)p(t)+2tu\sum_i v_i\partial_{i0}P
                                      -\sum_{ij} v_i v_j Q_{ij} .
$$
中间的正号来自 $\partial_{i0}$ 自带的 $\mathrm i$。因此在旧正根处
$$
 \boxed{\quad
    \frac{p_+(t)}{t p'(t)}
       =2u v^\top q-v^\top H v=\operatorname{tr}(H R),
       \qquad R=u(\operatorname{diag}(v)A+A\operatorname{diag}(v))-vv^\top
                         \succeq0 .
 \quad}                                                                \tag{2}
$$
末步看 $\mathcal D R\mathcal D$，其非对角元非正，行和为
$(u-\sum_i w_i)w+u\operatorname{diag}(v)\mathcal D\mathbf1\ge0$。
因此它是带非负对角补项的图 Laplace 矩阵。

若每个正根处 (2) 严格正，则新增后的最小正根更小，且在任意两相邻旧正根之间和最末旧正根右边各有一新根。确实在第一个正根处 $p'<0$，故 $p_+<0$，以后交替，而两多项式的最高次系数反号。仅非负的情形可在 $t^2$ 变量用下节的部分分式。

## 对数导数和所需的协方差

写 $t_\nu$ 为全部正根，暂假设都单，$r_\nu$ 为 (2) 的值。以 $z=t^2$ 作变量，部分分式为
$$
        \frac{p_+(t)}{p(t)}
              =C-u^2 z+\sum_\nu\frac{2t_\nu^2 r_\nu}{z-t_\nu^2}.
$$
每个 $r_\nu\ge0$ 时分式在每段严格递减，有零留数时约掉对应的共同根即可。

在[高斯矩的主子集比较](../continuity/permanent.md#无重复指标已经足够)中，另取一点 $b$，全协方差为 $\Sigma$。若 $U=(\Sigma_{ib})_{i\in K}$ 严格正，将 $X_i,\ i\in K$ 各除以 $U_i$，在新坐标中就有 $\operatorname{Cov}(X_i^0,X_b^0)=1$。这样 $\Sigma$ 的 $K$ 子块和 $K\cup\{c\}$ 子块正是上面的 $A,A_+$，$u=\Sigma_{bc}$。所需的超调和条件由 Schur 消元得到。只用 $K$ 上的平方标记作概率重权，记新协方差为 $\operatorname{Cov}_K$。对 $X_b^0$ 加虚场 $\mathrm i t$，完成平方后，高斯公共因子消去，正好给出该场下 $|X_c|^2$ 的均值 $p_+(t)/p(t)$。在 $z=0$ 求导得到
$$
 \boxed{\qquad
       \frac1{2N}\operatorname{Cov}_K(|X_b|^2,|X_c|^2)
                    =u^2+2\sum_\nu\frac{r_\nu}{t_\nu^2} .
 \qquad}                                                               \tag{3}
$$
重复根问题可用独立微扰精度解决。严格负的非对角元和各所需严格不等式组成开集，单根条件在其中稠密，因为多项式的判别式并非恒零。具体可从独立的 $K$ 行开始，在时间均值方向一时令其方差互不相同，再取足够小的统一正协方差扰动，使精度非对角严格负。也可把 $b$ 作为额外根，以 $A^{-1}\mathbf1>0$ 给定对 $b$ 的协方差一，再将 $b$ 的方差取充分大。其它退化参数由原矩的连续性处理。

式 (2) 的 $H$ 本身并未证明为半正定。需要检验的是矩阵 $R$ 下的迹，或更弱的式 (3) 右侧符号。


## 单根留数确有负号

式 (2) 的逐根充分条件一般不成立。先取两个标记，
$A=\operatorname{diag}(1,1+\epsilon)$，$w=(1/2,1/2)$，$u=1$。在较大正根 $t^2=N(1+\epsilon)$，
$$
 q=(0,1),\qquad H_{11}=0,\qquad H_{22}=1/(1+\epsilon),
 \qquad H_{12}=2/(N\epsilon).
$$
这是把两个独立二次因子相乘后直接求导。故
$$
       2v^\top q-v^\top H v
       =(1+\epsilon)\left(\frac34-\frac1{N\epsilon}\right)<0
$$
于 $0<\epsilon<4/(3N)$。为满足新增点的逆 $M$ 前提，先固定这样的 $\epsilon$，再令 $A_{12}=A_{21}>0$ 充分小，负号由单根连续性保留。取 $a=v^\top\mathcal D v+L$，
$$
 A_+^{-1}=
 \begin{pmatrix}\mathcal D+ww^\top/L&-w/L\\-w^\top/L&1/L\end{pmatrix}.
$$
$L$ 充分大时非对角元非正，行和为 $(\mathcal D\mathbf1,0)$。若还要加入 $b$，取其余点至 $b$ 的协方差全一，条件方差充分大即可。事实上新增的精度修正只在前两个标记点之间产生正的非对角项，而该处可预留严格负的余量。

这里负留数可任意大。较小根恰有相反方向的奇异项，因此不能在加权求和前丢弃正留数。若将 $t_\nu$ 从小到大排列，所有前缀和 $\sum_{\nu\le k}r_\nu$ 非负仍是 (3) 的充分条件。对 $\nu$ 作分部求和即可，尚无一般证明。
