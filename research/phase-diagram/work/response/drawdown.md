# 按二点平方和的最大回落估计归一容量

**研究推导，待复核。** 用[一列窗口](column.md#一列目标的指数尾)的三维最近邻 $N=2,3$，$\beta\in\mathcal D_N$ 且 $m_*(\beta)=0$。仍取[旧长路](record.md)的可达集 $A,A'$，但不使用该页关于 XY 的两条严格幂。置
$$
    B_j=\log_2 X_{2^j}-\tfrac32 j,\qquad
    D_k=\max_{0\le i\le j\le k}(B_i-B_j).
$$
$D_k$ 只读 $\{X_r:r\le 2^k\}$，也可由二点平方和的费用计算到对数误差，
$$
       D_k\le \tfrac12\log_2\max_{j\le k}L_j
                       \le D_k+\tfrac12\log_2(1+k).
$$

## 结论

令 $R=2^k$，$A$ 中有从 $x$ 到 $Q_R(x)$ 外的格路。任意 $\epsilon>0$，有 $\xi,\rho>0$，使对 $R$ 足够大、$R^{-\rho}\le s\le1-a$，
$$
 \boxed{\qquad
   \Pr\left(\frac{c_{U_R(x)}(A')}{M_{k+2}}
             <2^{-8D_k-\epsilon k}\ \middle|\ A\right)
                                            \le e^{-R^\xi}.
       \qquad}                                                     \tag{1}
$$
仍可给定同一批起点的更早可达集。所以只要沿某列 $D_k=o(k)$，就在这列上得到任意小逆幂的归一容量。[两尺度条件](../sign/broad.md#结论)给 $D_k=O(1)$。$D_k=o(k)$ 允许没有统一的相对常数，甚至不要求对数指数存在。一般发散点上尚未证明这个小量。

## 递推

用 $u_j=\log_2 M_j-j=j/2-B_j$。对同一最终层 $k$ 的所有中间层，统一用 $D_k$ 上计回落。为容许递推，先证明以 $2^{-8d-\gamma k}$ 为门槛的结论，$d\ge D_k$ 为任意实数，例外指数和时长指数均可依赖 $\gamma>0$。起步 $\gamma=1$ 即足够，由[旧路的容量 (4)](../sign/broad.md#一次降低指数)及 $u_k\le k/2+d+O(1)$。给出某个 $\gamma\in(0,1]$ 后，下一步可以取 $\gamma'=7\gamma/8$。

若 $8d+\gamma' k\ge k/2+d+\gamma k/32$，当前旧路已经足够。下设相反，于是
$$
                     7d+(27/32)\gamma k<k/2 .
$$
令 $J=\lfloor k-5d-9\gamma k/16\rfloor$，上式保证 $J-d\ge c k$。从 $J$ 向前找最近的 $h$ 使 $X_{2^h}\ge\sqrt2 X_{2^{h-1}}$。每一未取层使 $B$ 至少下降一，故 $J-h\le d$，这样的正 $h$ 必存在。按[沿路窗口的选取](record.md#从一次喷洒到下一次)，取 $j=h-c_0$，$c_0$ 为足够大的固定整数，$m\asymp2^{k-j}$。于是
$$
    j\ge c' k,\qquad
          5d+9\gamma k/16\le k-j\le 6d+9\gamma k/16+O(1) .
$$

先用 $s/2$ 和 $\gamma$ 的结论在 $m$ 个小窗同时取得
$e=2^{-8d-\gamma j}$ 的归一容量，$D_j\le d$。只有伸缩指数小的例外。再用 $s/2$ 及[一侧扣费式 (2)](column.md#一列目标的指数尾)，因为
$$
 \log_2(m\sqrt{e/L_{j+2}})
      \ge k-j-5d-\gamma j/2-O(\log k)\ge\gamma k/16-O(\log k).
$$
可以对新时长指数先取充分小的正数，满足第一次试验的门槛且保留后一次的严格指数余量。合并各窗容量后，新归一容量的负二进对数至多
$$
 \begin{aligned}
   u_k-u_j+4d+\tfrac12\gamma j+\tfrac12\log_2 L_{j+2}
                                  +O(\log k)+2\log_2(1/s)
      &\le \tfrac12(k-j)+5d+\tfrac12\gamma j
                                  +O(\log k)+2\log_2(1/s)\\
      &\le 8d+\tfrac{25}{32}\gamma k
                                  +O(\log k)+2\log_2(1/s).
 \end{aligned}
$$
第一步利用 $u_k-u_j=(k-j)/2+B_j-B_k$，且
$B_j+\tfrac12\log_2 L_{j+2}\le \max_{i\le k} B_i+O(\log k)$。只有这里将小窗的平方和费用和大窗的比值一起计算。再减小时长指数，右端至多 $8d+\gamma' k$。这就证明了递推。预定 $\epsilon$ 后只需有限步，最后取 $d=D_k$。
