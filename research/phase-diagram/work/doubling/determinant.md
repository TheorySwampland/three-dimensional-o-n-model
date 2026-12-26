# 按时间取根后有限处前缀耗时的联合律

研究推导，待复核。接[开迹与闭迹的取根律](depletion.md#两种按时间取根的律)。在三维最近邻，$N\ge3$，固定有序逆温 $\beta$。给定根 $i$，取含 $i$ 的任意固定点集 $D$，令 $q=|D|\le N-1$。则在两份按时间取根的律下，
$$
       \boxed{\qquad
        (1-\rho_j)_{j\in D}\ \text{随偶周期增大弱收敛到同一联合律}.
                  \qquad}                                          \tag{1}
$$
特别是三分量可同时看根和任一其它固定位置。这里允许任意次数的混合矩，包含在同一点重复标记，也无须限定各次访问的相对次序。

## 只倾斜一根轴

先取有限零场图，用[开迹时间密度](depletion.md#一根实际开迹)的记号。$\lambda_j>0$ 在 $D$ 上给定，其余处取零，$\Lambda=\operatorname{diag}(\lambda)$。沿实际时间 $t$ 累计经过 $j$ 的时长 $s_j(t)$。置
$$
 L_{uv}=\mathbb E_{uv}\int_0^\ell
                  \mathbf1_{\eta_t=i}
                \exp\left[-\sum_j\lambda_j s_j(t)\right]dt .
$$
取两两正交的 $q+1$ 根轴，将各个单位自旋沿这些轴的坐标乘 $\sqrt2$ 后记作 $X_j\in\mathbb R$ 和行向量 $W_j\in\mathbb R^q$。令 $G$ 为各元独立标准正态的 $q\times q$ 阵，行按 $D$ 编号。定义
$$
     Z_j=G_j+\sqrt{\lambda_j}W_j\quad(j\in D),\qquad
     c_q=\mathbb E|\det G|,\qquad
     F=\frac{X_i e^{-\frac12\sum_j\lambda_j X_j^2}}
                   {(q+1)\sqrt{\lambda_i}\,c_q}\,
                                    \mathbb E_G[ Z_i|\det Z|].
$$
$F$ 是只读 $D$ 内自旋的行向量。以 $G_{uv}$ 记通常的点积二点，与辅助正态阵区分。则
$$
               \boxed{\quad G_{uv} L_{uv}
                       =\alpha\,\langle X_u\, F\cdot W_v\rangle .\quad}  \tag{2}
$$
该式允许 $u,v$ 与其它标记重合，也允许 $u=v$。

证明在两侧先恢复一般平方半径 $r$，右边各坐标乘上相应的 $\sqrt{r_j}$，左边用余量从 $r$ 开始的时间密度并补 $\sqrt{r_u r_v}$。再乘 $U(r)$，沿用[主子式变换 (3)](../inequality/erase.md#主子式的变换)。写
$$
          M=\operatorname{diag} z-\beta J/2,\qquad
          R=M^{-1},\qquad R^\lambda=(M+\Lambda)^{-1}
$$
并取变换参数 $z$ 充分大。左边变为
$$
                 \alpha\det(M)^{-\alpha} R^\lambda_{ui}R_{iv}.
$$
这是在取根处切开，根之前的停留时间额外乘上指数因子，故只有第一段的逆矩阵改动。后续时间及剩余图未改动。

右边除去公共因子 $\alpha\det(M)^{-\alpha}$ 后，$X$ 及 $W$ 的每一列都是协方差 $R$ 的独立中心高斯向量。$X$ 部分给出
$$
             R^\lambda_{ui}\,\det(I+\Lambda R)^{-1/2}.
$$
对 $W$ 部分，逐列作高斯分部。任意 $\ell\in D$ 都有
$$
    \sum_{a=1}^q \partial_{W_{\ell a}}
                              ( Z_{ia}|\det Z| )
       =(q+1)\mathbf1_{\ell=i}\sqrt{\lambda_i}\,|\det Z|.
$$
其中 $q$ 份来自第一因子，余下一份是用行 $i$ 替换行 $\ell$ 后的行列式，差一项符号因子。绝对值函数局部 Lipschitz，在零行列式这个零测集上不用指定导数。$\ell\notin D$ 时导数为零。因而
$$
 \mathbb E_{W,G}
   \frac{(W_v\cdot Z_i)|\det Z|}{(q+1)\sqrt{\lambda_i}\,c_q}
      = R_{iv}\frac{\mathbb E|\det Z|}{c_q}
      = R_{iv}\det(I+\Lambda R)^{1/2}.
$$
末步用 $Z$ 各列独立，协方差为
$I+\Lambda_D^{1/2}R_{D,D}\Lambda_D^{1/2}$。两个行列式幂恰好消去。取回变换得 (2)。事实上各式随严格正的 $r$ 连续，左边可先逐步列缩放各停留时间的单纯形，以无倾斜级数的一致收敛支配。右边的行列式只需固定阶的高斯矩。

## 两份端点平均

以 $\bar X,\bar W$ 记整盒均值。按开迹有序端点平均或对角闭迹平均，再以根在 $i$ 的总时间归一，(2) 分别给
$$
    \frac{\langle \bar X F\cdot\bar W\rangle}
         {\langle\bar X X_i W_{i1}\bar W_1\rangle},
    \qquad
    \frac{\langle F\cdot(V^{-1}\sum_u X_u W_u)\rangle}
         {\langle X_i W_{i1}(V^{-1}\sum_u X_u W_{u1})\rangle}.
$$
分母用无倾斜的两根轴，直接在高斯积分中分别给 $R_{ui},R_{iv}$。因此两个比值正是所求联合律在 $\lambda$ 处的 Laplace 变换。

固定有序温度，沿[整盒磁化与经验态的联合极限](../../../ising-to-o-n/work/phase-diagram/loop.md#局部与整盒的磁化方向)，令 $e_X,e_W$ 是极限方向在所选轴上的坐标。$\bar X\bar W$ 与 $V^{-1}\sum_u X_u W_u$ 分别给
$$
            2m_*^2 e_X e_W,\qquad 2A e_X e_W,
$$
$A$ 是原单位坐标的有序二次谐波。$F$ 在固定窗内连续有界。两个分母极限严格正，公共倍数在各自比值内消去，得到相同的极限。变量在紧立方体中，正参数上的 Laplace 变换决定分布，即证 (1)。

这里只在平移不变零场周期极限中使用取向分类。式 (2) 的局部表示每加一个记录点多用一根普通轴，尚未将 (1) 延长到任意大固定窗，也未给全图热响应之差所需的体积倒数控制。
