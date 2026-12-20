# 同向移动观察窗的两个端点

使用[能量读数](band.md)的自由柱和归一转移。把 $d_t=T^{L+t}b/\sqrt Z$ 延至所有 $t\ge-L$，$a_t=d_{-t}$，$p_t=a_td_t$。$Z_m=\langle b,T^m b\rangle$，$Z=Z_{2L}$。定义
$$
       B_t=\log(a_t/a_{t-1}),\qquad
         M_t=p_t B_t,\qquad N_t=p_t B_{1-t}
                            =p_t\log(d_{t-1}/d_t) .
$$
这里 $1\le t\le L$。$M_t$ 对应正向延长一层，$N_t$ 对应负向缩短一层。用这两个不同的柱可以将[整层梯度](fisher.md)末节的两项放在**同一边缘**下。

## 一　窗口相对熵的差分

用 $\mu_{i:j}$ 表示第 $i$ 至 $j$ 层的联合概率，比较两窗时按顺序作识别。对 $1\le i\le j\le L$，
$$
 \boxed{\qquad
    D(\mu_{i:j}\Vert\mu_{i-1:j-1})=M_j-N_i .
 \qquad}                                                             \tag{1}
$$
这是因为第一份密度为 $d_i(X_i)a_j(X_j)\prod_{\ell=i}^{j-1}T(X_\ell,X_{\ell+1})$，第二份把两个端点函数的指标各减一。故两份的对数比为 $B_j(X_j)-B_{1-i}(X_i)$。由放大窗口时相对熵不减，
$$
 \begin{gathered}
      0\le V_0\le N_1\le N_j\le M_j\le V_T(p_j),\\
      m_j=M_j-M_{j-1}\ge0,\qquad
      n_j=N_j-N_{j-1}\ge0\qquad(2\le j\le L).
 \end{gathered}                                                       \tag{2}
$$
最后的上界用[端面一步检验](fisher.md#五对实层求和)。$N_{i+1}-N_i$ 是在 (1) 中先多保留窗左端第 $i$ 层而增加的相对熵。为说明 $N_1$ 的下界，注意 $B_1+B_0=\log(a_1/d_1)$，所以 $M_1+N_1=2R_1$。由[一步代价](action.md#结论)，$M_1\le V_T(p_1)\le 2R_1-V_0$，即得。另有
$$
    M_1\ge R_1,\qquad
                  N_j\le\log(Z_{2L-1}/Z_{2L}).
$$
末式按 $\mathbb E_{p_j}e^{B_{1-j}}=Z_{2L-1}/Z_{2L}$ 使用 Jensen。首式已由 $M_1\ge N_1$ 得到，还可给出指数形式。按[端面收缩](ladder.md#一反向落差的指数矩)，$\|T M_{\exp(v_1)}\|\le1$。所以
$$
    \mathbb E_{p_1} e^{v_1-B_1}
       =\int d_1\,a_0\,e^{v_1}
       =\langle\sqrt{p_1},T(e^{v_1}\sqrt{p_1})\rangle\le1,
$$
因为 $d_1e^{v_1}=\sqrt{p_1}$，$a_0=T a_1$。再用 Jensen 即得。

设 $K_j=D(p_j\Vert p_{j-1})$。由 (1)，$K_j=M_j-N_j$，故
$$
        K_1=2(M_1-R_1),\qquad K_j-K_{j-1}=m_j-n_j .
$$
若 $T$ 是三维最近邻单位球面模型的转移，横截面积 $A\le C_0 L^2$，则[实层求和](fisher.md#五对实层求和)给出
$$
 K_1+\sum_{j=2}^{\lfloor L/3\rfloor}|K_j-K_{j-1}|
       \le 2M_{\lfloor L/3\rfloor}\le C\log^2(2L).                    \tag{3}
$$

## 二　同一边缘的梯度

下面取三维最近邻球面真柱，$N\ge2$，$\beta>0$ 固定，仍用 $A\le C_0L^2$。写 $\ell_j=\log(p_j/p_{j-1})$。有
$$
 \boxed{\qquad
   \sum_{2\le j\le L/3}
             \mathbb E_{p_j}|\nabla\ell_j|^2\le C L\log^{5/2}(2L).
 \qquad}                                                             \tag{4}
$$
下限为二，因最内层若使用同一个证明还要 $p_0B_1$ 的下界。取任意内部无水平边的 $D_j$，令 $\mathcal F_j$ 只给出该层上 $D_j$ 外的自旋和[允许的逐点观测](radial.md#一两个相邻的条件相对熵)。有更精确的矩阵界
$$
 \sum_{2\le j\le L/3}
     \mathbb E\left\|\mathbb E\left[
        \nabla_{D_j}\ell_j\otimes \nabla_{D_j}\ell_j
                             \mid\mathcal F_j\right]\right\|_{\rm HS}
                       \le C\log^3(2L).                              \tag{5}
$$

事实上 $\ell_j=B_j-B_{1-j}$。对第一项应用[截面估计 (1)](radial.md#一两个相邻的条件相对熵)，按顺序读取 $j-1,j,j+1$ 三层，参考律把正向柱延长一层。得到的两个条件相对熵为 $m_j,m_{j+1}$。对第二项按顺序读取 $j+1,j,j-1$ 三层，参考律将负向柱缩短一层。有无归一化常数都不影响梯度，新旧两律的对数比按旧律减新律的顺序，读到 $j$ 后为 $-B_{1-j}$ 加常数。两个条件相对熵恰为 $n_{j+1},n_j$。这两次的 $P$ 都是原真柱，故中层同为 $p_j$。由 (2) 及 $M_{\lfloor L/3\rfloor+1}\le C\log^2(2L)$，涉及的两类增量总和至多 $C\log^2(2L)$。

对每份条件二阶矩用截面估计的 $p=1$ 情形，取 $u=C'\log(2L)$。少给出已读的第一外层只减小矩阵范数的期望，用条件 Jensen 即得。再用 $(v-w)^{\otimes2}\preceq 2(v^{\otimes2}+w^{\otimes2})$ 及半正定序下 Hilbert–Schmidt 范数的单调性，得到 (5)。用 $p=2$、$u=C'\sqrt{\log(2L)}$ 控制对角块，按两种颜色求迹就得 (4)。

另由 (1) 有不需要梯度的同路估计。当 $2\le j\le L$ 时，
$$
  \mathbb E|\ell_j(X_j)-\ell_{j-1}(X_{j-1})|
    \le C\left(\sqrt{m_j}+\sqrt{n_j}+m_j+n_j\right).                 \tag{6}
$$
确实 $\ell_j(X_j)$ 和 $\ell_{j-1}(X_{j-1})$ 分别是两层对数比在两个端点上的边缘对数比。与原两层对数比作差分别为条件对数似然，均值是 $n_j,m_j$。对任意两份概率 $P\ll Q$，以 $H=\log(dP/dQ)$，则
$$
    \mathbb E_P H_-\le\mathbb E_P(e^{-H}-1)_+
           \le \|P-Q\|_{\rm TV}\le\sqrt{D(P\Vert Q)/2}.
$$
把它应用于两份条件似然，Jensen 后即得 (6)。因此在 $2\le j\le L/3$ 上对 (6) 求和至多 $C\sqrt L\log(2L)$，其中有界小 $L$ 可调整常数。

## 三　偶数步的移动

令 $k=2h$，$1\le h\le L$。定义每一步平均的端部量
$$
 M_{t,k}=\frac1k p_t\log\frac{a_t}{a_{t-k}},\qquad
 N_{t,k}=\frac1k p_t\log\frac{d_{t-k}}{d_t}
                       \qquad(h\le t\le L).
$$
同样有
$$
 \begin{aligned}
   D(\mu_{i:j}\Vert\mu_{i-k:j-k})&=k(M_{j,k}-N_{i,k}),\\
   R_h=M_{h,k}=N_{h,k}&\le N_{i,k}\le N_{j,k}\le M_{j,k}\le V_T(p_j)
                       \quad(h\le i\le j\le L).
 \end{aligned}                                                       \tag{7}
$$
第一行用两端的密度，第二行开始的等式用 $d_{-h}=a_h$ 及 $a_{-h}=d_h$。其余不等式还是由窗口嵌套，最后用 $a_t$ 在 $T^k$ 上的[自耦合检验](../center-time/concave.md#联合凸性)及 $V_{T^k}\le kV_T$。特别在 $k\le L$ 时 $M_{k,k}+N_{k,k}=2R_k$，所以
$$
             D(p_k\Vert p_0)\le 2k(R_k-R_{k/2}).                    \tag{8}
$$
该式只涉及一份真实端面，与[反向路径的条件熵](../center-time/reverse.md)不同。右边从平均代价中扣除了半尺度的那一份。

(4) 的证明也能用于这次移动。给定 $h+1\le b<c<L$，对 $b\le j\le c$，正向延长 $k$ 步与负向缩短 $k$ 步所用条件增量之和至多
$$
      4k(M_{c+1,k}-R_h).
$$
这里负向柱缩短后只需保留 $j-1$ 及其以外三层记录，其更远的左端可以在原中心的右侧。只要求 $j-1\ge k-L$ 以及中层的邻域未改变，这由 $j-1\ge h$ 给出。于是对 $c+1\le \lfloor L/3\rfloor+1$，
$$
 \sum_{j=b}^c
   \mathbb E_{p_j}\left|\nabla\log\frac{p_j}{p_{j-k}}\right|^2
 \le C L\sqrt{\log(2L)}
                  \left[k(M_{c+1,k}-R_h)+L^{-2}\right].              \tag{9}
$$
将截面估计中的 $u$ 取充分大的固定倍数即可使尾项满足上式。以上各式始终是向同一方向移动，不能替换为两份边缘互换次序的相对熵。
