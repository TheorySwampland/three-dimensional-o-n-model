# 沿一条轴排开的振幅窗与随窗数增长的矩阶

**研究推导，待复核。** 对[未来平滑窗](../reconnect/array.md)，若一批窗口在同一坐标上的投影相隔很远，则截断以后，平均值有接近独立情形的浓缩界。窗数可按间距与窗径之比的一个固定正幂增加。证明先将[三方向预测](../../large-charge/pointprediction.md)用于窗口上的 Lipschitz 函数，保留对矩阶的显式依赖。

## 局部函数的预测

采用[振幅生成树](../cascade/tree.md#模型和结论)中的三维最近邻铁磁单位球面，$N=3,4$，沿[偶周期磁化率端点](../../continuity/endpoint.md)的零场极限态 $\mu$。两块各不超过二维，$q_i$ 为第一块平方长度减其零场均值。以 $R$ 为二荷纪录，$1<\rho<3/2$ 固定，
$$
       b_l\lesssim B(l):=b_R(R/l)^\rho\qquad (1\le l\le R).
$$
令 $F$ 为半径 $a$ 的格盒内 $q$ 的实函数，$a\ge1$，减去其 $\mu$ 均值。设只改变第 $i$ 个参数时变化的模至多 $w_i|\Delta q_i|$，$w_i\ge0$，$W=\sum_i w_i$。盒中心在第一轴上距过去整面为 $d$，$C_0 a\le d\le R$，$C_0$ 取充分大的绝对常数，$\mathcal P$ 为该面及更早的全部真自旋。则
$$
        \boxed{\qquad
       \|\mathbb E_\mu[F\mid\mathcal P]\|_p
                     \le C p^{5/2} W B(d),\qquad p\ge2 .
                   \qquad}                                         \tag{1}
$$
不要求 $p$ 固定，常数与 $p$ 无关。坐标轴和方向可以互换。这里使用振幅格条件及真实二荷矩，右侧没有用普通二点代替二荷轴值。

### 未投影的加权和

先记零场核 $K(i,j)=\mu(q_i q_j)$，它非负且至多 $C B(D)^2$，其中 $D=(1\vee |i-j|_\infty)\wedge R$，见[轴值与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)。对任意非负有限权 $v$ 有
$$
      \left\|\sum_i v_i q_i\right\|_p
                     \le C p \left(\sum_{ij} v_i v_j K(i,j)\right)^{1/2}.
                                                                    \tag{2}
$$
确实在[三分量增量](../cascade/tilt.md#有限图的增量)或[四分量增量](../cascade/plane.md#任意有限图的增量界)中取 $t=0$。非对角测试的方差与上式二次型相差只依赖块维数的正因子，由旋转不变性即知。三分量的两个方向由换轴得到。四分量中任一对角差都可选在未指定的三根横轴上，受该页的 $L$ 控制，有限次相加即可。这给双侧小指数矩，有限图先固定权过极限即得 (2)。

对实权 $\omega$ 取全部平移的和 $G=\sum_x\omega_x\tau_x F$。其逐点 Lipschitz 上界为 $|\omega|*w$，由[正关联包络](../cascade/tree.md#用正关联控制任意局部函数)、(2)、平移及三角不等式，
$$
        \|G\|_p\le CpW\left(\sum_{ij}|\omega_i\omega_j|K(i,j)
                                                   \right)^{1/2}.
                                                                    \tag{3}
$$
若 $\omega$ 支在半径 $d$ 的格盒内，核矩阵行和至多 $C d^3 B(d)^2$，因 $2\rho<3$。再有两个中心化函数 $F_1,F_2$ 各具包络 $w^1,w^2$ 时，
$$
                |\mu(F_1 F_2)|\le \sum_{ij} w_i^1 w_j^2 K(i,j).
$$
这是将 $\sum_i w_i^a q_i\pm F_a$ 这两类递增函数分别作同号、异号的正关联，再将同时反号的两式相加。

### 三方向消矩

令过去整面为 $x_1=0$，中心为 $de_1$。使用[三个方向的消矩权 (5)](../../large-charge/pointprediction.md#一个消矩平均)，将该页的距离换为 $d$，消矩阶参数换为 $m$，半径换为 $l\le c_* d$。记乘积权为 $\Omega_l$，并置
$$
             U=\mathbb E_\mu[F\mid\mathcal P],\qquad
             T_l=\mathbb E_\mu\left[\sum_x\Omega_l(x)\tau_x F
                                                    \mid\mathcal P\right].
$$
有 $T_1=U$，由 (3) 及 $\|\Omega_l\|_2\le C(m/l)^{3/2}$，
$$
       \|T_l\|_p\le C p (md/l)^{3/2} W B(d) .
$$
同时有
$$
       \|U-T_l\|_2\le C(C_*l/d)^m W B(d).
$$
具体沿用[面对角反射 (7)](../../large-charge/pointprediction.md#用面对角反射控制误差)，每一次移动都将 $F$ 作为一整个插入。平方中的两个插入位于过去整面的两侧，一份已经反射。对 $v=e_1,e_1+e_2,e_1+e_3$ 中的一条，作相同的中间切面和 $\lfloor d/4\rfloor$ 步正转移。只要 $C_0$ 充分大且 $c_*$ 充分小，移动后的整个支撑仍在对应侧，两个向量各自的反射平方范数中，两份支撑之间的距离均至少为 $c d$。尽管此时局部函数的方向可不同，上面的包络协方差界仍给两个平方范数各至多 $C W^2 B(d)^2$。随后谱参数及消矩系数的估计不变。这里只对有界局部读数作反射，对每个有限支撑的 Lipschitz 函数这已足够。

取 $m=\lceil 4p\rceil$，$c_*$ 足够小。从最大二进半径 $l_0\le c_*d$ 逐次减半，对每个差 $T_l-T_{l/2}$ 用二阶和 $2p$ 阶插值，二阶权为 $1/(p-1)$，得到
$$
            \|T_l-T_{l/2}\|_p\le C p^{5/2}(l/d) W B(d).
$$
连同 $T_{l_0}$ 求和即得 (1)。若 $d$ 有界则 (3) 取点质量即可。

## 间隔开的窗口

设 $A_j=\sum_i p_{ji}q_i/B(a)$，$1\le j\le k$，每份实权支在半径 $a$ 的盒内，总绝对权至多一，高度至多 $C a^{-3}$。假定这些盒的中心沿同一条坐标轴相邻至少相距 $d$，仍取 $C_0a\le d\le R$。固定函数 $\varphi_j$ 满足 Lipschitz 常数至多一及 $|\varphi_j|\le L$，$L>0$，令
$$
          F_j=\varphi_j(A_j)-\mu[\varphi_j(A_j)] .
$$
若 $p\ge2$，$C p^{5/2}(a/d)^\rho\le u/2$，则
$$
     \boxed{\quad
           \mu\left(\left|\sum_{j=1}^k F_j\right|> k u\right)
             \le 2e^{-c k u^2/L^2}
                      +\left(\frac{C p^{5/2}(a/d)^\rho}{u}\right)^p .
                  \quad}                                           \tag{4}
$$
沿该轴排序，在第 $j$ 个中心之前 $\lfloor d/2\rfloor$ 的面给出此前的真自旋，资料记为 $\mathcal P_j$。由 (1)，$\sum_j \mathbb E_\mu[F_j\mid\mathcal P_j]$ 的 $p$ 阶范数至多 $C k p^{5/2}(a/d)^\rho$。其余每个差绝对值至多 $2L$，在下一张面之前已经可测，是鞅差。分别用 Markov 和有界鞅差的指数估计，调整 $C$ 即得 (4)。

例如 $p=k\ge2$，$0<u\le L$ 且 $C k^{5/2}(a/d)^\rho\le u/2$ 时，右侧至多 $C e^{-c k u^2/L^2}$。取 $\varphi_j(x)=(-L)\vee(x\wedge L)$ 时还可对每个位置预先取不同的符号。由 (2) 和权的高度界，$\|A_j\|_p\le Cp$，故当 $L\ge1$ 时每个截断均值的模至多 $C e^{-c L}$。

[开关先验](../cascade/switch.md#两个相反方向的开关)的自旋边缘相对 $\mu$ 有有界二阶密度，故同一事件的概率仍至多 $C e^{-c' k u^2/L^2}$。对每个**预先固定**的窗口表和截断，在报告后验中该事件的概率是有界鞅。用极大不等式，报告中某时刻概率超过 $e^{-c' k u^2/(2L^2)}$ 的机会至多 $C e^{-c' k u^2/(2L^2)}$。这一条没有同时对所有可由报告选择的子表取上确界。
