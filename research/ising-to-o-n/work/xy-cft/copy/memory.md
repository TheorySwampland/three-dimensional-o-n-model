# 迹在真实微小整轨满足一份精确递推

**条件推导，待复核。** 继续用[微小整轨的谱坐标](renew.md)及[逐层消元](marked.md)，基场 $P$ 满足 $\mathcal K_P=\mathcal H_P$。记轨道为 $\Phi(t)$，$a(t)=\sqrt{A(\Phi(t))}>0$，$Z(t)=\partial_t X(\Phi(t))$，略去轨号。除非特别说明，所有常数在充分晚的各轨及全时间轴上一致。记 $b=\log B$，以下取 $L\ge10$，消元幂 $d>L$，只用无中间磁点的版本。

## 对称表的选择

在[模板选择 (3)](filter.md#磁模板对一份球面带的近似)中，$U=\mathbf1_{D<d+1}\mathcal H_P$ 同时带有空间正交群及内部 $O(2)$ 表示。取空间全立方群，内部取充分高阶有限二面体群，两者的积记为 $\Gamma$。内部阶数大于 $U$ 中的全部非零转角荷绝对值即可。把模板按这两个有限群平均成等变的两表，即同时让标签指标按 $U$ 的表示作用。具体地，对 $F$ 的制备列用各个群共轭的平均，对 $G$ 的外读数行取同样的平均。于是 (3) 的精确投影不变、误差至多原误差。仍为固定数目的磁点，支撑仍在相应开环内。模板先如此选取再应用[自由壁收缩 (2)](filter.md#输入输出及结论)。

在**连续场**中，$C,M_{ji}$ 与 $\Gamma$ 对易，因所有磁聚点均有相应对称性。以下有限矩阵只在指标的 $\Gamma$ 不动子空间 $\mathcal U$ 上使用。消元估计仍从未限制的表取得。三次能级在 $\mathcal U$ 内恰为实对称标量初级空间 $\mathcal E$，由[立方筛选](../isolation/resonance.md#维数三的对称子空间)；把这一组标签嵌入 $\mathcal U$ 的标准等距写作 $\iota$。

## 真迹的递推

取当刻场中的迹，令
$$
          u(t)=L_0^3 \langle G\,\theta(0)\rangle_{\Phi(t)}
                     \in\mathcal U .
$$
这里 $G$ 为外端行表，$L_0$ 是[球面传递半径](relay.md)。相对迹的[磁配对](../pulse/direction.md#结论)与[无损失速度](../pairball/peak.md#完整物理单位方向和非静止的必要条件)给
$$
       u(t)=\mathbf g_P Z(t)+o(a(t)),\qquad
           \|Z(t)\|=(1+o(1))a(t).                                  \tag{1}
$$
$\mathbf g_P$ 作用于球面态，按 $U$ 中的基读 $Z(t)$。$L_0^3$ 抵销了原点维三态传到 $L_0$ 球面的因子。固定 $s$ 紧段上 $Z(t+s)=Z(t)+o(a(t))$，由[固定时段响应](../pairball/passage.md#有限维速度和观测)。在 $\mathcal E$ 上 $\mathbf g_P$ 由选模板时的近似是单射。

设
$$
 C(t)=K_{00}(\Phi(t)),\qquad
 M_n(t)=M_{n0}(\Phi(t)),\qquad
 A_n(t)=B^{3n} M_n(t) C(t)^{-1}\quad(n\ge1).
$$
则有**精确等式**
$$
             \boxed{\qquad
             u(t)=\sum_{n\ge1} A_n(t-nb)\,u(t-nb).
                      \qquad}                                      \tag{2}
$$
每一步使用该步起始时刻的真实消元系数。

证明在当刻单位下用半径 $r_i=B^i$，先取有限段 $-N,\ldots,0$。以[自由预测 (2)](../pulse/response.md#从一张镜面到自由预测)的一枚原格实现 $W$ 表 $\theta(0)$，在第 $i$ 壁的内预测记为 $w_i$。在所用的有限多层可同时取到
$$
          \limsup\|w_i\|_{X_i}\le C B^{-3i}a(t+ib),\qquad
         L_0^3\lim g_i w_i=B^{-3i}u(t+ib).                          \tag{3}
$$

第一式用全峰，第二式用[迹的跨场标度](../pulse/trace.md#尺度和场律的依赖)，模板各磁腿本来按各自层的二点归一。可用有余量的磁代表同时传递固定表的配对，见[混合分离核](../pulse/direction.md#混合分离极限)。这些 $w_i$ 对同一枚 $W$ 作内核预测，故 $w_{i+1}=T_i w_i$ 是原格条件期望的塔式。

由外向内依次插入 $1=R_i+f_i C_i^{-1}g_i$，在首次取后项处停止，便有
$$
        g_0 w_0=\sum_{n=1}^N M_{0,-n}C_{-n}^{-1}g_{-n}w_{-n}
                       +g_0 T_{-1}R_{-1}\cdots T_{-N}R_{-N}w_{-N}.
$$
最后一项由[一次任意幂](filter.md)和 (3) 的上极限至多
$C B^{-(d-3)N} a(t-Nb)\le C B^{-(d-3-\nu)N} a(t)$。其它项各自送原格极限，$M_{0,-n}$ 正为 $M_n(t-nb)$。再送 $N$ 即得 (2)。这里没有要求同一条格距序列同时实现整条无限过去。

## 沿真实轨道变化的算子

置 $\rho=B^{-1}$，用序列空间
$$
       \mathscr X=\left\{x=(x_0,x_1,\ldots):
                         \|x\|=\sup_{k\ge0}\rho^k\|x_k\|<\infty\right\},
                      \qquad x_k\in\mathcal U .
$$
为取围道必要时作复化。定义
$$
 \begin{aligned}
       Y_t&=(u(t),u(t-b),u(t-2b),\ldots),\\
       \mathcal A_t x&=\left(\sum_{n\ge1} A_n(t)x_{n-1},
                                      x_0,x_1,\ldots\right).
 \end{aligned}
$$
沿 $P$ 用同样定义记 $\mathcal A_P$，$A_n$ 取基点值。则
$$
 \boxed{\begin{gathered}
       \|Y_t\|\le C a(t),\quad
       \|\mathcal A_t-\mathcal A_P\|=o(1),\quad
       \|\partial_t\mathcal A_t\|\le C a(t),\\
                 Y_{t+b}=\mathcal A_t Y_t+O(a(t)^2).
       \end{gathered}}                                              \tag{4}
$$


确实由[消元微分 (2)](marked.md#有限矩阵与结论)及[全峰](../pairball/peak.md#迹自身成为包络)，
$$
       \|A_n(t)\|\le C B^{-(d-3)n},\qquad
       \|\partial_t A_n(t)\|\le C B^{-(L-3-\nu)n}a(t).
$$
每项乘 $\rho^{1-n}$ 后仍可和。各固定项按普通磁矩的连续性一致趋于基点值。将 (2) 用在 $t+b$，把 $A_n(t+(1-n)b)$ 换为 $A_n(t)$ 时，差乘 $u(t+(1-n)b)$ 至多 $C n B^{-(L-3-3\nu)n} a(t)^2$，故得 (4)。

## 基点的离散谱

用 $p_0:\mathscr X\to\mathcal U$ 读第一项，用 $e_0$ 表插入该项而其余为零。写 $K(t,z)$ 为[用当刻场构造的亚纯矩阵 (4)](renew.md#有限矩阵的生成函数)。则在 $|\lambda|>\rho$，
$$
      p_0(\lambda-\mathcal A_t)^{-1} e_0
           =\lambda^{-1}K(t,B^3/\lambda) C(t)^{-1}.                \tag{5}
$$
事实上右移的范数为 $\rho$。解 $(\lambda-\mathcal A_t)x=y$，有
$$
       x_k=\lambda^{-k} x_0+
                      \sum_{l=1}^k\lambda^{-(k+1-l)}y_l .
$$
首项方程的左侧是
$\lambda(1-M(t,B^3/\lambda) C(t)^{-1})x_0$。于是 (5) 成立，整个预解的奇性也只来自这一有限矩阵的逆，其极点主部均有限秩。


在基点，(5) 右端由[真实谱表示 (5)](renew.md#有限矩阵的生成函数)正等于
$$
          \mathbf g_P(\lambda-B^{3-D})^{-1}\mathbf f_P C(P)^{-1}.
$$
故模大于 $\rho$ 的谱只可能为 $B^{3-E}$，$E<4$，预解极点至多一阶。在一处这样的 $\lambda$，极点投影的秩等于上述右端留数的秩。确实特征向量完全由首项决定，且首项可取遍 $1-M C^{-1}$ 的核。若一份有限矩阵的全纯函数有至多单极的逆，逆的留数之像正是该矩阵在极点的核，由两边相乘的常数项和负一次项即得。

特别，单位圆上只有 $\lambda=1$ 可能出现。它的谱空间精确为
$$
                   \{(\mathbf g_P z,\mathbf g_P z,\ldots):
                                         z\in\mathcal E\}.          \tag{6}
$$
用模板的精确投影与 $\mathbf g_P$ 在该层单射即得。微小整轨非空时 (1) 已要求 $\mathcal E$ 非零。
