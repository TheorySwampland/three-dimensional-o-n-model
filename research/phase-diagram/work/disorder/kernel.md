# 有序态给出平稳的左右零向量

研究推导，待复核。取立方格最近邻零场模型，任意 $N\ge3$、$\beta>0$，用[零场方阵](resonance.md)的单点标签版本，$\lambda=1$。以下将整个 $X$ 保留，包括它的普通边列。每点 $i$ 的内三轴半径为 $b_i$，行上的权 $D_i=b_i$。普通边以格轴正向端点作标号，每列指定首点。设
$$
      \kappa=\frac1{2(1+6\beta)},\qquad
      T_a=\begin{cases}
           \kappa,&a\text{ 是普通边标签},\\
           b_i(1-\kappa\sum_{j\sim i}\beta b_j),
                                &a\text{ 是单点标签 }i.
                \end{cases}
$$
同一标签的各份取同样的权。$T_a>0$ 几乎处处。

## 陈述

沿偶周期立方图取任意零场矩阵环境的局部极限 $\pi$。环境记录 $X$、行列数和半径。假定 $m=m_*(\beta)>0$。每个整数 $j\ge1$ 都有一个平移不变联合律，满足下列性质。

* 其环境边缘 $\widetilde\pi$ 满足
  $$
                \widetilde\pi\le C_N j^{N/2-1}\pi .
  $$
* 给出两个 $j$ 列的矩阵场 $U,W$。$U$ 在普通点的行上，$W$ 在普通边与单点标签的各列上，均用原矩阵的数域。几乎处处有
  $$
                  X^* D^{-1/2}U=0,\qquad
                  X T^{-1/2}W=0.                                  \tag{1}
  $$
  等式逐行逐列读取，只涉及有限项。
* 令 $U_i$ 是点 $i$ 的整块，$W_i$ 包含单点标签及首点为 $i$ 的三类普通边。以 $Q_l$ 为半径 $l$ 的格点立方盒，则
  $$
  \boxed{\quad
    \mathbb E \left\|
       \frac1{|Q_l|}\sum_{i\in Q_l} U_i^* U_i-I_j
              \right\|_{\rm HS}^2+
    \mathbb E \left\|
       \frac1{|Q_l|}\sum_{i\in Q_l} W_i^* W_i-I_j
              \right\|_{\rm HS}^2
               \le\frac{C_{\beta,N,m,j}}{l},\qquad l\ge1 .
       \quad}                                                       \tag{2}
  $$
  两个场每格都有有限四阶矩。由 (2) 在二进 $l$ 上求和，每一侧所得的 $j$ 条解几乎必线性无关。

零场矩阵环境可在指定局部极限后再选联合律。这里不要求 $\pi$ 遍历，也没有断言各个 $j$ 所用的边缘相同。所给解有非零空间平均平方范数，并非 $\ell^2$ 特征向量。

## 把全部列都用于源

记各标签列为 $v_a$，相应的强度为 $c_a$，即普通边 $c_{ij}=\beta b_i b_j$，单点标签 $c_i=1$。如此选 $T$ 给出逐点等式
$$
              \sum_a c_a T_a v_{a,i}=b_i .                         \tag{3}
$$
此处对标签求和，尚未按实际重数复制。给定半径，令
$$
            Y=T^{1/2}X^{-1}D^{1/2}.
$$
这次是全方阵。记 $\lambda_l$ 为 $Y^*Y$ 的本征值，降序按零补全。则[任意阶矩 (3)](singular.md#两个任意阶的矩)的第一行完全不变，第二行把 $V^c$ 换成 $(C_\beta V)^c$ 即可。确实每次删去一列现在压缩的是 $M(v_a)$，按标签加权求和正好压缩 $b$，由 (3)。公共列的标量费用由 $\sum_a c_a T_a^2\le C_\beta V$ 控制。于是同文[有序时的下界 (1)](singular.md#结论)对这些 $\lambda_l$ 原样成立，因为第二矩中公共列的项都在固定阶极限下消失。

给实点表 $f$ 引入边及单点表 $\widetilde f$，
$$
   \widetilde f_{ij}=(f_i+f_j)/2,\qquad
   \widetilde f_i=\frac{f_i-\kappa\sum_{j\sim i}
                                    \beta b_j\widetilde f_{ij}}
                        {1-\kappa\sum_{j\sim i}\beta b_j}.
$$
于是 (3) 左边各项乘 $\widetilde f_a$ 后右边恰为 $b_i f_i$。还有
$\sum_a c_a T_a^2\widetilde f_a^2\le C_\beta\|f\|_2^2$。因此以 $F,\widetilde F$ 分别为 $f,\widetilde f$ 的重复对角阵，有
$$
   \mathbb E\left[\|Y F Y^*\|_{\rm HS}^2+
                         \|Y^*\widetilde F Y\|_{\rm HS}^2\right]
                \le C_\beta V^2
                            (\langle |z(f)|^2\rangle+\|f\|_2^2).
                                                                    \tag{4}
$$
证明用[有符号表 (4)](extended.md#允许变号的逆阵二次型)及二阶主子式公式。对边端的有符号测试，可给定全部半径后计算。若在该证明中需要恢复满支撑，就把每个标签列改为 $v_a+\epsilon\mathbf1$，只在近似中这样做。此时对给定半径用实际的 $\widetilde f$，待 $\epsilon\downarrow0$ 后正由 (3) 恢复 $f$。最后还原半径平均。没有将依赖半径的测试当作独立测试。

对 (4) 中的两份迹另有[小块界](extended.md#两个压缩)所需的估计。对一个点 $i$，取右侧单点 $f=e_i$，则
$\mathbb E(\sum_{a}\|Y_{ai}\|_{\rm HS}^2)^2\le C_\beta V^2$，这里 $Y_{ai}$ 同时包含所有相应行列。对左侧固定一个标签 $a$，改用指示该标签的非负列测试。删去一列后的贡献在内轴单位方向上用 $c_a T_a v_a$，此表的一次和有统一上界。故[两行逆元](resonance.md#两行逆元)的异列项至多 $C_\beta V^2$，同列项也至多 $C_\beta V^2$，得
$$
        \mathbb E\left(\sum_i\|Y_{ai}\|_{\rm HS}^2\right)^2
                              \le C_\beta V^2 .                     \tag{5}
$$

## 选取和极限

固定 $j$。在事件 $\lambda_j\ge a V^2$ 上工作，其中 $a=c_N m^2/j^2$ 取上述下界允许的值，事件概率在充分大体积上至少 $c'_N j^{1-N/2}$。取 $Y$ 的前 $j$ 对右、左单位奇异向量，各乘 $\sqrt V$ 得 $U,W$，再作全图的共同均匀平移。记对应奇异值组成的正对角阵为 $S$。有
$$
          X^* D^{-1/2} U=T^{1/2}W S^{-1},\qquad
          X T^{-1/2} W=D^{1/2}U S^{-1} .
$$
两式由 $YU=WS,\ Y^*W=US$ 直接得到。

说明可取局部极限。环境的每个固定窗紧，原因如下。

* 在未给定事件时，重数的边缘由[关联矩阵 (1)](../inequality/incidence.md#每条边给一列)可先抽原物理自旋，再抽独立 Poisson 数。普通边均值 $c_{ij}(1+u_i\cdot u_j)$，单点均值 $1/2$。这里只用重数的边缘，不需要在矩阵给定后作这一步。每点的行数至多为所有接触该点的重数之和，否则无法满秩。
* 给定重数及行数，行列式平方在任一列上是四次齐次的，故标准高斯的径向律只多四个实自由度。每个固定标签上的列及局部矩阵元因而紧。内轴半径在零附近的概率由单点有限能量按 $C l^3$ 控制，即 $\Pr(b_i<l)\le C l^3$，$0<l<1$。
* 加上事件后以上概率代价只乘其倒数。由 (5) 和其右侧版本，每点两块奇异向量的四阶矩仍统一有界，证明同[式 (3)](extended.md#结论)。

因此在给定环境子列上，可对两场与环境再取联合子列。右端因 $\|S^{-1}\|\le1/(\sqrt a V)$ 逐点依概率趋零，左端只读固定窗且极限半径几乎必非零，得到 (1)。选样前后环境概率的支配关系在所有固定窗中保持，故得联合律的边缘上界。每点二阶矩的一致可积和体积上的正交性还给出 $\mathbb E U_i^*U_i=\mathbb E W_i^*W_i=I_j$。

## 空间平均误差

固定 $l\ge1$，在远大于 $l$ 的环面上置 $f=\mathbf1_{Q_l}/|Q_l|-\mathbf1/V$。由[周期红外界](../../../ising-to-o-n/work/continuity/periodic.md)，
$$
                      \langle |z(f)|^2\rangle\le C_\beta/l .
$$
事实上低频 $|k|\le1/l$ 直接对 $C/|k|^2$ 求和，高频以上界 $C l^2$ 乘盒平均表的平方和。由 (4)，对所取事件上用 $\sqrt V$ 归一的方向有
$$
  \mathbb E\left[
        \|U^* F U\|_{\rm HS}^2+
        \|W^*\widetilde F W\|_{\rm HS}^2
                  \ \middle|\ \lambda_j\ge a V^2\right]
                             \le C_{\beta,N,m,j}/l .
$$
这里用了事件概率下界，且 (4) 中每份压缩在奇异值分解中至少得到 $a^2 V^4$ 的系数，再按两侧各乘 $\sqrt V$ 换算。$\widetilde f$ 和按首点直接读取 $f$ 的差只在 $O(l^2)$ 个边界位置出现，每处模至多 $C/l^3$。由局部四阶矩和三角不等式，这项误差的 $L^2$ 范数至多 $C_{\beta,N,m,j}/l$。去掉 $\widetilde f$ 的改动后，两个压缩正是 (2) 的两个误差矩阵。对局部极限用 Fatou，即得 (2)。
