# 一行内允许任意协方差的列

研究推导，待复核。以下把[固定各列的公式](../inequality/incidence.md)从独立元扩展到任意协方差的高斯行。列之间可有相关，记列数为 $k$。这给出[零场环境的同一性](marginal.md)，也给出一族底自旋收缩期望的非负性。

## 配分恒等式

仍取
$$
 (N,\mathbb F,\delta)=(3,\mathbb H,4),(4,\mathbb C,2),(6,\mathbb R,1),
       \qquad \alpha=N/2 .
$$
每点 $i$ 给定 $\mathbb F^k$ 上半正定阵 $Q_i$。点 $i$ 有 $n_i$ 行，矩阵 $X$ 的每一行是 $x^*$，其中 $x$ 为协方差 $Q_i$ 的中心高斯列，即 $Q_i^{1/2}$ 乘标准列。各行独立。按点重复 $a_i\ge0$ 得对角阵 $A$，记
$$
 F(a,0)=[t^k]\det(A+tXX^*) .
$$
用下节的形式定义多项式 $P(Q,s)$，$s_i$ 是 $N$ 维单位向量。则
$$
 \boxed{\qquad
 \sum_{(n_i)}\frac{\mathbb E_X F(a,0)^2}{\prod_i n_i!(\alpha)_{n_i}}
    =\mathbb E_0\, P(Q,s)\exp\left(2\sum_i a_i s_i^1\right).
 \qquad}                                                           \tag{1}
$$
右侧为独立均匀球面积分。若各 $Q_i$ 共用一组正交分块，$P$ 按块相乘。尤其每个独立列 $j$ 给出通常因子
$$
                 \left|\sum_i (Q_i)_{jj}s_i\right|^2 .
$$
故其余普通指数作用也可保留在 (1) 中。这里并不主张 $P$ 逐点非负。

## 二次外形式

在 $4k$ 维复线性空间内作外积，省略楔号。定义 $\Omega_Q(u)$，它对 Hermitian 阵 $Q$ 和 $u\in\mathbb R^N$ 分别实线性。置 $\Xi$ 为取最高次系数，方向由 $\Xi\exp\Omega_I(e_1)=1$ 规定。令
$$
                P(Q,s)=\Xi\exp\left(\sum_i\Omega_{Q_i}(s_i)\right).
$$
三个数域用到的两条共同性质为
$$
 \begin{aligned}
     \Xi\exp\Omega_Q(e_1)&=\det(Q)^2,\\
     \mathbb E_g\Omega_Q(g)^2&=2\mathbb E_x\Omega_{xx^*}(e_1)^2 ,
              \qquad x\text{ 的协方差为 }Q .
 \end{aligned}                                                     \tag{2}
$$
$g$ 为 $N$ 维标准实高斯。每种构造下，合同 $Q\mapsto D QD^*$ 都由慢指标上相同的基向量变换实现，因此第二式只须验 $Q=I$。第一式则从谱分解和单位阵的归一得到，每个实特征值在最高次上出现两次。还会用到存在一个传递作用于单位球面的正交群子群，保持 $P$ 在所有 $s_i$ 上同时变换不变。

### 四个自旋分量

令
$$
 U(u)=\begin{pmatrix}z&w\\-\bar w&\bar z\end{pmatrix},
 \qquad z=u_1+\mathrm i u_2,\quad w=u_3+\mathrm i u_4 .
$$
用基向量 $e_{la},f_{la}$，$1\le l\le k$，$a=1,2$。取
$$
            \Omega_Q(u)=\sum_{l,m,a,b}Q_{lm}U_{ab}(u)e_{la} f_{mb}.
$$
合同的慢指标变换分别是 $D,\bar D$。在快指标上左乘任意 $SU(2)$ 矩阵保持最高次系数，且在单位球面上传递。令 $L_{ab}=\sum_l e_{la}f_{lb}$，则
$$
        \mathbb E_g\Omega_I(g)^2=4(L_{11}L_{22}-L_{12}L_{21}).
$$
对标准复高斯列 $x$，令 $\phi_a=\sum_l x_l e_{la}$、$\psi_a=\sum_l\bar x_l f_{la}$。有
$\Omega_{xx^*}(e_1)^2=2\phi_1\psi_1\phi_2\psi_2$。
交叉配对时 $\psi_1$ 和 $\phi_2$ 的次序带一个负号，故其期望为上式的一半。

### 三个自旋分量

用四元数的复矩阵表示，单个数写为
$\left(\begin{smallmatrix}z&-\bar w\\w&\bar z\end{smallmatrix}\right)$。
记 $\rho(Q)$ 为相应 $2k$ 阶复表示，
$J$ 为逐对重复 $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$。
$\rho(Q)J$ 是反对称阵。取
$$
 U(u)=\begin{pmatrix}u_1+\mathrm i u_2&\mathrm i u_3\\
                   \mathrm i u_3&u_1-\mathrm i u_2\end{pmatrix},
 \qquad
 \Omega_Q(u)=\tfrac12\sum_{l,m,a,b}
               (\rho(Q)J)_{lm}U_{ab}(u)\,d_{la}d_{mb} .
$$
这里 $l,m$ 各取 $2k$ 个慢指标，$a,b=1,2$。慢指标的合同变换由 $\rho(D)$ 实现，因为 $\rho(D)^*J=J\rho(D)^{\mathsf T}$。快指标的 $SU(2)$ 合同保持最高次系数，在球面上传递。事实上单位球恰给对称的 $SU(2)$ 矩阵，每一张都有对称的 $SU(2)$ 平方根，除 $-I$ 外可取归一化后的 $I+U$，$-I$ 可取 $\operatorname{diag}(\mathrm i,-\mathrm i)$。

令 $e_{la}=d_{2l-1,a}$，$f_{la}=d_{2l,a}$，
$M_{ab}=\sum_l(e_{la}f_{lb}+e_{lb}f_{la})$。于是
$$
         \mathbb E_g\Omega_I(g)^2=M_{11}M_{22}-M_{12}^2 .
$$
标准四元数高斯列 $x$ 的复表示有两列 $p,q$，每一对坐标上分别是 $(z,w)$ 和 $(-\bar w,\bar z)$，$z,w$ 独立且模方均值 $1/2$。令
$\phi_a=\sum_l p_l d_{la}$、$\psi_a=\sum_l q_l d_{la}$。
因 $\rho(xx^*)J=pq^{\mathsf T}-qp^{\mathsf T}$，
$\Omega_{xx^*}(e_1)^2=2\phi_1\psi_1\phi_2\psi_2$。
同类间配对为零，$\mathbb E\phi_a\psi_b=M_{ab}/2$。再用交叉配对的负号，得 (2)。

### 六个自旋分量

用 $4$ 阶复反对称阵 $U(u)$，上三角元规定为
$$
    U_{12}=z,\quad U_{13}=w,\quad U_{14}=v,\quad
    U_{34}=\bar z,\quad U_{24}=-\bar w,\quad U_{23}=\bar v ,
$$
其中 $z,w,v$ 依次用两维实坐标组合成复数。用基 $d_{la}$，$1\le l\le k$、$1\le a\le4$。取
$$
           \Omega_Q(u)=\sum_{l,m}\sum_{a<b}Q_{lm}U_{ab}(u)d_{la}d_{mb}.
$$
慢指标用实矩阵 $D$。快指标用 $SU(4)$ 合同，对应于反对称阵作同一合同。这里的单位球正是所有酉且 Pfaffian 为一的反对称阵，如由四阶反对称阵的逆公式可见。它们在 $SU(4)$ 合同下互相到达。事实上 $w\mapsto U\bar w$ 是平方为 $-I$ 的反酉映射，取一对正交向量 $w,-U\bar w$，再在正交补取另一对，即得将 $U(e_1)$ 变为 $U$ 的酉合同，Pfaffian 给出变换行列式为一。因此该合同在实向量空间上诱导保持球面的线性作用。

令 $L_{ab}=\sum_l d_{la}d_{lb}$，有
$$
   \mathbb E_g\Omega_I(g)^2
                 =4(L_{12}L_{34}-L_{13}L_{24}+L_{14}L_{23}).
$$
对标准实高斯 $x$ 取 $\phi_a=\sum_l x_l d_{la}$。此时
$\Omega_{xx^*}(e_1)^2=2\phi_1\phi_2\phi_3\phi_4$。
三种配对依次给出同样三项，整体为上式的一半。

## 求积

先设 $a=0$。在外代数中偶次形式交换，逐点用球面矩和 (2) 得
$$
 \mathbb E_{s_i}\exp\Omega_{Q_i}(s_i)
   =\sum_{n_i\ge0}\frac{(\mathbb E_g\Omega_{Q_i}(g)^2/4)^{n_i}}
                              {n_i!(\alpha)_{n_i}}
   =\sum_{n_i\ge0}\frac{(\mathbb E_x\Omega_{xx^*}(e_1)^2/2)^{n_i}}
                              {n_i!(\alpha)_{n_i}}.
$$
由秩一，$\Omega_{xx^*}(e_1)^3=0$。取最高次恰须 $\sum_i n_i=k$，对所得的 $k$ 个独立行，可把每个 $\Omega_{xx^*}(e_1)^2/2$ 换回 $\exp\Omega_{xx^*}(e_1)$，低次项均无贡献。用 (2) 第一式得到 $\det(X^*X)^2$，即 (1) 的零场式。

一般 $a$ 时，对各 $Q_i$ 直和 $a_i I_r$。在 $\sum_i n_i=k+r$ 下相当于在 $X$ 右边补 $r$ 列协方差为 $A$ 的独立高斯 $Y$。则
$$
       \mathbb E_Y\det([X,Y]^*[X,Y])^2=r!(\alpha)_r F(a,0)^2 .
$$
若 $X$ 列满秩，设 $V$ 是 $\ker X^*$ 的正交列基，则
$F(a,0)=\det(X^*X)\det(V^*A V)$。余下是 $V^*Y$ 的方阵行列式矩，由逐列正交化即得。否则两边为零。另一方面，$P$ 中这 $r$ 列的贡献为 $|\sum_i a_i s_i|^{2r}$。除以 $r!(\alpha)_r$ 再求和正好给
$\exp(2\sum_i a_i s_i^1)$ 的球面方向平均。由以上各自的传递作用，积分后方向无关，得到 (1)。
