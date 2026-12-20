# 任意图两点函数上包络的锐微分界

固定有限 $N\ge2$，取任意有限图、非负耦合、单位球面先验和零场。记 $G_{ij}(K)=\langle X_iX_j\rangle_K$ 为单分量核，指数按无向边计一次。$K$ 是实对称耦合矩阵，增加对角元只给常数。向量或矩阵比较若未写矩阵序，均按逐项理解。

对非负向量 $u,v$，置
$$
   V_{uv}(J)=\max_{0\le K\le J} u^{\mathsf T}G(K)v,\qquad
   V_u=V_{uu},\qquad
   \lambda(J)=\max_{0\le K\le J}\|G(K)\|_{2\to2}.
$$
以下不要求最大值在 $K=J$ 取得。

## 测量达到最大值的图

若 $K$ 实现 $V_{uv}(J)$，则在这张图上任意异点 $i,j$ 都有
$$
 0\le\partial_{K_{ij}}\langle X_u X_v\rangle_K
   \quad\text{当 }K_{ij}>0,\qquad
 \partial_{K_{ij}}\langle X_u X_v\rangle_K
   \le\big(\sqrt{G_{ui}G_{vj}}+\sqrt{G_{uj}G_{vi}}\big)^2 .           \tag{1}
$$
右侧均为实现最大值的同一张图上的读数，且上界允许 $K_{ij}=0$。当 $u=v$ 有更好的常数，
$$
           \partial_{K_{ij}}\langle X_u^2\rangle_K\le 2G_{ui}G_{uj}.
                                                                        \tag{2}
$$
这些上端界只需更弱的极值条件：对任意 $0\le p\le1$，置 $D_p=\operatorname{diag}p$，
$$
       (D_p u)^{\mathsf T}G(D_p K D_p) D_p v
                         \le u^{\mathsf T}G(K)v .                      \tag{3}
$$
反之，(1) 左端的非负号仍需要对单边减弱的极值。

**证明。** (1) 左端由向下变动一个正强度得到。记 $W_{uv|ij}=\langle X_uX_vY_iY_j\rangle$，$Y$ 是另一个正交坐标。由[横向路径展开 (8)](first-root.md#同步削弱下的一个充分条件)，在 $Y_iY_j$ 的路径中再保留两条 $X$ 腿，
$$
       W_{uv|ij}=\int (D_p u)^{\mathsf T}G(D_p K D_p)D_p v
                                           \,\Gamma_{ij}(dp)
                  \le G_{uv}G_{ij}.
$$
确实，两条标记 $X$ 腿都不能与沿途所取走的 $Y$ 腿配对，故每次削弱时保留在余下度数中，正好各乘一个端点半径。总质量为 $G_{ij}$。由球面四标签配对和[两交叉界 (1)–(2)](../continuity/cut.md#两个交叉配对)，
$$
 \partial_{K_{ij}} G_{uv}
   = N(W_{uv|ij}-G_{uv}G_{ij})+W_{ui|vj}+W_{uj|vi}.
$$
后两项的和至多为 (1) 右侧。这里可先对固定的 $i,j$ 取该文的半正定矩阵，再将其压缩到 $u,v$ 两列，用二阶子式和非负配对。对 $u=v$ 只需直接用对角元非负，得 (2)。

## 预解式比较

若 $H\ge0$ 对称，令 $D_H^+$ 为沿 $H$ 的上右导数。由 (2)，
$$
 D_H^+ V_u(J)\le\max_{K\text{ 实现 }V_u(J)}
                  u^{\mathsf T}G(K) H G(K)u,\qquad
 D_H^+\lambda(J)\le\|H\|_{2\to2}\lambda(J)^2 .                         \tag{4}
$$
事实上将 $K$ 参数化为 $J$ 逐项乘上固定的 $[0,1]$ 对称矩阵。取实现增量后最大值的参数，向零取子列，极限参数实现原最大值。有限参数紧集上 Taylor 余项一致，由非负的上界得第一式。第二式再对所有非负单位向量 $u$ 取最大，因 $G$ 逐项非负，这包括首特征向量。直接积分即得 $\lambda(J+H)^{-1}\ge\lambda(J)^{-1}-\|H\|_{2\to2}$。

若另外 $H\succeq0$，且对所有 $K\le J$、$K\ge0$ 有 $\rho(G(K)H)<1$，$\rho$ 表示谱半径，则
$$
    \boxed{\qquad
       V_u(J+H)\le
        \max_{0\le K\le J}u^{\mathsf T}(I-G(K)H)^{-1}G(K)u .
    \qquad}                                                        \tag{5}
$$
特别 $H=t vv^{\mathsf T}$，$t\ge0$，$t V_v(J)<1$ 时有
$$
          V_u(J+t vv^{\mathsf T})\le V_u(J)+
                         \frac{t V_{uv}(J)^2}{1-t V_v(J)} .           \tag{6}
$$
此处共同分母就是秩一高斯的分母。没有把不同最优图的逐项最大矩阵当成正半定矩阵。

为证 (5)，从 $(J+H,u)$ 沿 $H$ 倒退 $m$ 个小步，每步 $a=1/m$。在某步 $(J',u')$ 取实现最大值的 $K$，写 $y=G(K)u'$，用下一步 $(J'-aH,u'+aH y)$。耦合参数仍按原来的逐项比例。由 (2) 和有限阶 Taylor 公式，
$$
       V_{u'+aHy}(J'-aH)
       \ge V_{u'}(J')+a y^{\mathsf T} H y-O(a^2).
$$
两处源的一次增量合计给 $2a y^{\mathsf T}H y$，退边至多抵去其中一半。全程源非负，范数至多增长固定倍数，因为固定有限图上 $G$ 一致有界。故二阶误差常数不随步数变化。令 $\bar y$ 为所选 $m$ 个向量的平均，由 $H\succeq0$，
$$
 V_u(J+H)\le V_{u+H\bar y}(J)-\bar y^{\mathsf T}H\bar y+O(1/m).
$$
对每张 $K\le J$ 分别放大为任意实 $\bar y$ 上的上确界，令 $z=\sqrt H\,\bar y$ 后配方。因 $I-\sqrt H\,G(K)\sqrt H$ 正定，得到 (5) 中的二次型。最后送 $m\to\infty$，并用秩一逆矩阵公式得 (6)。

对没有矩阵正定假设的方向，另记逐项上包络 $P_{ij}(J)=V_{e_i e_j}(J)$。由 (1) 和两个乘积的算术平均界，
$$
       D_H^+ P(J)\le2P(J)H P(J).
$$
因此若 $2\rho(P(J)H)<1$，
$$
              P(J+H)\le(I-2P(J)H)^{-1}P(J)                         \tag{7}
$$
逐项成立。右边用 $tH$ 代替 $H$ 后是比较方程的解，$0\le t\le1$ 的幂级数逐项非负。向量场在非负矩阵上逐项单调。所有有限图包络在紧区间上 Lipschitz，故可对正部差使用 Gronwall 得 (7)。

## 算子范数给出的指数长度

在以下估计中甚至不必取上包络。令 $K$ 是任一有限图，$G=G(K)$，$\lambda_0=\|G\|_{2\to2}$，$D=\max_i\sum_{j\ne i}K_{ij}$。取原正强度图的步数距离。在断开的分量间 $G$ 为零。任一点 $a$ 有
$$
 \boxed{\quad
   \left(\sum_{\operatorname{dist}(a,x)\ge R}G_{ax}^2\right)^{1/2}
       \le 2\lambda_0\exp\left(-\frac{cR}{1+D\lambda_0}\right).
 \quad}                                                             \tag{8}
$$
这里 $c>0$ 可取绝对常数。

使用[切面式 (6)](../continuity/cut.md#只用两种荷源的切面证明)，再用该文 (2) 以两交叉积之和的两倍作上界。在距 $a$ 至多 $l$ 的球切开，对 $b$ 在球外有
$$
    G_{ab}\le 2\sum_{i\sim j,\ d_i=l,\ d_j=l+1}
                          K_{ij}(G_{ai}G_{jb}+G_{aj}G_{ib}),
                   \qquad d_i=\operatorname{dist}(a,i).
$$
对 $r\le l<r+m$ 相加，$d_b\ge r+m$ 时左边为 $m G_{ab}$。各边至多用一次，取 $b$ 的二范数并用 $K$ 非对角部分的算子范数至多 $D$，得到
$$
     \|G_{a\bullet}\mathbf1_{d\ge r+m}\|_2
                 \le \frac{2D\lambda_0}{m}\,
                               \|G_{a\bullet}\mathbf1_{d\ge r}\|_2 .
$$
取 $m=\max(1,\lceil4D\lambda_0\rceil)$ 并迭代即得 (8)。也可从任意一批起点及一个非负起点权开始，距离改为到这批起点的最短距离，初始范数乘起点权二范数即可。图上允许任意非负边强，未使用正边强的下界。

## 三维弱化族

取三维立方格全部有限子图，$K_{ij}$ 在最近邻上任取 $[0,\beta]$ 中的值，其余异点间为零。记该族中 $\|G(K)\|_{2\to2}$ 的上确界为 $\Lambda(\beta)$，令
$$
         \beta_{\rm sup}=\sup\{\beta\ge0:\Lambda(\beta)<\infty\}.
$$
由 (4)，从任一有限值点 $\beta$ 出发，若 $6s\Lambda(\beta)<1$，则
$$
    \Lambda(\beta+s)\le
           \frac{\Lambda(\beta)}{1-6s\Lambda(\beta)}.
$$
因而
$$
       \beta_{\rm sup}\ge N/6,\qquad
       \Lambda(\beta)\ge\frac{1}{6(\beta_{\rm sup}-\beta)}
                                 \quad(0\le\beta<\beta_{\rm sup}).     \tag{9}
$$
第一式用 $\Lambda(0)=1/N$。由 (8) 和三维多项式体积增长，$\Lambda(\beta)<\infty$ 等价于在这整族图上有统一的指数衰减，也等价于各点磁化率的上确界有限。可以用格距离进行后一求和，因为格距离不大于图距离。

另外 $\beta_{\rm sup}\le\beta_{\rm ord}$。事实上固定 $\beta$ 时，若 $\Lambda(\beta)$ 有限，取大自由立方体的齐次正场 $h$。由[零场半圆压强上界](../ising-ii/semicircle.md#逐点停止给出任意向量扰动)，单位体积对数配分增量至多 $h^2\Lambda(\beta)/2$。所以热力学压强在零点无磁化，参见[压强与最大磁化](../continuity/join.md#趋零场和任意-gibbs-态)。按有序温度集合的下确界即得。这里没有证明两个端点相等。在 (9) 中先优化过非齐次图，不能据此给出普通齐次图的同一磁化率下界。

还可把右端改进到[周期磁化率端点](../continuity/sphere.md)
$\beta_{\rm sup}\le\beta_*\le\beta_{\rm ord}$。在 $\beta_*$ 若 $\Lambda$ 有限，将普通自由立方体平移到均匀选取的观察点，局部极限是平移不变 Gibbs 态。因该温度平移不变态唯一，所得就是 $\pi$。而 (8) 给它指数二点上界，与 $\beta_*$ 处的不可和性矛盾。
