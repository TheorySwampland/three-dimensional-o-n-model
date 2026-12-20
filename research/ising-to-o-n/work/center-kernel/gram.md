# 复制两侧外邻后的梯度二阶矩

## 一　任意独立点组的条件矩阵

取三维最近邻单位球面真实自由柱，$N\ge2$，$\beta>0$ 固定。沿一根轴依次取距中心 $j-1,j,j+1$ 的三层 $U,X,Y$，$2\le j<L$。取
$$
        F=F_j=\tfrac12\log(a_j/d_j),\qquad
        g_-= \mathcal A_j-\tfrac12 V_{T^2}(p_{j-1}),\qquad
        g_+= \mathcal A_{j+1}-\tfrac12 V_{T^2}(p_{j+1}),
$$
其中 $a_j,d_j$ 为[端向量](band.md)，$\mathcal A_j$ 为[真实一步代价](action.md)。有 $0\le g_-+g_+\le\Delta_j+\Delta_{j+1}$，见[两步核比较](../center-plane/contraction.md#少用一个实层)。

取横截面中任意没有内部边的点集 $D$。先给出 $X_{D^c}$，还可给出整个 $X$ 的逐点独立观测 $H$。各点的观测条件密度相对于某个概率参考取为严格正的 $w_i(h_i\mid x_i)$，并要求 $\log w_i$ 关于球面变量的一、二阶导数一致有界。可取 $w_i=1$ 不给出此项观测。记
$$
        \mathcal F=\sigma(X_{D^c},H),\qquad
        G=\mathbb E[\nabla_D F(X)\otimes\nabla_D F(X)\mid\mathcal F].
$$
这里按环境欧氏坐标取球面切向梯度。则有
$$
 \boxed{\qquad
        \mathbb E\operatorname{Tr}\frac{G^2}{I+G}
                         \le C(g_-+g_+) .
       \qquad}                                                      \tag{1}
$$
常数只依赖 $N,\beta$ 和观测的导数界。特别是大于一的特征值之和与其余特征值的平方和，期望都至多为右边的两倍。也有
$$
     \sum_{i\in D}\mathbb E
           \left(\mathbb E[|\nabla_iF(X)|^2\mid\mathcal F]\right)^2
                              \le C(g_-+g_+).                       \tag{2}
$$
与[先预测梯度再求平方](neighbor.md)不同，矩阵 $G$ 内先取真实梯度的外积。这两种预测的已知记录也不同。

## 二　条件密度的二阶导数

用 $P$ 表示真实三层的律。给定 $X$，把 $U$ 的条件独立副本记为 $U'$，$Y$ 的副本记为 $Y'$。在三份律中将上下外邻统一写为 $u,v$，用 $B_-,B_+$ 表示 $(U,X,U')$、$(Y,X,Y')$ 的律。令 $Q_-,Q_+$ 是从 $p_{j-1}$ 或 $p_{j+1}$ 各自到自身的最优两步路径。由[复制外邻的熵等式](replica.md#一复制一张外邻)，
$$
            D(B_\pm\Vert Q_\pm)=2g_\pm .                            \tag{3}
$$
对这五份律都按同一条件通道补入 $H$，(3) 保持不变。

在 $P,Q_\pm$ 下，给定 $u,v,\mathcal F$，$D$ 内各自旋独立，联合条件密度 $k$ 正比于
$$
       \prod_{i\in D} w_i(h_i\mid x_i)
                   \exp\left(\beta x_i\cdot
                         \big(u_i+v_i+\sum_{l\sim i}x_l\big)\right).
$$
邻点和只指水平邻点。对每个 $i\in D$ 及 $1\le a\le N$，令 $V_{ia}(x_i)=\Pi_{x_i}e_a$，在其它格点分量为零，其中 $\Pi_x$ 投影到 $x$ 的球面切空间。用 $b=(i,a)$ 标号，定义
$$
 \mathcal T_b f=\operatorname{div}(V_b f),\qquad
        S_b=\frac{\mathcal T_b k}{k},\qquad
        Z_{bc}=\frac{\mathcal T_b\mathcal T_c k}{k}
                 =S_b S_c+V_b\cdot\nabla S_c .
$$
下标 $c$ 同样是点与分量的组合。所有除法均在 $k>0$ 下。给定上列记录，$S_b$、$Z_{bc}$ 均值为零，因球面散度积分为零。它们也有固定的一致上界，使用的只是给定场有界和观测对数的导数界。对不同格点，$Z_{bc}=S_b S_c$。在复制律下仍用同样的函数 $S,Z$，不改变 $k$。

现在改为给定 $X,H$。在三份 $P,B_-,B_+$ 中 $X,H$ 同律，给定它们后两外邻相互独立。记
$$
     m_-=\mathbb E[U\mid X],\qquad m_+=\mathbb E[Y\mid X],
              \qquad \nabla_i F=\tfrac{\beta}2
                                    \Pi_{X_i}(m_{+,i}-m_{-,i}).
$$
末式由两个臂的对数配分求导得到，水平半权相消。在给定 $X,H$ 的各个 $Z_{bc}$ 中，只有 $S_b S_c$ 含有两外邻的乘积。由于 $S_{ia}$ 在外邻上的项恰是 $\beta e_a\cdot\Pi_{X_i}(u_i+v_i)$，故
$$
 \boxed{\quad
    \mathbb E_{B_-}[Z\mid X,H]+\mathbb E_{B_+}[Z\mid X,H]
       -2\mathbb E_{P}[Z\mid X,H]
                         =8\nabla_D F\otimes\nabla_D F .
 \quad}                                                             \tag{4}
$$
这里同一外邻出现两次的项逐一相消，因为真实律有一份 $U$ 和一份 $Y$。同样，$V_b\cdot\nabla S_c$ 至多含一阶外邻项，因而也相消。

## 三　矩阵试验的指数界

令 $K$ 为任意 $\mathcal F$ 可测的实对称矩阵，$\|K\|_{\rm op}\le1$，记 $\langle K,Z\rangle=\sum_{bc}K_{bc}Z_{bc}$。在 $Q_\pm$ 下有
$$
    \log\mathbb E\!\left[\left.e^{t\langle K,Z\rangle}\right|
                                         u,v,\mathcal F\right]
                       \le C t^2\operatorname{Tr}K^2
                           \qquad(|t|\le c_0).                       \tag{5}
$$

给出证明。条件中先固定 $K$。同一格点的对角块部分是独立中心变量之和，第 $i$ 项的模至多 $C_N\|K_{ii}\|_{\rm HS}$，故有 (5) 型界。非对角部分为
$\sum_{i\ne l}S_i^{\mathsf T} K_{il} S_l$，其中每个 $S_i$ 是 $N$ 维独立中心有界向量。另用独立公平硬币选子集 $I\subset D$。非对角部分等于
$$
             4\,\mathbb E_I\sum_{i\in I,l\notin I}
                                      S_i^{\mathsf T} K_{il}S_l .
$$
以 Jensen 将硬币平均移到指数外，在每份分割中先对 $I$ 的独立变量求积，所得上界为
$\mathbb E \exp(C t^2 |K_{I,I^c} S_{I^c}|^2)$。对一般矩阵 $A$ 满足 $\|A\|_{\rm op}\le1$，用独立标准高斯 $G_0$ 线性化可得
$$
 \begin{aligned}
   \mathbb E e^{C t^2 |A S_{I^c}|^2}
       &=\mathbb E \exp(\sqrt{2C}\,t\,G_0\cdot A S_{I^c})\\
       &\le \mathbb E_{G_0}\exp(C' t^2 |A^{\mathsf T}G_0|^2)
         \le \exp(C'' t^2\|A\|_{\rm HS}^2)
 \end{aligned}
$$
对固定充分小的 $|t|$ 成立。最后一步在高斯的协方差特征坐标上用 $-\log(1-x)\le2x$，$0\le x\le1/2$。取 $A=K_{I,I^c}$，其平方和至多 $\operatorname{Tr}K^2$。对角、非对角两项再用 Cauchy 即得 (5)。

## 四　取条件二阶矩为测试

由 (3)、(5) 及相对熵变分，
$$
      t\,\mathbb E_{B_\pm}\langle K,Z\rangle
              \le 2g_\pm+C t^2\mathbb E_{B_\pm}\operatorname{Tr}K^2 .
$$
确实将 $C t^2\operatorname{Tr}K^2$ 放在指数内扣掉，先按 (5) 给定外部再积分即可。在真实 $P$ 中，$\langle K,Z\rangle$ 均值为零。两份估计相加，由 (4) 得
$$
       8t\,\mathbb E\operatorname{Tr}(KG)
                  \le 2(g_-+g_+)+2C t^2\mathbb E\operatorname{Tr}K^2 .
                                                                        \tag{6}
$$
选 $K=G(I+G)^{-1}$，则 $0\preceq K\preceq I$ 且 $K^2\preceq KG$，取固定充分小的 $t>0$，证明 (1)。

在 (6) 中也可直接取分块对角矩阵 $K$，各块为 $\mathbb E[|\nabla_iF|^2\mid\mathcal F] I_N$ 的同一小常数倍。因单点梯度模至多 $\beta$，可使范数至多一，再取 $t$ 充分小，给出 (2)。特别取横层上的两种颜色，按 (2) 及 Cauchy 得
$$
        \mathbb E|\nabla F|^2
              \le C\sqrt{|\Lambda|\,(g_-+g_+)} .
$$
这里还可以对整层的 $G$ 使用 (1)，只给出 $H$ 而不读任一实点。先在两个颜色上对只依赖 $H$ 的矩阵用 (6)，得到各颜色只给 $H$ 时的 (1)。整层的条件二阶矩矩阵至多为两份对角块直和的两倍，这是对任一测试向量的两段分别用 Cauchy。按特征值的单调性和 $(2x)^2/(1+2x)\le4x^2/(1+x)$ 即得整层版本。

以上没有控制小特征值的总和。特别当 $\Delta_j+\Delta_{j+1}$ 相对 $R_j-V_0$ 很小时，若整层梯度平方均值仍与该大代价同阶，则其条件二阶矩在每个固定正阈值以上的特征值之和都只能占趋零的比例。
