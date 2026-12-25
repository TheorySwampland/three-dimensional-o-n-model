# 每点一位的屏蔽检验

三维最近邻零场 XY，取 $\beta_\chi$ 自由态的任一磁场收敛列。全程只看一套二值格点律
$$
        R_x=\begin{cases}
         \operatorname{sgn}s_x^1,&x_1+x_2+x_3\text{ 为偶数},\\
         \operatorname{sgn}s_x^2,&x_1+x_2+x_3\text{ 为奇数}.
        \end{cases}                                                   \tag{1}
$$
也可在每点独立地以同一概率 $0\le\epsilon\le10^{-10}$ 用公平符号覆盖，仍记 $R$。不用尺度律、无噪分离密度的矩界或正边界单臂。以下为研究推导，待复核。有限资料的屏蔽估计本身仍缺。

## 二值磁窗

记 $a=1/L$，$G(x)=\mathbb E(s_0\cdot s_x)$，$X_L=\sum_{|x|_\infty\le L}G(x)$，磁场单位 $b\asymp\sqrt{X_L/L^3}$。取整数 $l\ge2$，$l^3=o(X_L)$。按边长 $l$ 的立方格分块，每格 $D$ 各取一个预定偶点 $x_{D,1}$ 和奇点 $x_{D,2}$。对光滑紧支向量窗 $f$，用
$$
    \widehat F_a(f)=
        \frac{\pi l^3}{4(1-\epsilon)bL^3}
             \sum_D\sum_{k=1,2} f_k(x_{D,k}/L)R_{x_{D,k}} .
$$
它与普通自旋磁窗 $F_a(f)$ 的平方均值误差满足
$$
  \mathbb E|\widehat F_a(f)-F_a(f)|^2
     \le C_f\left(\frac{l^3+l^2\log(2L/l)+\log(2L)}{X_L}
                                  +\frac{l^2}{L^2}\right)=o(1).       \tag{2}
$$
特别地，$l=\lfloor L^{4/9}\rfloor$ 时每个有界区域只读 $O(L^{5/3})$ 位。

事实上，[逐胞取样 (1)](../exit/sample.md)已处理把真坐标每格各取一次的误差。对同色两点，$\pi\operatorname{sgn}(\cos\theta)/4-\cos\theta$ 的 Fourier 展开只有三次及以上的奇谐波，系数平方可和。记 $g_n(x)=\mathbb E\cos(n(\theta_0-\theta_x))$，则
$$
                     0\le g_n(x)\le G(x)^n,\qquad n\ge1 .
$$
从有限自由图出发，把两点固定后，对剩余图用[相对角零点分解 (3)](../../lee/phase/angle.md#相对转角的零点)。每个因子的 Laurent 系数为 $(p/2,1-p,p/2)$，$0<p\le1/2$，故非负对数凹且无内零点。卷积保持此性质，因为相应 Toeplitz 矩阵的二阶子式非负，乘积用 Cauchy–Binet。若两点有直接边，其指数可用 $(1+J\cos\theta/m)^m$ 取极限。于是以零阶归一后的系数 $g_n$ 满足上述界，取自由极限即可。

由全局转角对称，不同阶正交。因此在两个不同点，二值替换的误差协方差绝对值至多 $C G(x-y)^3$，独立误报只在对角多付常数。用[二点上界](../../infrared/scale.md) $G(z)\le C/(1+|z|)$，相距 $k\ge4$ 个小格的费用为 $C(kl)^{-3}$，其余项有界。故代入磁窗后费用至多 $C_f(l^3+\log(2L))/X_L$。这给出 (2)。

## 符号带

取 $0<r<r_X<u<v<r_Y<R$。$A,B$ 是 $Q_r$ 内及 $Q_R$ 外的所有真自旋。以 $r_X,r_Y$ 为中心半径，在各自缓冲区内各放一条厚 $w=\lceil C_0\log L\rceil$ 个格步的立方壳，读这两条壳的**全部符号** (1)，按任意预定顺序记为两表 $X=(X_i)_{i\le m}$ 和 $Y=(Y_j)_{j\le n}$。在 $H=Q_v\setminus\overline Q_u$ 中给出任意只依本侧自旋及独立随机数的资料 $U$。以 $d(A,B\mid U)$ 表示给定 $U$ 的平均条件总变差，则
$$
      d(A,B\mid U)\le d(X,Y\mid U)+C L^2 (0.996)^{w-2}.                \tag{3}
$$
取 $C_0$ 足够大可使误差小于任意预给负幂。

**证明。** 对固定的一条带和一份确定符号，记其内外邻层真角分别为 $z,z'$，带内配分为 $K(z,z')$。用[交错半圆报告的条件协方差 (6)](../../embedding/association/bit.md#从单边估计到任意边界)。该估计适用于此处，因为 $\beta_\chi$ 的全对齐磁化为零，参见[磁化起点](../../continuity/onset.md#定理)。对 $z$ 与另一份 $\widetilde z$ 的边界场线性插值，对 $z'$ 与 $\widetilde z'$ 也作插值。两条插值内局部场界不变。对数配分的混合导数是两个边界作用差的协方差，内沿各点贡献有界，外沿离它至少 $w-2$ 步。引用式中对每个内沿点的矩阵尾行和不超过 $\sum_{k\ge w-2}(6\cdot0.166)^k$，故
$$
   \left|\log\frac{K(z,z')K(\widetilde z,\widetilde z')}
                        {K(z,\widetilde z')K(\widetilde z,z')}\right|
                    \le C L^2(0.996)^{w-2}.                         \tag{4}
$$
这里用到了所引半圆报告估计中的有限区间算术结论。若取外部无限，仍只需对有限带作插值。交比上界在两侧任意独立重加权及投影后保留，因而给定本条符号带以后，内外两侧的联合概率相对条件边缘乘积的总变差至多为 (4) 右端乘常数。$U$ 完整位于该带的一侧，故此结论适用于给定 $U$ 的两条带各自。

依次在 $X$ 处把 $A$ 改按 $\mathcal L(A\mid U,X)$ 重抽，在 $Y$ 处把 $B$ 改按 $\mathcal L(B\mid U,Y)$ 重抽，每步按 (4) 只损失所述小量。所得联合律是给定 $U$ 的两表经各自局部通道投影，且保留了 $A,B$ 的条件边缘，故得 (3)。

## 两张二值表的精确判据

在 $H$ 内取光滑磁窗的稠密可数族及一列递增的有限区间分箱，阈值在磁极限无原子，最终生成全部窗的 Borel 事件域。取前 $h$ 组读数及分箱，**用 (2) 的二值窗**形成 $U=U_{a,h}$。以下条件等价。

* [有限资料屏蔽 (F)](../exit/collar.md#固定的有限资料)。
* 对所有上述半径组，在先送 $a\downarrow0$ 再送 $h\to\infty$ 的次序下，$d(X,Y\mid U_{a,h})\to0$。
* 在相同次序和几何下，以下 $V$ 在概率中趋零。给定 $U,X_{<i},Y_{<j}$ 取条件协方差及均值
  $$
       C_{ij}=\operatorname{Cov}(X_i,Y_j\mid U,X_{<i},Y_{<j}),\qquad
       q_{ij}=\mathbb E[Y_j\mid U,X_{<i},Y_{<j}],
  $$
  并令
  $$
       \boxed{\quad V=\sum_i
       \left(\sum_j C_{ij}\frac{Y_j-q_{ij}}{1-q_{ij}^2}\right)^2 .\quad} \tag{5}
  $$

还有一个无符号充分条件，只需
$$
                     W=\sum_{i,j} C_{ij}^2\longrightarrow0
                       \quad\text{于概率}.                          \tag{6}
$$
每张表有 $O(L^2\log L)$ 位。检验 (5)、(6) 都只对二值律取前段条件，不再固定连续角。若有[二点幂上界](../pressure/mirror.md)，则按[双缓冲](../exit/buffer.md)这些等价条件也等价于有号高斯屏蔽 (S)。

**证明。** 对固定 $h$，(2) 及阈值条件使 $U_{a,h}$ 与原始磁窗分箱在同一份样本上以趋一概率相同。条件总变差只会改变至多常数乘误判概率，由[双缓冲的条件核比较](../exit/buffer.md#先重抽两端)可见。若有 (F)，将真内端放大到包括 $X$，真外端向内移动到包括 $Y$，仍与 $H$ 各留正距。由[有限分箱的双缓冲结论](../exit/buffer.md#不加二点幂界的读数)，两真端的平均条件总变差按所述次序趋零，投到两表后也成立。反之由 (3) 再将二值窗换回原窗，就得到 (F)。

任一尚未读点的二值概率均在某一固定 $[c,1-c]$ 内。因为给定其余自旋后本点的角密度有统一正下界，$U$ 又不涉及两条带。令 $p_{ij}=\mathbb E[X_i\mid U,X_{<i},Y_{<j}]$。二值回归精确给出
$$
          p_{i,j+1}-p_{ij}=C_{ij}\frac{Y_j-q_{ij}}{1-q_{ij}^2}.
$$
故 (5) 就是 $\sum_i(p_{i,n+1}-p_{i1})^2$。给定 $U,Y$ 后逐位读 $X$，与只给定 $U$ 的预测作比较。每步相对熵与均值差平方等价，似然比跳幅有界。按[有界跳跃停时](letter.md#跳跃的截断)有
$$
         c'\mathbb E[1\wedge V]\le d(X,Y\mid U)
                           \le C'\sqrt{\mathbb E[1\wedge V]}.
$$
再将[两表双向停时](pair.md#两个单向揭露过程)中的 Haar 参考改为两点均匀概率。联合律的条件密度与边缘乘积密度之差恰为 $C_{ij}xy$，二范数为 $|C_{ij}|$。因此对充分小 $\delta>0$ 有
$$
           \mathbb E[1\wedge V]\le\Pr(W>\delta)+C\delta .
$$
这给 (6) 的充分性。未使用两种颜色在任意先前读数下的正关联。
