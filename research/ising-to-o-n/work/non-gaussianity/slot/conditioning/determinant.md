# 给定总平方的首个时间误差与空间行列式

**研究推导，待复核。** 采用[端窗](endpoint.md)的条件、记号及共同子列。给定非负光滑紧支 $b$，两边均取该文最后的权 $e^{-\Theta(b)}/Z(b)^N$ 或其参考版本。用 $\Pi^b_{gh},(\Pi^b_{gh})^\circ$ 表改权后的未归一测度。两端可取有号光滑窗，按双线性延拓，涉及概率时取非负端。用
$$
           \Delta_{gh}^b[H]
           =\Pi^b_{gh}H(Y,\Theta)-(\Pi^b_{gh})^\circ H(X,\Theta^\circ)
$$
表示差。右式也允许 $H$ 含实际时间 $L$，此时参考侧换成 $B$。下文 $\Psi$ 为总平方的任一有界可测实函数。定义
$$
       \widehat Q_i(v)=Q_i^*(v)-m_b(v),\qquad
       m_b(v)=\mathcal G_b(Q(v)),
$$
参考侧同样定心。正交、谱和磁平方的二阶内积均在 $G_b$ 下取。

## 总平方本身作任意筛选

对任意 $N$ 个时间窗 $v_1,\ldots,v_N$，
$$
  \boxed{\quad
     \Delta^b_{gh}\!\left[\Psi(\Theta)\prod_{j=1}^N L(v_j)\right]
         =(-1)^N N!\,\Delta^b_{gh}\!\left[
                 \Psi(\Theta)\prod_{j=1}^N \widehat Q_j(v_j)\right].
       \quad}                                                        \tag{1}
$$
事实上 $L=\Theta-\sum_i Q_i^*$。展开后只要漏一根磁轴，[整桥的读数 (2)](endpoint.md#整桥可以多读一维空间)就使两边相同。余下全是坐标的双射，各项由置换对称性相等。这也证明低于 $N$ 阶的全部时间项在该筛选下取等。$Q_i^*$ 的定义可用有限磁窗逼近，在各单轴律下传递，乘在一起用 Hölder。

原文的[共同次序误差](../../permutation/common.md)也可同时带 $\Psi(\Theta)$。直接用[逐段平方平移](../square.md)在 $N-1$ 个有序切口处保留 $\Theta$。给定整条路径与 $\Theta$ 后，末图各色平方仍有相同条件均值，由轴置换即得。因此同一枚额外时间插到这 $N$ 段中，扣除各自参考后，所有差相同。移动一枚切口产生全部排列。故 (1) 两边再除以 $N!$，左侧就可将各时间乘积改为指定任一次序的有序时间，参考侧也用同次序。这里将时间标签及其窗一起移动。

## 任意筛选下的行列式

对任意 $(N+1)$ 个实磁窗 $g_0,\ldots,g_N$，定义
$$
      J_\Psi(\mathbf g)=\Delta^b_{g_0g_0}\!\left[
          \Psi(\Theta)\prod_{i=1}^N
                   \big(Y_i(g_i)^2-G_b(g_i,g_i)\big)\right].
$$
则对任意实 $(N+1)\times(N+1)$ 矩阵 $A$，
$$
     \boxed{\qquad J_\Psi(A\mathbf g)=\det(A)^2 J_\Psi(\mathbf g).\qquad}
                                                                    \tag{2}
$$
这与[无总平方时的一访系数](../../scalar/source.md#一访的首个磁系数)不同。这里有 $N$ 个余轴磁对和一个完整的端窗对，保留了总平方的整个联合误差。

确实固定 $g_1,\ldots,g_N$，若它们线性相关，则取[磁源等式 (2)](endpoint.md#整桥可以多读一维空间)中各个 $f_i=t_i g_i$，逐个对 $t_i$ 取二阶导数知 $J_\Psi=0$。同样对端点的双线性形式，只要一端在这些窗张成空间内就为零。因而在第一槽加其它槽的倍数不改变 $J_\Psi$。其余 $N$ 个槽按轴置换不变。交换第一槽与任一槽也不变，具体以 $a$ 为第一槽、$c$ 为另一槽，将后者换成 $s c+t a$。因这个新窗在第一槽双线性型的核里，
$$
           s^2 J_\Psi(a,sc+ta,\ldots)
                  =t^2J_\Psi(c,sc+ta,\ldots).
$$
取 $s^2t^2$ 系数即得交换等式。加倍数、交换和单槽缩放生成全部可逆矩阵，奇异情形用连续性即可。实际使用 (2) 时只须在任一固定有限维光滑窗空间取同时的双线性极限，按有限组有号窗的正包络作共同支配。

## 首项误差的有号测度范数

令 $g=h\ge0$，$M=G_b(g,g)>0$，$v\ge0$ 光滑紧支。以 $T$ 表 $G_b$ 能量空间上的正算子
$$
             \langle l,Tk\rangle_{G_b}
                        =\alpha\langle l,G_b v G_b k\rangle ,
$$
它的非零谱等于 $\alpha\sqrt v G_b\sqrt v$ 的非零谱，故 Hilbert–Schmidt。$P$ 正交投到 $g^\perp$，$\lambda_i$ 为 $PTP$ 的非零特征值。令 $e_N(a)=\sum_{i_1<\dots<i_N}\prod_j a_{i_j}$。则
$$
  \boxed{\quad
    \sup_{|\Psi|\le1}\frac{1}{N!}
      \left|\Delta^b_{gg}\big[\Psi(\Theta)L(v)^N\big]\right|
       \le 2 M
              \left(\frac{N^N N!}{2^N}\,
                  e_N(\lambda_1^2,\lambda_2^2,\ldots)\right)^{1/2}.
       \quad}                                                        \tag{3}
$$
等价地，左边可写成实际与参考的第 $N$ 阶条件矩之差的绝对值，对它们共同的总平方边缘积分再除以 $N!$。估计只用投掉端窗方向以后的 $N$ 个**不同**模。共用时间窗时，投影后秩小于 $N$ 即使这份条件差消失。一般局部势的算子通常有无穷秩，故单凭此界尚未消去误差。

证明由 (1)，只须估计全轴的 Wick 乘积。每一份 $\widehat Q_i(v)$ 都是算子 $T$ 对应的高斯 Wick 二次型的一半。按 (2) 可将其中每个磁窗向量投到 $g^\perp$，故实际只须 $PTP$。先在光滑有限秩近似中作此替换；对 $g$ 固定时，各轴在改权后单独都有正确的 $\mathcal G_b$ 边缘，故可按高斯固定高阶矩及算子 Hilbert–Schmidt 收敛传递。对 $PTP$ 在正交特征基上展开，(2) 令任何两个余轴选同一特征模的项为零。所有推导先取有限个模。

现在把特征模编号独立均匀分到 $N$ 组，组集记为 $I_1,\ldots,I_N$。在每根第 $i$ 轴只保留 $I_i$，对应 Wick 二次型记作 $V_i$，已包括二分之一。每组互异的有序选择被保留的概率是 $N^{-N}$。因此上面的全轴差恰为
$$
               N^N\,\mathbb E_I\Delta^b_{gg}
                             \left[\Psi(\Theta)\prod_i V_i\right].
$$
对每份测度把各轴分成两个非空集合用 Cauchy。任意真子集都有正确的独立高斯律，所以每份积分至多
$M\prod_i(\sum_{j\in I_i}\lambda_j^2/2)^{1/2}$。
再对分组用 Cauchy，展开乘积并计互异选择，得
$$
       \mathbb E_I\prod_i\sum_{j\in I_i}\lambda_j^2
                       =N^{-N}N!\,e_N(\lambda_1^2,\ldots).
$$
合并即 (3)，最后去掉有限截断。
