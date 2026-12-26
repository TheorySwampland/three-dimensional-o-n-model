# 独立保留整块读数时的旋转 Fisher 信息

本页是有限维概率不等式，研究推导，待复核。允许每个被保留的字母都是一整套角，也允许这些字母来自相关信号。只要求在整个字母上有一条保参考测度的光滑流。应用见[真角小盒](patch.md)。

## 未读点的得分矩阵

取有限指标集 $V$。随机表 $Z=(Z_i)_{i\in V}$ 的各字母空间为紧流形，有各自的光滑概率测度。全表相对于乘积测度有光滑严格正的密度。对每个 $i$ 给一条保测流，记方向导数为 $D_i$。$f_S$ 表子表 $S$ 的边缘密度，定义
$$
       u_i(S)=D_i\log f_{S\cup\{i\}},\qquad
       J_i(S)=\mathbb E u_i(S)^2  .
$$
这是给定其余已读字母后第 $i$ 个字母的条件得分及其平方平均。若 $i\in S$，也写 $u_i(S\setminus i)=u_i(S)$。令 $S$ 独立于读数，每个 $i$ 以概率 $p$ 独立保留，$\mathbb E_p$ 为掩膜期望。置
$$
    A(p)=\sum_i\mathbb E_p J_i(S),\qquad
    I(p)=\mathbb E_p\mathbb E\left(\sum_{i\in S}u_i(S)\right)^2 .
$$
$I(p)$ 是给出掩膜与全部被保留字母时，共同运动的 Fisher 信息。则 $A,I$ 在 $[0,1]$ 非减，且
$$
 \boxed{\qquad
       I(p)\le \frac{p}{1-p}A(p)+p^2 A'(p)
             \quad(0<p<1),\qquad
       I(p)\le 8p A(2p)\quad(0<p\le1/4).
 \qquad}                                                           \tag{1}
$$

**证明。** $i,j\notin K$ 时，$u_i(K)$ 是 $u_i(K\cup j)$ 在 $(Z_K,Z_i)$ 上的投影。对共同得分，删去一枚字母时，该字母的导数积分为零，其余各项仍取投影。这证明单调性。对有序对 $i\ne j$，固定 $K\subset V\setminus\{i,j\}$，记
$$
       b_i=u_i(K),\quad b_j=u_j(K),\qquad
       d_i=u_i(K\cup j)-b_i,\quad d_j=u_j(K\cup i)-b_j .
$$
因为 $\mathbb E[u_i(K\cup j)\mid Z_K,Z_j]=0$，有
$$
   \mathbb E[u_i(K\cup j)u_j(K\cup i)]
             =\mathbb E[d_i d_j]-\mathbb E[b_i b_j].                \tag{2}
$$
第一项用 Cauchy 后，对所有有序对及相应 $K$ 取独立保留率 $p$ 的和，至多为
$$
       \sum_{i\ne j}\mathbb E_{p,K}\left[J_i(K\cup j)-J_i(K)\right]
                            =A'(p) .
$$
最后一步为独立保留概率的多项式微分。第二项则必须保留符号。按同一张未读表来加总，
$$
 \begin{aligned}
  \sum_{i\ne j}\mathbb E_{p,K}\mathbb E[b_i b_j]
      &=\frac1{(1-p)^2}\mathbb E_p
                \sum_{i\ne j,\ i,j\notin S}\mathbb E[u_i(S)u_j(S)]\\
      &\ge-\frac1{(1-p)^2}\mathbb E_p
                          \sum_{i\notin S} J_i(S)
       =-\frac{A(p)}{1-p}.
 \end{aligned}
$$
这是把所有未读字母各自追加到同一个 $S$ 上，按联合真实样本计算的得分平方非负。将 (2) 的和乘上两字母都被选的概率 $p^2$，加上对角项 $p A(p)$，即得首式。在 $[p,2p]$ 上积分并用单调性得次式。

## 加强一个字母

现在令每条流都是周期 $2\pi$ 的圆作用。假定还有一张加强表 $Z^\sharp$，各个字母的条件密度给定其余任意子表时都在 $[c,C]$，$0<c\le1\le C$。弱表 $Z$ 由强表逐字母独立加角噪声所得，噪声在各字母的第 $n$ 谐波上的乘数为 $(1+\tau n^2)^{-1}$，$\tau>0$。这正是先抽均值一的指数变量 $B$，再转一个方差 $2\tau B$ 的中心正态角。写
$$
   D^\sharp(p)=\mathbb E_p D\left(P_{Z_S^\sharp}\ \Big\Vert\
                                  \bigotimes_{i\in S}P_{Z_i^\sharp}\right).
$$
则有
$$
 \boxed{\qquad
  I(p)\le C_0\left(
       \frac p c\sum_i\int|D_i f_{\{i\}}|^2+
                         \frac{C}{c\tau}D^\sharp(4p)\right),
                         \qquad 0<p\le1/8 .
 \qquad}                                                          \tag{3}
$$
$C_0$ 为数值常数。第一项可换成 $C p/c$ 乘各个弱字母自身的 Fisher 信息之和。只用一个强度加倍后的多点相对熵，不对强字母的全表得分求导。

事实上，对 $i\notin S$，给定弱表 $Z_S$ 后，令 $g$ 为 $Z_i^\sharp$ 的条件密度，$g_0$ 为其原始边缘。二者仍在 $[c,C]$，弱字母的条件密度由 $g$ 加角噪声给出。记角噪声算子为 $L$，则
$$
       \|D_i L(g-g_0)\|_2^2
              \le \frac1{4\tau}\|g-g_0\|_2^2
              \le \frac{C}{2\tau}D(g\Vert g_0).
$$
第一步按圆作用的正交 Fourier 投影，第二步用 $x\log x$ 在 $[c,C]$ 上的二阶导数下界。条件密度的下界 $c$ 给出
$$
         J_i(S)\le\frac2c\int|D_i f_{\{i\}}|^2+
                         \frac{C}{c\tau} I(Z_i^\sharp; Z_S^\sharp),
$$
这里先对 $Z_S$ 平均再用数据处理。对 $S$ 取期望并加总，末项的互信息和就是 $(D^\sharp)'(p)$，因为追加一个字母时总关联熵的增量是它与此前子表的互信息。该导数非减，故 $(D^\sharp)'(2p)\le D^\sharp(4p)/(2p)$，代入 (1) 即得。

若弱表由给定隐变量后独立生成的各角密度 $k_i$ 构造，且 $|D_i^2k_i|\le C_1 k_i$，则取 $\tau\le(2C_1)^{-1}$ 即可用 $k_i^\sharp=k_i-\tau D_i^2 k_i$ 构造加强表。只需在各个局部密度上计算二阶导数。逐字母加角噪声后恰好恢复弱表的完整联合律。
