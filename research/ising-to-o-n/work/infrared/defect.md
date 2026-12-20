# 折叠一个符号后的空间二次型

在[符号角流](sharpness/angle.md)的有限图中取轴 $T,Y$，$T$ 方向场为 $h_i\ge0$，$Y$ 方向无场，其余方向的场不变。不需要柱对称性。下面把该页式 (6) 的三点和重新写为只按两个物理点求和的形式。剩余的非局地系数是一个条件 Ising 模型的二阶导数与两个一阶导数的乘积之差。

## 角坐标

固定 $T,Y$ 以外的坐标，记平面半径为 $R_i$。在平面内取
$$
 T_i=\sigma_i r_i,\qquad r_i=R_i\cos\theta_i,\qquad
 Y_i=R_i\sin\theta_i,\qquad |\theta_i|\le\pi/2 .
$$
在闭区间上等权加两个符号即给圆周先验。给定角度时记
$$
 \mathcal Z(r)=2^{-|V|}\!\sum_\sigma
       \exp\!\left(\sum_{\{i,j\}}J_{ij}r_ir_j\sigma_i\sigma_j+
                               \sum_i h_i r_i\sigma_i\right),
 \quad m_i(r)=\langle\sigma_i\rangle_r,\qquad M_i=r_i m_i .
$$
角密度 $p$ 正比于 $\mathcal Z(r)\exp(\sum J_{ij}Y_iY_j)$。只在本页令 $\partial_i$ 是对 $r_i$ 求导。定义
$$
 \begin{aligned}
 H_i&=p^{-1}\partial_{\theta_i}(p m_i),\\
 B_{ij}&=\mathbf E(M_i M_j),\\
 E_{ij}&=\mathbf E\!\left[Y_iY_j\left(
             m_i m_j\partial_i\partial_j\log\mathcal Z
                       -\partial_i m_j\,\partial_j m_i\right)\right]
                                      \qquad(i\ne j).
 \end{aligned}
$$
$\mathbf E$ 也平均先前固定的坐标。因为 $m_i=0$ 于 $r_i=0$，分部积分没有边界项。令 $J_{ij}=0$ 表示非邻点。则有
$$
 \boxed{\quad
    \mathbf E H_i H_j=-J_{ij}B_{ij}-E_{ij}\quad(i\ne j),\qquad
    \sum_j\mathbf E H_i H_j=h_i\mathbf E M_i .
 \quad}                                                              \tag{1}
$$

确实，对 $i\ne j$ 连续分部两次得到
$$
    \mathbf E H_iH_j
     =\mathbf E\big[(\partial_{\theta_i} m_j)
                             (\partial_{\theta_j}m_i)
                   -m_i m_j\partial_{\theta_i}\partial_{\theta_j}\log p\big].
$$
这里 $\partial_{\theta_i}\partial_{\theta_j}\log p
   =J_{ij}r_ir_j+Y_iY_j\partial_i\partial_j\log\mathcal Z$。另一方面，沿单个自旋的平面转动 $\partial T_i=-Y_i,\ \partial Y_i=T_i$ 对只看折叠角的函数求导，给定角度后即为 $m_i\partial_{\theta_i}$。原指数的相应导数给
$$
       H_i=\sum_j J_{ij}(M_iY_j-Y_iM_j)-h_iY_i .
$$
故 $\sum_i H_i=-\sum_i h_iY_i$。再用 $\mathbf E H_i Y_j=-\delta_{ij}\mathbf E M_i$ 即证第二式。

## 两个符号二点的乘积

记 $G_{ij}(r)=\langle\sigma_i\sigma_j\rangle_r$。给定 $r$ 和 $T,Y$ 外的坐标，另记 $D_{ij}$ 为 $Y$ 符号系统的二点。该系统的耦合为 $J_{ij}|Y_iY_j|$，无场，且与 $T$ 符号独立。在 $E_{ij}$ 中可用 $|Y_iY_j|D_{ij}$ 代替 $Y_iY_j$。

若 $i,j$ 不相邻，$h_i=h_j=0$，普通边的正强度有固定上下界，度数有界，则
$$
 \boxed{\qquad
   [E_{ij}]_+\le C\,\mathbf E
       [M_i M_j\,G_{ij}^2\,|Y_iY_j|D_{ij}].
 \qquad}                                                             \tag{2}
$$
此处还要求两点的其余分量场有界。常数可依赖自旋维数，外部任意远处的场不必有界。

证明时先用非负场 Ising 的两点乘积正关联得 $\partial_i m_j\ge0$。具体地，增加共同鬼点把场写成零场图的键，导数是点积间协方差的非负线性组合。对任意四点也有
$$
 \operatorname{Cov}_r(\sigma_i\sigma_a,\sigma_j\sigma_b)
         \le G_{ij}G_{ab}+G_{ib}G_{aj}.
$$
这两项可直接按两份整数边展开核对。四腿图与无源图放在一起，在重图内重新分配两色，指定奇点集时的分配数在可行时均为同一个数，因为两组可行分配之差为偶边集。两点乘积所对应的事件是每个连通分量含该对的偶数个点。四腿在每簇为偶保证至少有一种两两分组可行，特定分组的事件概率至多为一，分别得到上界和正关联。重合点按标号取奇偶。

对 $C_i=\sum_{a\sim i}J_{ia} r_a\sigma_i\sigma_a$，有
$\partial_i\partial_j\log\mathcal Z=\operatorname{Cov}_r(C_i,C_j)$。由上述四点界和
$$
 G_{ib}\ge \tanh(J_{ia}r_ir_a)G_{ab}\ge c r_i r_a G_{ab}
$$
得 $\partial_i\partial_j\log\mathcal Z\le C G_{ij}^2/(r_i r_j)$。第一步用正关联和单边下界。为免在小半径处除零，可在两点全体绝对坐标中同时把 $|T|,|Y|$ 限制到至少 $1/4$。这样做用于上界时只损失固定倍数。确切地，对原始半径计算出的上式和式中每一项
$$
 m_i m_j |Y_iY_j|D_{ij}\,
            r_a r_b (G_{ij}G_{ab}+G_{ib}G_{aj})
$$
均不超过在两点任意这类新半径下的同式乘常数。因为两种符号系统只改动有界条局部边，且各新的非零 $\tanh$ 系数至少是对应旧值的固定倍数。对单点均值和二点都按含鬼点的奇偶边展开即可逐项比较，分母由有界能量控制。两点同时落在这些区间的条件概率也有一致正下界。先对两点积分，再在限制后的部分使用上述 $G_{ij}^2$ 上界即得 (2)。

### 任意强度端场

对所有不相邻的 $i,j$，允许任意非负 $h_i,h_j$，有
$$
  [E_{ij}]_+\le 2(\deg_{\max}+1)^2\,
       \mathbf E\!\left[
       \frac{m_i m_j}{r_i r_j}\,G_{ij}^2 |Y_iY_j|D_{ij}\right].       \tag{3}
$$
分母为零处按连续延拓理解，有限图固定场强下 $m_i/r_i$ 有界。事实上把鬼点也计入邻点，写 $w_{ia}=J_{ia}r_a$，接鬼点时写 $w_{ig}=h_i$。对两条不同的 Ising 边 $ia,jb$，用 $t=\tanh(r_i w_{ia}),s=\tanh(r_j w_{jb})$ 展开这两条边，略去两个 $\cosh$ 因子后的配分为
$Z_0(1+\alpha t+\beta s+\delta ts)$，其中 $\alpha,\beta,\delta$ 是删去两边后的非负矩。故
$$
 \operatorname{Cov}_r(\sigma_i\sigma_a,\sigma_j\sigma_b)
 =\frac{(1-t^2)(1-s^2)(\delta-\alpha\beta)}
              {(1+\alpha t+\beta s+\delta ts)^2}.
$$
用四点界和增边单调性，将 $\delta-\alpha\beta$ 上界为原图的 $G_{ij}G_{ab}+G_{ib}G_{ja}$。由 $G_{ib}\ge t G_{ab}$ 等，括号至多 $2G_{ij}^2/(ts)$。而 $w_{ia}(1-t^2)/t\le1/r_i$，得到 (3)。这没有按端场截断积分。

## 柱上的后果

令 $f$ 在所有正 $h_i$ 的点为零，写 $j_f=\sum_i f_i H_i$。它恰为[折叠符号后的角流](sharpness/angle.md#折叠和交量)。由 (1)，完整的方差公式为
$$
 \boxed{\quad
 \mathbf E j_f^2=\sum_{\{i,j\}}(f_i-f_j)^2
                      [J_{ij}B_{ij}+E_{ij}].
 \quad}                                                              \tag{4}
$$
和取遍所有无序点对。$E_{ij}$ 对不同点对并无固定的符号要求。

采用[两个不同平面的整体旋转](hodge.md#两个不同平面的整体旋转)选出的同一柱上样本。按[两条过渡的交量](sharpness/angle.md#折叠和交量)，取 $T,U$ 对应两条变化带错开的剖面 $f,g$，单步变化不超过 $C/n$。则
$$
 \sum_{\{i,j\}:\,i\not\sim j}
  \big[(f_i-f_j)^2 E_{ij}^T+(g_i-g_j)^2 E_{ij}^U\big]
                   \ge (2b^2-o(1))\gamma .                           \tag{5}
$$
这里 $E^T,E^U$ 由相应的角坐标定义。事实上两份投影的交量为 $b^2\gamma$，故方差和至少 $2b^2\gamma$。对参与的最近邻边，端场为零且耦合度有界，混合二阶导数有界。因此 (4) 中它们的正贡献至多为
$C n^{-2}\sum_{i\in B}(\langle T_i\rangle+\langle U_i\rangle)$。
此处用到 $m_i\le1$ 且 $\mathbf E m_i\le C\mathbf E M_i$，后一项由 (2) 证明中的单点限制比较得到。按[中段总响应](hodge.md#两个不同平面的整体旋转)这部分是 $o(\gamma)$。同理可在 (5) 的左边删去任意预先固定距离以内的点对。因此只需在这些显著样本上控制远处点对的和。(2)、(3) 允许用 $T$ 符号二点的平方乘另一个无场符号二点来做比较，尚未给出所需的总和上界。

## 只数割边和二边割

在给定半径的符号图上仍将固定正号看作共同鬼点 $g$。一份流是每条边一个非负整数，未归一权为边强各次幂除相应阶乘的乘积，给定奇度点集。记 $\mathbf P_{A,B}$ 表示奇度点集分别为 $A,B$ 的两份独立流合并所得的标号重图律。下文 $i,j$ 不相邻，且 $m_i,m_j>0$。记 $L_i^{(j)}$ 为 $\mathbf P_{\{j,g\},\varnothing}$ 图上接触 $i$ 的割边副本数。记 $C_{ij}$ 为 $\mathbf P_{\varnothing,\varnothing}$ 图上分别接触 $i,j$ 的两支边副本构成二边割的对数。则 (1) 里的非邻项恰为
$$
 \boxed{\quad E_{ij}=
 \mathbf E\left[
  \frac{|Y_iY_j|D_{ij}m_i m_j}{r_ir_j}
    \left(\tfrac12\,\mathbf E_{\varnothing,\varnothing} C_{ij}
       -\mathbf E_{\{j,g\},\varnothing}L_i^{(j)}
          \mathbf E_{\{i,g\},\varnothing}L_j^{(i)}\right)\right].
 \quad}                                                              \tag{6}
$$
内层期望的图由半径决定。它不同于沿一条实际开迹计访问次数。

记 $n_i$ 为一份流在该点的总次数。$r_i\partial_i\log m_j$ 等于两种奇度条件下 $n_i$ 均值之差，$r_i r_j\partial_i\partial_j\log\mathcal Z$ 等于无源图的 $\operatorname{Cov}(n_i,n_j)$。两份合并后将第一份的副本赋值一，第二份赋值负一。给定重图，各可行分配等概率，沿任一圈交换颜色不改条件律。若一支边在圈上，其赋值的平均为零。若是割边，则只有奇度条件为 $\{j,g\}$ 的第一份可使用它。这就得到两个一阶项。

无源图上的协方差等于两份流的 $n_i$ 之差和 $n_j$ 之差的乘积均值的一半。此时合图没有割边。任意两支不同边的赋值乘积均值为零，除非所有圈同时使用或同时避开这两支边。例外条件恰是构成二边割，且此时两支边同色，乘积为一。由 $i,j$ 不相邻便得二阶项。这证明 (6)。

## 缓增距离

令中段剖面的斜率区距两原端均至少 $c n$。取 $K=o(b_n^{1/5})$，$K\to\infty$，这里 $b_n$ 为[齐次场](../ising-ii/prism/uniform.md)中可以任意减慢的增益。则 (5) 左侧可只保留图距离大于 $K$ 的项而保持下界。事实上参与差分的短对只落在斜率区的 $K$ 邻域，场强有界。对非邻点有
$[E_{ij}]_+\le C\mathbf E m_i\le C'\mathbf E M_i$
，由局部导数有界和单点限制比较。每点至多配 $C K^3$ 点，剖面差平方至多 $C K^2/n^2$。将斜率区稍向中段内部收缩，使这个邻域全落在中段内，得到短对总贡献的上界 $C K^5\gamma/b_n$。因此这里只需远距离的二边割扣除两个有源割边项之后的余量。
