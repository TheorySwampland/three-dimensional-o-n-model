# 正距两区的相同实向量必是常数

**研究推导，待复核。** 对三维自由 XY 在 $\beta_\chi$ 的真平面，只要求两区略扩大后的真空互信息有界。保留整个格点 Hilbert 超积，不经过物理能量截断。取两个固定物理区域 $I,Z$，其中 $I$ 有界。假设存在 $d>0$ 使 $I^d,Z^d$ 不相交且
$$
                     \lim_{\mathscr U} I_\Omega(I^d:Z^d)<\infty .     \tag{1}
$$
上标表示在最大范数下扩大正距离。例子可用[有余量的阶梯分离](../intersect/arc.md#一格能增加多少互信息)。记 $\mathfrak M_D$ 为支撑在 $D$ 上的所有一致有界算子列在整个超积上生成的冯诺依曼代数，令
$$
              K(D)=\overline{\mathfrak M_{D,\rm sa}\Omega}^{\mathbb R}.
$$
则有
$$
                \boxed{\qquad K(I)\cap K(Z)=\mathbb R\Omega.\qquad}  \tag{2}
$$
特别地，一份算子和伴随若在两处分别有一致有界的真空向量实现，则这两份向量均为真空的复数倍。不声称复线性闭包的交只有常数。证明先将小平移的共同读数放入原子代数，再用有限维平移矩阵消去一切非平凡的局部公共自由度。无穷小位移无需在整个超积上强连续。

## 有界公共读数和真空迹

先设 $X=X^*\in\mathfrak M_I,\ Y=Y^*\in\mathfrak M_Z$，且
$$
                                X\Omega=Y\Omega .
$$
以 $1/R$ 表格距，用 $\Lambda$ 记所有整数位移列 $g=(g_R)$ 组成的加法群，要求 $g_R/R$ 有界，写 $\bar g=\lim_{\mathscr U}g_R/R$。在格点逐个作平移，超积上的酉记为 $U_g$。置 $X_g=U_g X U_g^*$，$Y_g$ 同理。写 $\Lambda_s=\{g:\|\bar g\|_\infty<s\}$。对 $g\in\Lambda_d$，$X_g,Y_g$ 各自仍属于扩大后的两代数，且
$X_g\Omega=Y_g\Omega$。两组间任意两个算子都对易。

在 $\mathfrak M_{I^d}$ 中令 $A$ 由所有这些 $X_g$ 生成。真空态在 $A$ 上是迹。事实上对任意 $C\in A$，
$$
             \omega(X_g C)=\omega(Y_g C)
                         =\omega(CY_g)=\omega(CX_g).
$$
取中心支撑商使迹忠实，等价于在 $\mathcal L=\overline{A\Omega}$ 上作限制，以下沿用 $A$ 并记迹为 $\tau$。在 $\mathcal L=L^2(A,\tau)$ 中，两组算子正是 $X_g$ 的左右乘法。确实右乘公式在各个 $C\Omega$ 上成立，故 $\mathcal L$ 也约化 $Y_g$，其生成代数的限制为 $A^{\rm op}$。由[原格乘积的正规性](../intersect/raw.md#乘积表示中的正规性)，
$$
                  c\otimes b^{\rm op}\longmapsto\tau(c b)
$$
在 $A\bar\otimes A^{\rm op}$ 上给出正规态。这里先限制在两个生成代数上，再去掉到 $\mathcal L$ 的正规表示的核。两边各被舍去的中心投影都消去真空，因而不改变联合态。

这迫使 $A$ 为至多可数的有限矩阵代数的直和。若有非零投影 $q$ 在其下无极小投影，可按有限忠实迹将它递归平分。具体地，无极小投影时可在每一非零余项内找到任意小正迹的子投影，取迹不超过目标值的极大子投影即能精确达到该值。第 $n$ 层记各片为 $q_j$，则
$\sum_j q_j\otimes q_j^{\rm op}$
随 $n$ 递减，在忠实乘积迹下的值趋零，在上述正规态下的值却恒为 $\tau(q)$。矛盾。故单位元可拆为至多可数个极小投影，每组等价的极小投影因迹相同而只有有限多个。按这些组得到直和。每一子代数
$$
              A_s=\{X_g:g\in\Lambda_s\}'',\qquad 0<s<d
$$
也有同一性质，由上面的正规态限制即可。这里双对易均在 $\mathcal L$ 上计算。

## 不需可测性的局部延伸

对 $0<r<d$ 和 $\|\bar a\|_\infty<d-r$，存在保迹正规保单位单射
$$
                      \theta_a:A_r\longrightarrow A,\qquad
                         X_g\longmapsto X_{a+g}.
$$
只须在两组生成元的词上使用共同平移的真空不变性，其循环表示间有交织酉。因迹忠实，循环表示给相应的正规同构。

固定 $r=d/4$。取 $A$ 的任意两个矩阵块，在 $\mathcal L$ 上按左乘表示合并成一有限维表示 $\pi$，允许两块相同。对任意 $a\in\Lambda_{d-r}$，$\pi\theta_a$ 都只用 $A_r$ 的**同一有限组**矩阵块。事实上若它不消去一块的中心单位 $z$，则
$$
               \tau(z)=\tau(\theta_a(z))\ge c_\pi>0 ,
$$
其中 $c_\pi$ 是所取两块上任何非零投影的最小迹。这样的 $z$ 只有有限多个。记所需的共同有限维商的复维数为 $D_\pi$。

假设 $B$ 是 $\mathcal L$ 上的一份有界算子且与全部 $g\in\Lambda_r$ 的 $X_g$ 交换。取上述两块间的 $B$ 的矩阵块，对交换子的这一块取任一标量矩阵元，记为
$$
                             f(g)=\langle e,[B,X_g]u\rangle .
$$
因 $X_g$ 按各块对角，此标量是 $\pi(X_g)$ 的固定线性泛函。于是对任意 $a_i\in\Lambda_{d-r}$、$b_j\in\Lambda_r$，
$$
                 \operatorname{rank}\big[f(a_i+b_j)\big]_{ij}
                                      \le D_\pi .                    \tag{3}
$$
各行只是在上述同一个商内不同的线性泛函，各列是 $X_{b_j}$ 的像。

这已使 $f(g)=0$ 对所有 $g\in\Lambda_{d/2}$ 成立。反之，令 $s$ 为其中 $f\ne0$ 的 $\|\bar g\|_\infty$ 的下确界，则 $r\le s<d/2$。记 $D=D_\pi$。取充分小的 $\alpha>0$，使 $2D\alpha<r$。

选一份反例 $g$ 满足 $\|\bar g\|_\infty<s+\alpha/2$，并取 $h\in\Lambda$ 使
$\bar h=\alpha\bar g/\|\bar g\|_\infty$，逐格取整即可。在 (3) 中令
$$
       a_i=g-i h,\qquad b_j=j h,\qquad 0\le i,j\le D.
$$
参数皆合法。对 $i>j$，$\|\overline{a_i+b_j}\|_\infty<s$，故矩阵为上三角，主对角全为 $f(g)\ne0$，秩至少 $D+1$，矛盾。这一步没有对所有整数位移取可测参数化。

遍取矩阵块及其向量，得 $B$ 与 $A_{d/2}$ 交换。故
$$
                              A_r=A_{d/2}.
$$

## 全部平移和聚类

在原来的整个超积中，令 $\mathcal L_r$ 为 $\Lambda_r$ 各生成元的词作用于真空的闭张成。上一式说明 $\mathcal L_r=\mathcal L_{d/2}$。每个 $a\in\Lambda_r$ 都将 $\mathcal L_r$ 送入自身，反向亦然，且在这个空间上将 $A_r$ 归一化。事实上平移后的生成元属于 $A_{d/2}$，而两边在共同循环空间上的限制仍然相同。$A_r$ 的限制因真空迹而忠实。每个 $g\in\Lambda$ 都可写成有限个 $\Lambda_r$ 元素之和，先按充分大的整数等分再将舍入余项单列。故
$$
        \{U_gX\Omega:g\in\Lambda\}\subset
             \{C\Omega:C\in A_r,\ \|C\|\le\|X\|\}.
$$
右边范数相对紧，因为可先截到有限个矩阵块，余项由舍去的迹质量的平方根乘 $\|X\|$ 控制。

另一方面，用[平面量子块最大相关](../../ising-ii/maximal.md#结论)于 $X-\omega(X)$ 和同一算子的远处平移，内积随两物理中心的间距趋于无穷而趋零。对 $\mathfrak M_I$ 的元，先按 Kaplansky 在真空上用同一范数界的自伴列逼近，格距超滤后使用该估计，再送向量逼近误差至零。这里仅需 $I$ 有界。若中心化向量不为零，取一列沿同一轴、相邻间距充分大的平移，中心化后的各向量两两相距同一正数以上，与相对紧性矛盾。故 $X\Omega=\omega(X)\Omega$。

## 实闭包

若 $v\in K(I)\cap K(Z)$，选自伴 $X_j,Y_j$ 分别在两代数中使 $X_j\Omega,Y_j\Omega$ 都趋于 $v$。两序列不要求统一范数。对任意有界实值 Lipschitz 函数 $k$，因不同侧对易，
$$
       \|(k(X_i)-k(Y_j))\Omega\|
                  \le\operatorname{Lip}(k)\|(X_i-Y_j)\Omega\|.
$$
故两份截断后有同一极限，并可取各自有界球的弱算子聚点实现它。由上面的有界结论，该极限在 $\mathbb R\Omega$ 中。取 $k$ 为截至 $[-L,L]$ 的函数，固定 $j$ 后令 $L\ge\|Y_j\|$，便知 $Y_j\Omega$ 到这条实线的距离不超过 $\|Y_j\Omega-v\|$。送 $j$ 趋无穷即证 (2)。
