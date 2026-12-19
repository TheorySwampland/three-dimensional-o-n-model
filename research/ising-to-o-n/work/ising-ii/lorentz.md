# 易面模型的 Lorentzian 收缩与球面协方差支配

## 三分量易面定理

取任意有限无自环图，令各点自旋 $(T_i,V_i,W_i)$ 的参考律为 $S^2$ 上的均匀概率。用以下权重归一化，
$$
 \exp\left(\sum_{i<j}\left[
 A_{ij}(V_i V_j+W_i W_j)+B_{ij}T_iT_j\right]+\sum_i b_i T_i\right)
 \prod_i w_i(T_i).
$$
这里 $A_{ij}\ge|B_{ij}|$，$b_i$ 为任意实数，$w_i$ 为 $[-1,1]$ 上有界非负对数凹函数，正值集含有非空开区间。特别允许把非负仿射函数的正整数次幂限制到它非负的任一子区间，在外面取零。则对任意两点 $i,j$，包括相同点，有
$$
 \boxed{\qquad
  |\operatorname{Cov}(T_i,T_j)|\le \langle V_i V_j\rangle .
  \qquad}                                                              \tag{1}
$$
截断权允许区间内部和端点有不同取值，只须保留对数凹。下文给出独立的量子收缩证明。和[不带截断的三分量荷变量](../continuity/heisenberg.md)相比，关键是中间多项式只要求 Lorentzian 性质。一般的区间截断不保持完整的实稳定性。

### 齐次核和二次判据

对 $m$ 个二态的矩阵 $M$，假设矩阵元非负且只连接有相同数目 $1$ 的基向量。取齐次多仿射核
$$
 \mathcal K_M(x,y)
 =\sum_{\sigma,\tau\in\{0,1\}^m}
        M_{\sigma\tau} x^\sigma y^{\mathbf1-\tau}.
$$
输入位取补，因而每项次数为 $m$。张量积对应不交变量的乘积。串接两个矩阵时，若 $u,v$ 是待接的一对输入、输出变量，则对乘积作
$$
 f\longmapsto\left.(\partial_u+\partial_v)f\right|_{u=v=0}.             \tag{2}
$$
只有两个中间位相同的项被保留，且恰好求和一次。部分迹也用这个操作。

用 [Brändén–Huh，Lorentzian polynomials](https://arxiv.org/pdf/1902.03719) 的闭包性质。非负线性代换、偏导、乘积、极化及系数极限保持 Lorentzian 性质或给零。线性代换和乘积见该文定理 2.10、推论 2.32，极化见命题 3.1，偏导和闭性亦见定理 2.25。特别地 (2) 可先把 $u,v$ 代入同一个变量，再求一次导数并取零。以下核都非负，最终归一化的迹严格正。

保留两位，基次序 $00,01,10,11$。对实对称矩阵
$$
 R=\begin{pmatrix}
 a&0&0&0\\
 0&b&e&0\\
 0&e&c&0\\
 0&0&0&d
 \end{pmatrix},\qquad a,b,c,d,e\ge0,
$$
所得四个自由变量的二次核为
$$
 a y_1 y_2+b x_2 y_1+c x_1 y_2+d x_1 x_2
              +e(x_1 y_1+x_2 y_2).
$$
它是 Lorentzian 二次式当且仅当
$$
 \boxed{\quad |\sqrt{ad}-\sqrt{bc}|\le e\le\sqrt{ad}+\sqrt{bc}.\quad}     \tag{3}
$$
确实，其 Hessian 的行列式为
$$
 [e^2-(\sqrt{ad}+\sqrt{bc})^2]\,[e^2-(\sqrt{ad}-\sqrt{bc})^2].
$$
非负系数的二次式为 Lorentzian 等价于 Hessian 至多有一个正特征值。这里 Hessian 迹为零，矩阵逐项非负，故最大特征值支配任一特征值的绝对值。若有两个正特征值则须有两个严格负特征值，行列式严格正。反过来，若至多一个正特征值，行列式非正。因此等价于 (3)。

用 $\sigma^1,\sigma^2,\sigma^3$ 表示 Pauli 矩阵，$\sigma^3=\operatorname{diag}(1,-1)$。以 $s=\operatorname{Tr}R>0$ 归一化，则
$$
 \left|\operatorname{Cov}_R(\sigma_1^3,\sigma_2^3)\right|
 =\frac{4|ad-bc|}{s^2}
 \le\frac{4 e(\sqrt{ad}+\sqrt{bc})}{s^2}
 \le\frac{2e}s=\langle\sigma_1^1\sigma_2^1\rangle_R .                   \tag{4}
$$
这一步只用到收缩到两位后尚存的二次性质。

### 基本作用与单点截断

非负对角的一位矩阵给非负线性式。对两位和 $t\ge0$ 考察
$$
 \exp\left(t[A(\sigma_1^1\sigma_2^1+\sigma_1^2\sigma_2^2)
                    +B\sigma_1^3\sigma_2^3]\right).
$$
其矩阵恰为上述形式，其中
$$
 a=d=e^{tB},\qquad b=c=e^{-tB}\cosh(2tA),\qquad e=e^{-tB}\sinh(2tA).
$$
(3) 等价于 $e^{-2tA}\le e^{2tB}\le e^{2tA}$，故由 $|B|\le A$ 成立。

每个格点取 $m$ 位，写 $S^k=m^{-1}\sum_{a=1}^m\sigma_a^k$，$P_m$ 为该点全对称子空间的正交投影。对一个允许的 $w$ 令 $w_j=w(1-2j/m)$。矩阵 $P_m w(S^3)$ 在含 $j$ 个 $1$ 的基向量之间的每个矩阵元都为 $w_j/\binom mj$。于是其核是
$$
 \sum_{j=0}^m\frac{w_j}{\binom mj}e_j(x)e_{m-j}(y),                      \tag{5}
$$
其中 $e_j$ 是初等对称多项式。这恰是
$\sum_j\binom mj w_j X^j Y^{m-j}$ 在两组各 $m$ 个变量上的极化。因为 $w_j$ 没有内零且对数凹，由 [Brändén–Huh，例 2.26](https://arxiv.org/pdf/1902.03719#page=22) 的二元判据，极化前的式子是 Lorentzian，故 (5) 也是。若 $m$ 过小而正值区间内没有采样点，则只从充分大的 $m$ 开始。

### 有限矩阵和经典极限

将定理指数中的 $T,V,W$ 换成每点的 $S^3,S^1,S^2$，所得矩阵为 $H_m$。对所有点取张量积
$$
 Q_m=\bigotimes_i [P_m w_i(S_i^3)],\qquad
 R_m=e^{H_m/2}Q_m e^{H_m/2}.
$$
矩阵 $R_m$ 对称、半正定、逐项非负，且保持所有位中 $1$ 的总数。其核为 Lorentzian。事实上每项边作用是上述两位生成元在 $m^2$ 对位上的平均，场作用是实对角的一位生成元的和。对每个固定 $m$ 用 Lie 乘积公式、(2) 及系数极限即可。两侧各取半个指数，是为了保持最终实对称，并没有要求截断权与 $H_m$ 交换。

对任意不同的两位取其余位的部分迹，仍对称、非负且保留两位的总数，故 (4) 成立。对不同格点 $i,j$ 将其上 $m^2$ 对位平均，就得到归一化状态 $R_m$ 下
$$
 |\operatorname{Cov}(S_i^3,S_j^3)|\le \langle S_i^1 S_j^1\rangle .
$$
若 $i=j$，异位项同理，余下同位的每项有 $\operatorname{Var}(\sigma_a^3)\le1=\langle(\sigma_a^1)^2\rangle$，故也成立。

最后，$H_m$ 和每个 $S_i^k$ 均保持各点全对称子空间。在此子空间取归一化迹。对任意固定次数的 $S_i^k$ 词，迹极限是相应经典单项式的球面积分。为见此，给 $s\in S^2$ 选单位二态 $v_s$ 使 $v_sv_s^*=(I+s\cdot\sigma)/2$，则
$$
 \int |v_s^{\otimes m}\rangle\langle v_s^{\otimes m}|\,ds=P_m/(m+1).
$$
在按 $1$ 的个数归一化的对称基上，方位角积分消去非对角元，而第 $j$ 个对角元为 $\binom mj\int_0^1 t^j(1-t)^{m-j}\,dt=1/(m+1)$。在这种张量积向量上展开给定次数的词，涉及重复位的项只占 $O(1/m)$，其余项都给出经典坐标乘积。各点独立使用此公式即可。因 $\|H_m\|$ 有与 $m$ 无关的上界，两个半指数都可以按算子范数一致作多项式逼近。连续单点权也可一致逼近。

对一般允许的单点权，在正值区间内部对数凹保证连续，至多只在两个端点有跳跃。对称子空间上 $S^3$ 的归一化谱律为 $1-2j/m$ 的等权离散律。因而用一致有界的连续函数逼近 $w$ 时，可使两者在这个谱律下的 $L^1$ 距离随 $m$ 取上极限后任意小。逐点换权，归一化迹的误差由该距离乘其余因子的算子范数界控制，直接使用迹范数不等式即可。经典积分也有同样的逼近。最后的分母极限是正的经典配分函数。这证明 (1)。

## 任意分量数的协方差支配

令 $N\ge3$，在 $\mathbb R^N$ 中取一个维数 $N-2$ 的子空间 $E$，写单位自旋 $s_i=(u_i,Z_i,U_i)$，$u_i\in E$。允许权重
$$
 \exp\left(\sum_{i<j}\big[
          u_i^{\mathsf T} L_{ij}u_j+A_{ij}(Z_i Z_j+U_i U_j)\big]
        +\sum_i H_i\cdot u_i\right)
 \prod_i f_i(u_i).
$$
其中 $A_{ij}\ge0$，$L_{ij}$ 为任意实矩阵且 $\|L_{ij}\|_{\rm op}\le A_{ij}$，$H_i$ 为 $E$ 中任意实向量，$f_i$ 为投影单位球上有界连续非负对数凹函数，且配分函数非零。则
$$
 \boxed{\quad
 \|\operatorname{Cov}(u_i,u_j)\|_{\rm op}\le \langle Z_i Z_j\rangle
              \qquad(i,j\text{ 任意}).\quad}                            \tag{6}
$$
尤其适用于普通各向同性铁磁球面，任意实外场全部落在某个余维至少二的子空间。外场无需共线也无需同号。这里的范数对两个格点分别选择单位方向。

$N=3$ 时这就是 (1)。若 $N\ge4$，按[逐点弦定位](annulus/chord.md)作反证。投影到 $E$ 的先验是单位球的均匀体积，因为余下的两个坐标在给定投影后是半径 $\sqrt{1-|u|^2}$ 的均匀圆周。固定两观测 $D=d\cdot u_i,F=e\cdot u_j$，必要时翻转 $e$，使 $\operatorname{Cov}(D,F)>\langle Z_iZ_j\rangle$。当前律下置 $m=\mathbb E D$。逐点对两个取未归一化积分的函数
$$
 (D-m)F-Z_i Z_j\ \pm\ (D-m)
$$
使用 [Kannan–Lovász–Simonovits 定位引理 2.1](https://www.renyi.hu/~miki/KannanLovSimIso.pdf#page=3)。在所处理的投影球内，两函数已乘上完整权重并积分掉该点外的所有变量和本点剩余圆周方向。它们的积分严格正。球外置零，边界赋足够小的非正值满足下半连续，定位后恢复边界真值只会增大积分。得到一条区间和其上的非负仿射函数 $\ell$，配上密度 $\ell^{N-3}$ 仍使两个积分严格正。与球相交并保留原 $f$。按新的归一化律 $\mathbb E'$，有
$$
 \mathbb E'[(D-m)F-Z_iZ_j]>|\mathbb E'D-m|.
$$
由于 $|F|\le1$，使用新均值仍有严格反例，故可以继续处理下一点。

记每条弦上最近原点的直线足点为 $p_i$，单位方向为 $q_i$，置 $r_i=\sqrt{1-|p_i|^2}$，写
$$
 u_i=p_i+r_i q_i T_i,\qquad (Z_i,U_i)=r_i(V_i,W_i).
$$
三分量 $T_i,V_i,W_i$ 在球面上，$T_i$ 先验对 $[-1,1]$ 均匀，区间截断、仿射幂与原有 $f_i$ 的乘积为允许的 $w_i$。纵耦合为 $r_i r_j q_i^{\mathsf T}L_{ij}q_j$，其绝对值不大于横耦合 $r_i r_j A_{ij}$，其余交叉项只形成纵场和常数。协方差转化后带 $r_i r_j(d\cdot q_i)(e\cdot q_j)$，横向二点带 $r_i r_j$。与 (1) 矛盾，故 (6) 成立。

## 平面场的后果

在普通各向同性模型 $N\ge4$ 中，取 $X,Y$ 所在平面包含于 $E$，其余场分量取零。由 (6)，任意实平面场下有
$$
 \operatorname{Cov}(Y_i,X_j)^2+\operatorname{Cov}(Y_i,Y_j)^2
             \le\langle Z_i Z_j\rangle^2 .
$$
因此[逐点力矩](torque.md#局部协方差支配与全角上界)的条件成立，不再需要额外假设。这个结论本身不涉及四分量模型的完整复场无零点性质。

## 共同余维二时的全矩阵上界

在普通各向同性模型中，若外场全部位于 $E$，$\dim E\le N-2$，可将 (6) 写成整个 $N\times N$ 块的精确范数公式
$$
 \|\operatorname{Cov}(s_i,s_j)\|_{\rm op}=K(i,j),
 \qquad K(i,j)=\langle Z_i Z_j\rangle .
$$
事实上未受场子空间上的同时正交对称使交叉块为零，未受场块为 $K(i,j)I$，而 (6) 控制剩余块。于是普通铁磁边矩阵满足 $\|J\|_{2\to2}<N$ 时，由[共同横向的单点迭代](annulus/transverse.md#单点和整图)有
$$
 \left|\operatorname{Cov}\left(\sum_i a_i\cdot s_i,\sum_j b_j\cdot s_j\right)\right|
 \le\sum_{ij}|a_i|\,[(NI-J)^{-1}]_{ij}\,|b_j|.
$$
测试向量无需落在外场所在子空间。上述两式也适用于有符号同轴外场的 XY，只须对受场轴使用[四变量比较](signed.md)。
