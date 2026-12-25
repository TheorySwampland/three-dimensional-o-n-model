# 任意指定点的高斯向量与迹类压缩

**研究推导，待复核。** 用[锚点的所有阶](wishart.md)和[独立定向给出的整数表](imbalance.md)。普通有限连通零场指数图，固定锚点 $o$，取 $N=3,4,6$，记 $\gamma=2/\delta=\alpha-1$。原自旋在 $o$ 定向以后，$\zeta_i=X_i+\mathrm iY_i$。

## 删去一个高斯方向

取任意 $i\ne o$，给定各个 $B_j$，独立于其它试验取协方差 $B_i$ 的中心 $\mathbb F$ 高斯向量 $v=B_i^{1/2}g$，仍用每个标准实坐标方差 $1/\delta$ 的约定。$B_i$ 为迹类，所以 $v$ 几乎处处为 Hilbert 空间中非零向量。置
$$
           u=\|v\|^2,\qquad P_v=I-vv^*/u,\qquad
           B\!\downarrow_v=(P_v B_j P_v)_{j\ne o}.
$$
以下的算子测试不读共同基及共同零空间。可具体取各有序乘积的实迹、单个 Hermite 线性组合的有序本征值、行列式等量组成的可数列的任意非负 Borel 函数。则
$$
 \boxed{\quad
       \mathbb E\left[u^2
            F(B\!\downarrow_v,\partial+e_i-e_o)\right]
                         =\mathbb E F(B,\partial) .
            \quad}                                                  \tag{1}
$$
其中 $\partial$ 是独立定向后的出入度差除以二。特别以 $u^2$ 改权后，压缩了的算子表恢复原律，同时整数表需补一次标号转移。若不关心整数表，可用[固定对称的复制模型](nonnull.md)而不保留该记录。

取 $r\ge2$，在[锚点定律](nonnull.md#无余项的锚点公式)中回到压缩之前的矩阵 $M$。这次按[同时降阶](../inequality/compress.md#同一压缩关系)在点 $i$ 取 $w$，协方差 $M_i$。低一阶的锚点权仍取在 $o$。$Q$ 是 $w^\perp$ 上的标准正交基，置 $y=M_o^{-1/2}w$。则
$$
       |w|^4\det(Q^*M_o Q)^2=\det M_o^2 |y|^4,\qquad
              y\ \text{的条件协方差为 }A_{i,r}.
$$
合同后压缩的方向正是 $y$。低一阶的列标签在 $i$ 处多一列，所以[整数表的定义](imbalance.md#降阶时不改变整数记录)给出 $\partial+e_i-e_o$。于是给定 $A_{j,r}$ 取这样的 $y$，压缩到 $y^\perp$ 并选共同均匀基，以 $|y|^4/[r(r+\gamma)]$ 改权后即得到低一阶的锚点律和整数表。常数 $r(r+\gamma)$ 与 $i$ 无关，取 $i=o$ 时就是标准高斯长度的四阶矩。

现在用 $A_{j,r}=G_r B_j G_r^*$，令 $y=G_r v$。给定 $B,v,y$ 后，$G_r$ 在 $v^\perp$ 上的部分仍是独立标准高斯。把行压到 $y^\perp$ 并选共同基，于是所得的矩阵表恰由 $r-1$ 行独立高斯作用在 $B\!\downarrow_v$ 上。另一方面给定 $B,v$ 时 $\mathbb E_G |y|^4=r(r+\gamma)u^2$。所以 (1) 的两边用任意固定行数的高斯进行二次型试验，都给出相同联合律。

说明这样已能识别所述算子读数。对任意有限个迹类正算子 $B_j$，独立行数 $k$ 趋于无穷时，$\operatorname{tr}(A_{j_1,k}\cdots A_{j_m,k})/k^m$ 依概率趋于相应的算子乘积实迹。有限维时用高斯样本协方差的大数律即可。一般情形先取共同有限维压缩，误差的归一迹范数期望至多是原算子差的迹范数，因对正负部分各作一次高斯期望即可。归一算子范数由迹范数控制，故有限个乘积也可传递。单个 Hermite 线性组合的平方以上各次迹及第一次迹决定其非零本征值和行列式，例如可用在每个本征值处放其平方质量的紧支撑测度。将有限维极限逐个条件化后再对任意有界连续测试取回平均，得到联合律，因而 (1) 成立。

## 单调的测试

令
$$
          T_j=\operatorname{tr}B_j,\quad
          R_j=T_j^2+\gamma\operatorname{tr} B_j^2,\qquad
                       Q_{ij}=\operatorname{tr}(B_iB_j).
$$
由实高斯矩 $\mathbb E[u^2\mid B]=R_i$，故 $\mathbb E R_i=1$。每个 $B_j$ 在正交压缩下逐个有序本征值都不增。因此若 $F$ 不用整数表，且所有共同压缩都使其不增，则
$$
             \operatorname{Cov}(R_i,F)
               = \mathbb E\big[u^2(F(B)-F(B\!\downarrow_v))\big]
                 \ge0 .                                             \tag{2}
$$
例如可取任意有限个非负表 $c$ 下的 $B(c)$ 的谱读数的递增函数，只要可积。特别有
$$
      \operatorname{Cov}(R_i,T_j)
                  =\mathbb E\left[T_i Q_{ij}
                                   +\gamma\operatorname{tr}B_i^2 B_j\right].
$$
因为 $T_j$ 的减量为 $v^*B_jv/u$。取整数 $l\ge0$，以 $P_l^{(N)}$ 表示归一带状球谐，还有
$$
       \mathbb E\big[R_i\, l! e_l(B_j)\big]
                       \ge \langle P_l^{(N)}(C_{oj})\rangle .
$$
$e_l$ 是初等对称式。所有这些矩由[迹的矩](wishart.md#一个随机算子族)有限。

## 两个不同次数的正算子

对实测试令
$$
   \mathcal L_i F(B)=\mathbb E_v[u F(B\!\downarrow_v)],\qquad
   \mathcal D_i F(B)=\mathbb E_v[u^2 F(B\!\downarrow_v)] .
$$
本节不读整数表。$\mathcal L_i$ 在给定算子律的二阶空间上为正的压缩，因为条件 Cauchy 和 (1) 给
$$
       \mathbb E|\mathcal L_i F|^2
                      \le \mathbb E\mathcal D_i|F|^2=\mathbb E|F|^2 .
$$
正指保非负函数。$\mathcal D_i$ 在一阶空间上同样是保积分的正算子。每组内的算子相互交换，并且对 $F\ge0$，
$$
                     \mathcal L_i\mathcal D_j F
                                 \le\mathcal D_j\mathcal L_i F .     \tag{3}
$$
事实上对每个 $i,j$ 先独立取 $v_i,v_j$，若重合仍取两份。第二个向量投到第一个的正交补就有第二次所需的条件协方差。令
$c=|\langle v_i,v_j\rangle|^2/(\|v_i\|^2\|v_j\|^2)$，两次压缩后同为向量张成空间的正交补。两次取一次幂时乘子为 $\|v_i\|^2\|v_j\|^2(1-c)$，两次取二次幂时乘它的平方。而 (3) 两边的乘子分别为
$$
        \|v_i\|^2\|v_j\|^4(1-c)^2,\qquad
                \|v_i\|^2\|v_j\|^4(1-c).
$$

在 $o$ 固定方向的真实自旋图上，任意两张非负整数次数表 $a,b$ 满足
$$
   \boxed{\qquad
       \left\langle\prod_{i\ne o}\zeta_i^{a_i}\bar\zeta_i^{b_i}
                              \ \middle|\ s_o=e_X\right\rangle
           = \mathbb E
             \left[\left(\prod_i \mathcal L_i^{a_i}1\right)
                   \left(\prod_i \mathcal L_i^{b_i}1\right)\right].
           \qquad}                                                  \tag{4}
$$
右侧各括号指所有算子相继作用在同一个常数一上。确实对一次幂算子相继取样，乘子为全部高斯列的 Gram 行列式，平均即混合行列式系数。具体地，对 $c_i\ge0$，$\mathcal L(c)=\sum c_i\mathcal L_i$，由混合行列式关于各列协方差的多重线性，
$$
          \mathcal L(c)^l1 = l!\,e_l\big(\sum c_i B_i\big).
$$
可先把高斯投影到有限维，用独立列的秩一行列式展开，再由迹类收敛取极限。按[全部平面源 (1)](fredholm.md#结论)比较系数即得 (4)。所以 $\mathcal L_i$ 在由这些单项式生成的闭子空间上等距等价于平面变量 $\zeta_i$ 的乘算子作用在全纯多项式闭包上。这里没有假设各 $\mathcal L_i$ 在整个空间自伴。

最后有
$$
     \langle C_{oi} C_{oj}\rangle
       =\mathbb E\left[u\left(\tfrac12T_j(B)
                         +\tfrac12T_j(B\!\downarrow_v)\right)\right].
$$
由[二阶公式 (3)](wishart.md#固定图的三个二阶公式)，只须使用
$\mathbb E[u T_j(B\!\downarrow_v)]=\mathbb E(T_iT_j-Q_{ij})$。要与 $\mathbb E T_i\,\mathbb E T_j$ 比较仍然需要一次幂的重权，而 (1) 只直接处理二次幂。
