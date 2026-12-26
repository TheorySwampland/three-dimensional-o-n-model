# 偶数个能量的连通矩与同号双腿

**研究推导，待复核。** 在任意有限零场铁磁 XY 图上，写 $z_x=e^{\mathrm i\theta_x}$、$E_{ab}=\cos(\theta_a-\theta_b)$、$C(P)=\langle z^P\rangle$。位置名在荷表中代表正的一单位。取偶数 $m\ge2$，给定 $e_i=(a_i,b_i)$，允许位置及键重合，也可以是未加入作用的点对。$\kappa$ 表示联合累积量。

## 有限图的偶次不等式

有只依赖 $m$ 的常数 $A_m$，使
$$
 \boxed{\quad
   |\kappa(E_{e_1},\ldots,E_{e_m})|
       \le A_m\sum_{\substack{\sigma_i=\pm1\\\sum_i\sigma_i=0}}
                         C\left(\sum_i\sigma_i(a_i+b_i)\right).
       \quad}                                                       \tag{1}
$$
两次时见[能量协方差 (1)](../../embedding/energy.md#精确比较)。以下同时给出任意阶能量差矩的正上界。

取两份独立副本，写 $D_i=E_{e_i}-E'_{e_i}$。把两套角度改成 $\alpha+\delta,\alpha-\delta$，新的两套 Haar 乘积测度推前为原先的乘积测度。作用和及插入变为
$$
  2\sum_e J_e\cos\nabla_e\alpha\cos\nabla_e\delta,\qquad
               D_i=-2\sin\nabla_{e_i}\alpha\sin\nabla_{e_i}\delta ,
$$
其中 $\nabla_{ab}\alpha=\alpha_a-\alpha_b$。给定普通边的重数 $n=(n_e)$，记
$$
  P_n(\alpha)=\prod_e \cos(\nabla_e\alpha)^{n_e},\quad
  I_n=\int P_n(\alpha)\prod_i\sin\nabla_{e_i}\alpha\,d\alpha,\quad
  J_n(\sigma)=\int P_n(\alpha)e^{\mathrm i\sum_i\sigma_i(\alpha_{a_i}+\alpha_{b_i})}
                                                              d\alpha .
$$
归一化 Haar 测度略去常数。$J_n(\sigma)\ge0$，总号非零时为零。断言
$$
                        |I_n|\le\sum_\sigma J_n(\sigma).             \tag{2}
$$

事实上取实二分量自旋，普通副本作点积收缩，正弦插入作矩阵
$\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$
收缩。逐点用[球面配对展开](../../continuity/real-wick.md#被标记的一条路)。顶点总度为 $2d$ 时每个配对的权为 $1/(2^d d!)$。普通副本和有标号的插入边共同组成闭圈，每圈的收缩是沿圈所见矩阵的乘积的迹，逆向时取转置。含奇数个插入的圈给零，其余每圈的绝对值为二。

对所有圈都含偶数个插入的一份配对，在每条有插入的圈上按循环次序交替赋予插入边正负号。把每条插入边两端都换成同号向量 $(1,\sigma_i\mathrm i)$。这就得到 $J_n(\sigma)$ 中同一份配对，局部分母未变。沿每条连接相邻插入边的普通链，端向量的双线性内积为二，允许零步。于是有 $k\ge2$ 个插入的圈给 $2^k$，无插入圈给二。其它赋号的配对也都非负。这证明 (2)。

令 $Z$ 为单份配分，$w_n=Z^{-2}\prod_e (2J_e)^{n_e}/n_e!$。由绝对收敛的展开和 Cauchy，
$$
 0\le\left\langle\prod_i D_i\right\rangle
     =2^m\sum_n w_n I_n^2
     \le 4^m\sum_\sigma\sum_n w_n J_n(\sigma)^2
     =4^m\sum_\sigma C\left(\sum_i\sigma_i(a_i+b_i)\right).
                                                                    \tag{3}
$$
最后一步把两套方向还原到原来的两份角，指数只留在第一份。奇数次 $D$ 矩由交换副本为零。

偶数次联合累积量满足 $\kappa(D_i:i\le m)=2\kappa(E_{e_i}:i\le m)$。用矩表示左侧，只剩各块均为偶数的划分。将 (3) 用于每块。用余弦 Ginibre 的
$2C(P)C(Q)\le C(P+Q)+C(P-Q)$
逐次合并各块。每次只会将整块原有符号保留或反转，故仍是 (1) 的赋号。这样得到 (1)。

## 三维格的最近位置界

在三维最近邻自由 XY 的 $\beta_\chi$，以
$Y_l=\sum_{v\in Q_l} C_\infty(2v-2\cdot0)$
表示全格二荷和。任取有限子图，$0\le J\le\beta_\chi$，各 $e_i$ 是最近邻键。定义
$$
           d_i=1\vee\min_{j\ne i}|a_i-a_j|_\infty .
$$
则
$$
          |\kappa(E_{e_1},\ldots,E_{e_m})|
          \le C_m \prod_i \big(d_i^{-3/2}\sqrt{Y_{4d_i}}\big) .               \tag{4}
$$
右侧每一因子均含相应的平方根。事实上将 (1) 各荷矩按 Ginibre 放到全格，用[有界电荷的一步换位](../../embedding/energy.md#有界电荷的局部换位)把 $b_i$ 移到 $a_i$。再用[有限桥的荷表上界 (4)](../../large-charge/finitebridge.md#在最长边断开欧拉路)，额外放入同处的两枚异号普通腿，其位置离所有插入充分远。该式的普通二点因子为一，各双荷的平滑权不超过 $C d_i^{-3/2}\sqrt{Y_{4d_i}}$，由轴向比较及相邻二进壳求和得出。亦可在全格极限上直接使用该荷表上界。

若 $Y_l=l^{o(1)}$，所有距离在 $R$ 的某一固定次幂内，则 (4) 右端可写为 $R^{o(1)}\prod_i d_i^{-3/2}$。本页未把 (1) 推到奇数次。
