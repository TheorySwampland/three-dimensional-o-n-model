# 自由端常函数上的一侧判据与支撑的连接长度

取三维自由长方体，沿竖向有 $2L$ 步，横截面 $\Lambda$ 的两边均与 $L$ 同阶，记 $A=|\Lambda|$。固定分量数 $N\ge2$ 和正耦合。允许竖向强度 $v>0$ 与横向强度不同。横层指数记 $B$，置 $U=e^{B/2}$，自由端向量为 $b=U1$。本页把全部短虚时间样本的检验移至同一个二维算子的**常函数输入**。最后给出不需要检查的支撑范围。推导待复核。

## 变换到自由端点

单点竖向核取
$$
     C_0(x,y)=e^{v x\cdot y}/\lambda_0,\qquad
     \lambda_0=\int e^{v x\cdot y}\,dy ,
$$
使 $C_0 1=1$，积分用均匀概率。写 $C=\bigotimes_{\Lambda} C_0$，
$$
   X=UC^{1/2},\qquad
   T=XX^*/\lambda,\quad G=X^*X/\lambda,\quad
   \lambda=\|X\|^2,\qquad H=-\log T,\quad K=-\log G .
$$
两种转移都已作首值归一。记 $Z_t=\langle b,T^t b\rangle$。按[半步采样](../ising-ii/prism/sampling.md)及[短线段判据](../ising-ii/prism/comb.md#有限阶的版本)，取
$$
 M=C_1\log^2(2L),\qquad
 p=\left\lceil20 M^2/\log L\right\rceil,\qquad
 d_L=L\log L/(20M).
$$
常数 $C_1$ 选得充分大，使 $\log Z_t$ 在 $[L,3L]$ 上斜率绝对值至多 $M$，且覆盖所引短线段判据的增长常数。对非负整数 $j$ 定义
$$
         \xi_j=K^j1,\qquad g_j=C^{1/2}\xi_j .
$$
特别 $g_0=1$。对所有 $j\ge1$ 有
$$
       H^j b=b\,g_j,\qquad
       \|\xi_j\|_2\le [C_2(A+j)]^j .                                 \tag{1}
$$
这里第一式右边为函数乘积。确实 $TX=XG$ 且 $X1=b$。又有 $1=X^*U^{-1}1$，由极分解知
$$
  \|G^{-1/2}1\|_2^2=\lambda\|U^{-1}1\|_2^2\le e^{2\|B\|_\infty}.
$$
因此 $K$ 在单位向量 $1$ 上的谱概率满足
$\Pr(E>t)\le \min(1,e^{2\|B\|_\infty-t})$。对 $E$ 的 $2j$ 次矩，以上界 $2\|B\|_\infty$ 加一个均值一的指数变量估计，即得 (1)。对 $X$ 的交织可先用有界谱截断再取极限。$C^{1/2}$ 把 $L^2$ 送到连续函数，因为 $C$ 连续正定，对应点向量依点范数连续。所有 $g_j$ 均为实函数。

## 只需控制一侧

一个充分条件为对所有 $1\le j<p$ 有
$$
           \boxed{\qquad
   \min\{\sup_x g_j(x),\ \sup_x(-g_j(x))\}\le e^{j d_L/2}.
           \qquad}                                                   \tag{2}
$$
符号可以依 $j,L$ 选取。这只在一个横层的常函数上用算子，不对任意输入取上确界，也不依赖竖向观测位置。在此条件下，任一精确中心聚点均沿柱向平移不变。三方向满足时，对于通常的各向同性自由立方体，按[平移不变且内部正交不变态的唯一性](../continuity/sphere.md)得到全列收敛。

**证明。** 令 $\mathbb E$ 是真实自由柱律，$x_0,x_{2L}$ 是两端构形。对任意固定的真实一步插入 $D$，$f$ 是所引[半步采样](../ising-ii/prism/layer.md#一步插入)的解析函数。若 $a$ 为半整数、$|a|\le L/4$，则整数位置的插入 $D_a$ 满足
$$
   f^{(l)}(a)=\sum_{j=0}^l\binom lj(-1)^j\,
           \mathbb E[D_a\,g_j(x_0)g_{l-j}(x_{2L})] .                  \tag{3}
$$
取左端随 $a$ 增长的约定。实际上将 $T$ 的对数导数与该侧全部整步交换到最外端，再用 (1) 即得。这与[板核的一侧界](../ising-iii/slab.md)的差别在于不再对任意两端点间的核导数作比较。

无插入时即使两端的 $g$ 分别变号，也有
$$
 \begin{aligned}
 \mathbb E[g_j(x_0)g_k(x_{2L})]
     &=\langle b,T^{2L}H^{j+k}b\rangle/Z_{2L}\\
     &\le [M(j+k)]^{j+k}e\qquad(j+k\ge1).
 \end{aligned}                                                       \tag{4}
$$
确实对 $r=j+k$ 可用 $E^r\le (Mr)^r e^{E/M}$，而 $Z_{2L-1/M}/Z_{2L}\le e$。这些矩均非负。

以 $A_j=e^{j d_L/2}$，按 (2) 取 $\epsilon_j=\pm1$ 使 $\epsilon_j g_j\le A_j$。于是
$$
              |g_j|\le 2A_j-\epsilon_j g_j .
$$
零阶可取 $A_0=\epsilon_0=1$。两端相乘后展开，只含 (4) 一类有符号矩。由于 $p=O(\log^3 L)$，对 $j+k<p$ 及充分大的 $L$ 得
$$
       \mathbb E|g_j(x_0)g_k(x_{2L})|\le 9 A_j A_k .
$$
代入 (3) 后 $|f^{(l)}(a)|/l!\le C_D e^{l d_L}$，满足[短线段判据](../ising-ii/prism/comb.md#有限阶的版本)。这也说明 (2) 可换成两个真实端点上绝对矩的上述界，无须逐点控制。

更一般地，对每一阶只要一侧满足
$$
    \left(\mathbb E[(\epsilon_j g_j(x_0))_+
                            (\epsilon_j g_j(x_{2L}))_+]\right)^{1/2}
                        \le A_j                                     \tag{5}
$$
也够。取任意两个实函数 $u,w$，两端配对 $\mathbb E[u(x_0)w(x_{2L})]$ 为半正定双线性型，因为等于
$\langle T^L(bu),T^L(bw)\rangle/Z_{2L}$。记相应半范数为 $\|\cdot\|_{\rm end}$，则
$$
  \||g_j|\|_{\rm end}
    \le 2\|(\epsilon_j g_j)_+\|_{\rm end}+\|g_j\|_{\rm end}
    \le 3 A_j ,
$$
后一步使用 (4)。两阶间 Cauchy–Schwarz 给出同样的绝对矩界。式 (5) 允许在穿过完整半柱后才计一侧代价，只需 $\lceil p\rceil-1$ 个非负数。

## 无条件可以去掉的支撑

在单点 $L^2$ 上写 $P_0$ 为常函数的正交投影，$P_1=I-P_0$。对 $S\subset\Lambda$ 令
$$
         \Pi_S=\bigotimes_{i\in S}P_1
                  \otimes\bigotimes_{i\notin S}P_0 .
$$
这是对向量作的分解。定义 $r_j(S)$ 为横层中包含 $S$ 的森林至少需要的边数，允许至多 $j$ 个连通分支、额外顶点和孤立点。设 $r_j(\varnothing)=0$。有只依模型参数和长宽比的常数 $\delta>0$，使取
$$
 \begin{aligned}
  \mathcal I_j&=\left\{ S:\quad
      r_j(S)\le \delta j d_L
         \quad\text{或}\quad
      |S|\le\delta j d_L/\log(2L) \right\},\\
  g_j^{\rm near}&=C^{1/2}\sum_{S\in\mathcal I_j}\Pi_S \xi_j
 \end{aligned}
$$
时，对全部 $1\le j<p$ 有
$$
                     \|g_j^{\rm near}\|_\infty\le e^{j d_L/4}.         \tag{6}
$$
因此 (2) 或 (5) 中可把 $g_j$ 换成 $g_j-g_j^{\rm near}$，例如将右端改成 $e^{j d_L/2}/2$。这里完全没有用到对数转移的局域性假设。

**证明。** 令 $\rho=e^v/\lambda_0-1$。对每个单点，$C_0^{1/2}$ 在点质量上给出的向量，常数分量是 $1$，正交补分量的模平方恰为 $\rho$。故对任意集合族 $\mathcal I$ 和任意向量 $\xi$ 有
$$
   \left\| C^{1/2}\sum_{S\in\mathcal I}\Pi_S\xi\right\|_\infty
       \le \|\xi\|_2
                  \left(\sum_{S\in\mathcal I}\rho^{|S|}\right)^{1/2}.   \tag{7}
$$
式 (1) 中范数项的对数对 $j<p$ 只有 $O(j\log L)$。对任意 $k$，$|S|\le k$ 的权和至多
$(1+A(1+\rho))^{k+1}$。取 $k=\lfloor\delta j d_L/\log(2L)\rfloor$ 即可。

再计 $r_j(S)\le r$ 的部分。森林选至多 $j$ 个根，排列并以空分支补齐后有至多 $(A+1)^j$ 种。给定各分支边数，按从根出发的深度优先往返，每条边走两遍，故总共至多 $4^{2r}$ 种走法。各分支非负边数和至多 $r$ 的列表数为 $\binom{r+j}j\le2^{r+j}$。每张这样的森林至多有 $r+j$ 个顶点，其子集权和至多 $(1+\rho)^{r+j}$。由此此部分权和的对数至多
$$
              j\log(A+1)+C_v(r+j).
$$
取 $r=\lfloor\delta j d_L\rfloor$，选 $\delta$ 充分小，(7) 即得 (6)。式 (5) 的替换用
$(\epsilon_j g_j)_+\le(\epsilon_j(g_j-g_j^{\rm near}))_++\|g_j^{\rm near}\|_\infty$
及端点半范数对非负函数的单调性。

若有非平移不变聚点，沿相应子列在所有充分大 $L$ 必有某个 $1\le j<p$ 使上述余项的两种符号均违反 (5) 的替换版本。也就是说，尾项必须兼有超过 $c j L/\log^2 L$ 个非常数点，以及大于 $c j L/\log L$ 的至多 $j$ 支连接长度。前者限制任意散点，后者对紧密相连的点组更有用。这里只是选出必须保留的部分，还没有给出这部分常函数输出在两端的单侧界。
