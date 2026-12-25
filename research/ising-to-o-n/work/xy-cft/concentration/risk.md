# 用真实单格预测风险检验矩形余梯度

**条件定理，研究推导待复核。** 取[半圈旋转判据](rotation.md)的精确标度协变 XY 极限、每格两色高斯观测及平滑窗。下文的附加试验不读得分或数据梯度。只对一张单位网格上的线性磁窗作很小的实数扰动，比较**同一格信号**在两个数据子表中的最优均方误差。所需风险的衰减在 XY 仍待证明。

## 试验

在格单位中取各边长度在 $[2K,4K]$ 的矩形 $J$，以几何中心为原点。$K$ 为充分大的二幂。令 $X_i=\Phi(\psi_i)$，$\psi_i$ 为固定单位窗的平移，取
$$
 v(x)=2(e\cdot x)x-|x|^2e,\qquad
 V_i=\Phi(-\operatorname{div}(v\psi_i)+2\Delta(e\cdot x)\psi_i),
              \qquad W_i=K^{-7/2}V_i .
$$
只用该矩形中的同一组 $W_i$。对 $-1\le t\le1$ 进行真实试验
$$
            X_i(t)=X_i+tW_i,\qquad Y_i(t)=X_i(t)+\xi_i ,
$$
$\xi_i$ 是独立的标准实二维高斯，与整场独立。$X_i(t)$ 是**线性扰动**，只在一阶上用到特殊共形速度。移动了的矩形、所处的物理格距和全域报告都不必输入。由单窗 Wick 界，
$$
     \||W|\|_h\le C\sqrt h,\qquad
     \||X_i(t)|\|_h\le C\sqrt h\quad(h\ge2),                          \tag{1}
$$
其中 $|W|^2=\sum_{i\in J}|W_i|^2$。每枚变分窗的系数至多 $C K^2$，全表的附加信号平方均值有统一上界。

当 $i\in I\subset J$ 时记
$$
   m_{I,i}(t)=E[X_i(t)\mid Y(t)|_I],\qquad
   \mathcal R_{I,i}(t)=E|X_i(t)-m_{I,i}(t)|^2 .
$$
对 $I=J$ 和 $T_K$ 在 $J$ 内所用的子矩形，置 $I_i=I\cap\{j:|i-j|_\infty\le K/8\}$。定义
$$
        D_{I,i}=\int_{-1}^1
                     (\mathcal R_{I_i,i}(t)-\mathcal R_{I,i}(t))dt
                  =\int_{-1}^1 E|m_{I,i}(t)-m_{I_i,i}(t)|^2 dt .       \tag{2}
$$
等式来自嵌套投影，故单看两份非随机最优风险即可。

也可先作带符号求和。写 $(T_K S)_J=\sum_I a_J(I)S_I$，定义
$$
        D_i=\int_{-1}^1 E\left|
                  m_{J,i}(t)-\sum_{I\ni i}a_J(I)m_{I,i}(t)
                          \right|^2 dt .                            \tag{3}
$$
每个 $i$ 上 $\sum_{I\ni i}a_J(I)=1$，绝对系数和有界，按 $I_i$ 分组只有 $I_i=J_i$ 一组的系数和非零。因此
$$
                  D_i\le C\left(D_{J,i}
                        +\sum_{I\ni i}|a_J(I)|D_{I,i}\right).        \tag{4}
$$
这让 (2) 的平均估计也可代入下面的结论。

## 梯度恢复

对真实物理格距 $r$ 的局部差 $R_J=S_J-(T_K S)_J$，任意固定 $2\le b<\infty$ 及 $B>0$，有
$$
 \boxed{\quad
  \|\nabla_i R_J\|_b\le C_{b,B}\,r K^{7/2}
       \left[(\log K)^{7/2-1/b} D_i^{1/b}+K^{-B}\right].
 \quad}                                                             \tag{5}
$$
因此只需按 $i$ 取平均的
$$
      \frac1{|J|}\sum_{i\in J} D_i
             =o\left(K^{-13b/2}(\log K)^{1-7b/2}\right)              \tag{6}
$$
一致于这些形状。此时 (4) 的半圈转动估计给 $\|R_J\|_p=o(r K)$ 对 $1\le p<b$。具体地，取 (5) 的平均后用 Jensen 即可，详见[逐级矩形差](rotation.md#每个矩形的余项)。

* 若有[真二阶混合](../mirror/transfer.md)，取 $b=2$，(6) 只需 $o(K^{-13}(\log K)^{-6})$。任一严格超过十三次的幂也够。
* 若只有[有界混合](../smoothing/visible.md)，取 $2<\rho<\min(q+1,3-\Delta)$ 及 $b>\rho/(\rho-2)$。

两种条件分别配合 (6) 都给共形协变，并未要求对扰动后的测量过程再验证混合。

## 固定 Lebesgue 空间中的导数

先把 $m_{I,i}(t)$ 写成全表实数 $y$ 上的函数 $m_{I,i}(t,y)$，只用 $I$ 坐标。用 $p_I(t,y_I)$ 记相应边缘密度。直接微分高斯密度，
$$
      \nabla_{y_i}\log p_I(t,y_I)=m_{I,i}(t,y)-y_i .
$$
记 (3) 绝对值中的有号函数为 $m(t,y)$。由移心和标度律，实际余项满足
$$
         \nabla_i R_J(y)= r K^{7/2}\partial_t m(0,y).                 \tag{7}
$$
对各子矩形也使用 $J$ 的中心没有问题。中心位置的改变仅添平移、旋转和伸缩速度，对每个边缘的真实似然一阶变化均为零。$r$ 是特殊共形速度在格单位的系数。这里 $\partial_t$ 固定 $y$，不能直接对同一组样本 $Y(t)$ 沿路径求导。

令 $p=p_J$，使用 $L^b(dy)$ 中的向量
$$
                    f(t)=p(t,\cdot)^{1/b}m(t,\cdot).
$$
有统一的全阶界
$$
       \|f^{(n)}(t)\|_{L^b(dy)}
                    \le C_b^{n+1}(n!)^2,\qquad |t|\le1 .             \tag{8}
$$
以下给出细节。令 $A_l^I=\partial_t^l p_I/p_I$，$B_l^I=\partial_t^l(p_I m_{I,i})/p_I$。对 $h\ge2$，
$$
     \|A_l^I(Y(t))\|_h\le (C l h)^l,\qquad
     \|B_l^I(Y(t))\|_h\le (C (l+1) h)^{l+1/2}.                      \tag{9}
$$
$l=0$ 时第一式取一。前者是
$|W_I|^l\mathrm{He}_l(\xi_I\cdot W_I/|W_I|)$
的条件期望。给定信号后多项式自变量是标准正态；由 Hermite 显式展开得到其 $L^h$ 范数至多 $(C\sqrt{lh})^l$。再用 (1)。后者多乘 $X_i(t)$，或加上 $l$ 倍的 $W_i$ 乘低一阶报告因子。用 Hölder 即得 (9)。真实数据下每个子表恰有自己的边缘分布。

按形式 Taylor 系数求 $f^{(n)}/n!$，每个子表项先提出 $p^{1/b}$。展开
$$
 \left(1+\sum_{l\ge1} A_l^J u^l/l!\right)^{1/b}
 \frac{\sum_{l\ge0} B_l^I u^l/l!}
      {1+\sum_{l\ge1} A_l^I u^l/l!}.
$$
到总阶 $n$，项数及二项系数至多 $C_b^{n+1}$。每项有一枚 $B_l$，其余是正阶 $A_j$。给各 $A_j$ 用矩阶 $b(n+1)/j$，给 $B_l$ 用 $b(n+1)/(l+1)$，由 (9) 每项范数至多 $(C_b(n+1))^{n+1}$。乘回 $n!$、使用绝对系数和有界即得 (8)。这些计算在每个数据点都是普通光滑函数的导数。以 (8) 对下一阶积分并用 Minkowski，也给出 $L^b$ 中的微分与 Taylor 余项。

## 恢复零点导数的对数损失

取 $n$ 为 $C_{b,B}\log K$ 附近整数，$\delta=c_b/n$。由 (8)，$f$ 在零点的 $n$ 次 Taylor 多项式 $P$ 在 $|t|\le\delta$ 上一致有 $L^b$ 误差至多 $2^{-n}$，只需 $c_b$ 充分小。在 $[-1,1]$ 上正交归一 Legendre 多项式的 $j$ 阶基函数在零点的一次导数至多 $C(j+1)$，由 $P'_j(0)=jP_{j-1}(0)$ 和偶次中央二项系数即得。故对向量值 $P$ 也有
$$
    \|P'(0)\|_b \le C n^{3/2}\delta^{-3/2}
                     \left(\int_{-\delta}^{\delta}\|P(t)\|_b^2dt\right)^{1/2}.
$$
可先作用任一范数至多一的对偶再取上确界。同样处理 $P(0)$，系数只需 $C n^{1/2}\delta^{-1/2}$。

由 (1) 和条件 Jensen，$m(t,Y(t))$ 有统一的次高斯尾。在高度 $C_{b,B}\sqrt{\log K}$ 切开 $b$ 阶积分，得到
$$
 \left(\int_{-1}^1\|f(t)\|_b^2 dt\right)^{1/2}
       \le C_{b,B}(\log K)^{1/2-1/b} D_i^{1/b}+O(K^{-B-5}).
$$
因此 $f'(0)$ 具有 (5) 方括号内的界。回到 $p^{1/b}\partial_t m$ 时还要扣去 $f(0)A_1^J/b$。由 (9)，$A_1^J$ 有统一的指数尾，切在 $C_{b,B}\log K$ 即可。低处只用刚得的 $f(0)$ 界，高处另用 $m$ 的高矩。乘回 (7)，证明 (5)。

若在 (2)、(3) 只取 $|t|\le c_b/(C_{b,B}\log K)$ 上的积分，证明不变。故新表与原表可以任意接近，总信号扰动的平方均值为 $O((\log K)^{-2})$。
