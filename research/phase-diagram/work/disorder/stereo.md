# 保留普通重数时的两个立体投影得分

研究推导，待复核。这一页把[开图的有向延拓](../thermal/route.md)中希望得到的上界同一个复变函数的二次范数联系起来。两个得分场的交叉内积全在对角线上，范数之差是一个带杀死项的普通电网络。除明说待证的符号外，以下恒等式都适用于任意有限图和任意固定重数。

## 图与密度

固定[三分量箭图](../thermal/spinor.md#两种颜色和一枚箭的记号)的普通边重数 $k_{ij}$ 和场边重数 $b_i$，允许零。在普通点任取入出双射，整图按二的闭圈数次幂加权，场点到场点的开迹无此因子。设
$$
   n_i=b_i+\sum_j k_{ij},\qquad
   w_e=\tfrac12\mathbb E(a_{ij}+a_{ji}),\qquad
   K_{ij}=\mathbb E R_{ij},
$$
$a_{ij}$ 是开迹用到的 $i\to j$ 箭数，$R_{ij}$ 是从 $i$ 起、在 $j$ 结束的开迹数，开头、结尾的场箭分别略去。全图反向保测，所以 $K$ 对称，行和为 $b$。记 $D=\operatorname{diag}(b)$，$L_K=D-K$，$L_w$ 是无向边权 $w_e$ 的 Laplace，按 $f^{\mathsf T}L_w f=\sum w_e(f_i-f_j)^2$ 定标。希望得到
$$
             L_K\preceq L_w.                                      \tag{待证}
$$
它正是
$$
       \mathbb E\sum_{\gamma\ {\rm 开}}
          \left(\sum_{i\to j\in\gamma}(f_i-f_j)\right)^2
        \le
       \mathbb E\sum_{\gamma\ {\rm 开}}\sum_{i\to j\in\gamma}
                                              (f_i-f_j)^2
$$
对每个实点表 $f$ 成立，箭和只读普通箭。这里不单独固定保留子图 $H$。

写立体投影 $z_i=v_{i,-}/v_{i,+}$，相对于复 Lebesgue 测度的联合密度及其期望为
$$
 \rho(z)=\frac1{Z}
      \prod_i (1+|z_i|^2)^{-n_i-2}
      \prod_{ij}|1+\bar z_i z_j|^{2k_{ij}},\qquad \mu.
$$
由每处的自旋量积分，此密度给出固定重数的箭图。记 $I=\{i:b_i>0\}$。对 $i\in I$ 有 $z_i\in L^2(\mu)$，在 $I$ 上令 $G_{ij}=\mu(\bar z_i z_j)$，按共轭对称性它是实对称的。矩阵 $G$ 正定，因为密度在开集上为正。涉及 $I$ 上矩阵的乘积时，先在 $I$ 上计算，再按零补全。特别 $G^{-1}$ 只在 $I$ 上求逆。

## 两个得分

用 Wirtinger 导数，取
$$
             A_i=\partial_{z_i}\log\rho,\qquad
             B_i=2\bar z_i+\bar z_i^2\partial_{\bar z_i}\log\rho .
$$
这两列及 $b_i\bar z_i$ 都在 $L^2$。令 $\Pi$ 为到 $\{\bar z_i:i\in I\}$ 张成空间的正交投影，取复内积对第一自变量线性。写 $\Gamma(F)_{ij}=\mu(F_i\overline{F_j})$，有
$$
 \boxed{\begin{aligned}
        K&=DGD,\\
        \Gamma(A)-\Gamma(B)&=D+L_w,\\
        \Gamma(A+b\bar z)-\Gamma(B)&=L_w-L_K,\\
        \Gamma((1-\Pi) A)-\Gamma(B)&=D+L_w-G^{-1}.
 \end{aligned}}                                                     \tag{1}
$$
且对所有 $i,j$，
$$
 \boxed{\qquad
      \sum_i(A_i+B_i+b_i\bar z_i)=0,\qquad
       \mu(A_i\overline{B_j})=-\mathbf1_{\{i=j\}}
                                            (\Gamma(B)\mathbf1)_i .
       \qquad}                                                       \tag{2}
$$
因此待证式等价于
$$
           \left\|\sum_i f_i(A_i+b_i\bar z_i)\right\|_2^2
                  \ \ge\
           \left\|\sum_i f_i B_i\right\|_2^2 .
                                                                    \tag{3}
$$
若左侧换为 $\|(1-\Pi)\sum f_i A_i\|_2^2$，所得是充分条件，因为在 $I$ 上
$$
          G^{-1}-D-L_K=(I_d-GD)^{\mathsf T}G^{-1}(I_d-GD)\succeq0 ,
$$
$I_d$ 为单位阵。更强的条件也可在固定普通图、任意场重数下单独考虑。

## 自旋量的三个读数

在 $i,j\in I$ 的场边中指定一支从场点出去的箭和一支回到场点的箭，允许 $i=j$，包括使用同一份副本。把两支的端点颜色从正改成负。其余场箭仍用正色，所以这两支箭必须属于同一条开迹，沿它的颜色为负。因而指定的一对连通的概率是 $\mu(\bar z_i z_j)$，必要时可用整体共轭交换约定。对箭求和即得 $K=DGD$。

在一条正重数普通边 $e=ij$ 的某个副本中任取一支箭，对正色、负色分别赋值 $1,-1$。按图平均颜色后，读数是该箭属于开迹的指示。对内点自旋积分时，该插入把对应的因子改为 $1-\bar z_i z_j$ 或其共轭。因此
$$
       w_e=k_{ij}\mu\left(\frac{1-\bar z_i z_j}{1+\bar z_i z_j}\right),
        \qquad
       b_i+\sum_{e\ni i}w_e
          =(n_i+2)\mu\left(\frac{1-|z_i|^2}{1+|z_i|^2}\right).      \tag{4}
$$
第二式也可给定图及所有颜色，按[点上的 Beta 分布](../thermal/spinor.md#两种颜色和一枚箭的记号)读出自旋第一坐标的均值。每个场入箭贡献一，每份普通边副本的到达箭与反向的出发箭有相同的无条件开迹概率。

## 两次分部

相对于 $\rho$，$A_i$ 为 $\partial_{z_i}$ 的散度，$B_i$ 为 $\bar z_i^2\partial_{\bar z_i}$ 的散度。因此 $j\in I$ 时
$$
       \mu(A_i z_j)=-\mathbf1_{\{i=j\}},\qquad \mu(B_i z_j)=0.
                                                                    \tag{5}
$$
在 $A_i+B_i$ 内把单点幂中的 $n_i$ 分给普通边和场边，逐项得到
$$
        A_i+B_i=-b_i\bar z_i+
          \sum_j k_{ij}\left(\frac{\bar z_j}{1+z_i\bar z_j}
                             -\frac{\bar z_i}{1+\bar z_i z_j}\right).
$$
求和给 (2) 首式。对 $i\ne j$，$\partial_{z_i}\overline{B_j}=0$，因为每条边的两个因子各自只含一端的非共轭变量。分部并用 (5) 即得 (2) 次式。

最后按两种散度分别分部，对 $i=j$ 得
$$
  \Gamma(A)_{ii}-\Gamma(B)_{ii}
      =(n_i+2)\mu\left(\frac{1-|z_i|^4}{(1+|z_i|^2)^2}\right).
$$
对 $i\ne j$ 则得到
$$
 \begin{aligned}
  \Gamma(A)_{ij}&=-k_{ij}\mu\big[(1+z_i\bar z_j)^{-2}\big],\\
  \Gamma(B)_{ij}&=-k_{ij}
           \mu\big[(\bar z_i z_j)^2(1+\bar z_i z_j)^{-2}\big].
 \end{aligned}
$$
由 (4) 两式之差为 $-w_e$，故有 (1) 第二行。用 (5) 对 $A$ 加线性项及扣去到线性空间的投影，得 (1) 末两行。

说明分部的适用性。在球面两个坐标图上，$\partial_z$ 与 $\bar z^2\partial_{\bar z}$ 都是光滑复向量场。相对于球面测度，密度正比于某个光滑复函数的模平方，局部取自每端的单位自旋量代表即可。因此两散度的平方乘密度在各紧坐标图上有界，包括密度的零处。读数 $z_j$ 在 $b_j>0$ 时的极点也被场因子抵消。可在每个零因子的模小于 $\epsilon$ 处截断，过渡带在 $\epsilon$ 至 $2\epsilon$ 之间，导数至多 $C/\epsilon$。带内密度至多 $C\epsilon^2$，体积趋零，故分部的截断误差由 Cauchy 趋零。混合导数中的二阶分母同样被对应因子的模平方抵消。以上计算因而无需在分布求导时另给零集上的项。

(2) 和一次 Cauchy 本身没有给出 (3)。令 $C=\Gamma(B)$，$D_0=\operatorname{diag}(C\mathbf1)$。把残差 $(1-\Pi)A$ 再投影到 $B$ 的张成空间，在可逆时只恢复 $D_0 C^{-1}D_0$ 这一份 Gram 阵，尚须处理余下部分。
