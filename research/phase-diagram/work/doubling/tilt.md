# 零场真实记录上改动冻结核的代价

研究推导，待复核。三维最近邻零场，固定有限 $N\ge2,\ \beta>0,\ m_*=0$。用[一轴高斯误差](screen.md)的平移不变参考态 $\pi$。$K$ 表示给定一份记录后的条件核，$T$ 是要加入条件作用的实随机变量。定义
$$
       K_T=\frac{e^T K}{K(e^T)},\qquad
       A_K(T)=\log K(e^T)-K T .
$$
本页所有扰动的系数均为确定有限支撑表。先抽原记录，再在记录上改作用。$K_T$ 的记录边缘与原来相同。

## 三种允许的扰动

以下记 $B$ 为表的平方和。都有
$$
 \boxed{\quad
       \log\pi e^{T-KT}\le C B,\qquad
       \log\pi e^{D(K\Vert K_T)}\le C B,\qquad
       \log\pi e^{D(K_T\Vert K)}\le 4 C B.
       \quad}                                                       \tag{1}
$$

* 若记录包含任一轴的平方表，可取 $T=\sum_i v_i U_i$，$B=\sum v_i^2$，其中 $U_i=\beta\sum_{j\sim i}s_i\cdot s_j$。记录本身不必局部或线性。
* 固定任意活动子空间 $P$，$1\le\dim P<N$。记录全部正交补坐标，写 $X_i=P s_i$。可取 $T=\sum_i v_i\beta\sum_{j\sim i} X_i\cdot X_j$，$B=\sum v_i^2$。
* 在上一种情形若 $\dim P=1,2$，可取逐边的 $T=\sum_{e=ij} v_e X_i\cdot X_j$，$B=\sum_e v_e^2$，边按无向计一次。只记活动半径表也有此式。

第一种的首式就是[高斯误差 (1)](screen.md#结论)，第二种相差一个记录可读的量。后两式只用 $D(K\Vert K_T)=A_K(T)$ 和
$$
          D(K_T\Vert K)
             =\left.\partial_s A_K(sT)\right|_{s=1}-A_K(T)
             \le A_K(2T)-2A_K(T)\le A_K(2T).
$$
所以仍需证明第三种的首式。

## 任意边权

给定正交补记录，取两份条件独立的活动块，记 $B_{ij}=X_i\cdot X_j$，第二份加撇号。由[全格的条件识别](../resample/mass.md#无磁化发散点)，一维和二维情形分别为自由符号或圆周极限，均只需半径。任意边表的差矩
$$
                \mathbb E\left[\prod_{a=1}^l
                      (B_{e_a}-B'_{e_a})\ \middle|\ K\right]
$$
非负。一维见[符号差矩](../percolation/noise.md#任意多枚边的差)。二维先取自由有限图，写两份角为 $\alpha+\eta,\alpha-\eta$，用两张独立均匀角先验的推前。两份作用之和的每条边贡献 $2\beta|X_i||X_j|\cos(\alpha_i-\alpha_j)\cos(\eta_i-\eta_j)$，差标签给 $-2|X_i||X_j|\sin(\alpha_i-\alpha_j)\sin(\eta_i-\eta_j)$。奇数枚时交换两份得零。偶数枚时展开作用，两个积分相同，得到非负平方和。送图至全格即得。

令 $w_i=\beta^{-1}\sum_{e\ni i}|v_e|$，$T_*$ 取第二种扰动的 $w$ 表。每条边的新权不小于原权绝对值，点表平方和至多为 $C B$。因此
$$
   \pi e^{T-KT}\le\mathbb E e^{T-T'}
         \le\mathbb E e^{T_*-T_*'}
         \le\big(\pi e^{2(T_*-KT_*)}\pi e^{-2(T_*-KT_*)}\big)^{1/2}.
$$
左侧第一步是条件 Jensen，第二步是逐项差矩。末式由第二种支付。因为活动块的条件律只依赖半径，最后也可仅给定半径。

## 使用范围

对三类中的任一种，若记录另按密度 $f$ 扰动、$\pi f=1$，则
$$
     \pi[fD(K\Vert K_T)]\le C B+\pi[f\log f],\qquad
     \pi[fD(K_T\Vert K)]\le4C B+\pi[f\log f] .
$$
这是熵变分。周期图同理在右端加 $o_L(V)$，其条件块直接按有限图读取。特别是在原来实际记录上均匀改动冻住的温度，两个方向的平均相对熵每点至多为温差的平方乘常数。这些界没有对真实温度改变时的记录相对熵给出二次上界。对活动二维块，[一般图二阶估计](../percolation/circuit.md)还允许同向平面场和原图无平移对称，本页指数矩用到零场真实格点的高次荷。
