# 对复高斯边给定两张相位核

**研究推导，待复核。** 沿用[三轴自旋量](hermitian.md#公式)的 $c_{ij}=2J_{ij}r_i r_j$、$b_i=2h_i r_i$ 及 $\mathcal Z$，允许 $h_i=0$。以下给出不使用有符号行列式的条件核。角响应的局域项恰是[开迹用箭数](../thermal/route.md#真场角与端点)，非局域余项变成一张相位图的流方差减去两张条件独立相位图的核内积。一般不能固定高斯表后要求这一差逐表非正。

## 两张核

写 $p_i=(x_i,y_i)\in\mathbb C^2$，$\|p_i\|=1$，用独立均匀先验。取零对角的厄米矩阵 $G$，严格上三角条目是独立圆对称中心复高斯，$\mathbb E_0|G_{ij}|^2=c_{ij}$。把联合律乘以
$$
         \mathcal Z^{-1}
       \exp\left(x^*Gx+y^*Gy+\sum_i b_i |x_i|^2\right).
$$
记新期望为 $\mathbb E$。高斯积分正好给
$\exp\sum_{i<j}c_{ij}|p_i^*p_j|^2$，所以 $p$ 的边缘是所需自旋量律。给定 $p$ 后 $G_{ij}$ 的均值为 $c_{ij}\overline{p_i^*p_j}$。记
$$
        \mathcal F=(G,(|x_i|)_i),\qquad
        C_x=\mathbb E[xx^*\mid\mathcal F],\qquad
        C_y=\mathbb E[yy^*\mid\mathcal F].
$$
给定 $\mathcal F$，两组相位条件独立，作用分别为 $x^*Gx,y^*Gy$。两者都允许相位挫折。设 $f$ 为任意实表，
$F=\operatorname{diag}(f)$，$A=\mathrm i(GF-FG)$，记
$$
  R(f)=\operatorname{Var}(y^*Ay\mid\mathcal F)
                                  -\operatorname{Tr}(A C_y A C_x).
$$
令 $m_i=\mu T_i$，$K_{ij}=\mu Y_iY_j$，$Y_i=2r_i\operatorname{Re}(\bar x_i y_i)$，则
$$
 \boxed{\qquad
     \sum_{ij} h_i h_j K_{ij}(f_i-f_j)^2
       =\sum_{i<j} J_{ij}(r_jm_i+r_i m_j)(f_i-f_j)^2
                              +\mathbb E R(f).
       \qquad}                                                       \tag{1}
$$
第一项两点求和按有序对，右侧只计无序边。

给定 $G$，记条件期望为 $\mathbb E_G$，并置
$$
   D_x=\sum_{ij}(f_i-f_j)^2 G_{ij}\mathbb E_G(\bar x_i x_j),
       \qquad
   D_y=\sum_{ij}(f_i-f_j)^2 G_{ij}\mathbb E_G(\bar y_i y_j).
$$
只在 $y$ 上逐点作相位转动，给定 $\mathcal F$ 时不改变模长。其角分数 $y^*Ay$ 的条件均值为零，平方均值再按 $G$ 条件平均即为 $D_y$。还有
$\mathbb E[|x^*Ay|^2\mid\mathcal F]=\operatorname{Tr}(A C_y A C_x)$。

在每点以角 $tf_i$ 作
$$
    (x_i,y_i)\mapsto
       (\cos(tf_i)x_i+\mathrm i\sin(tf_i)y_i,\
           \mathrm i\sin(tf_i)x_i+\cos(tf_i)y_i).
$$
只将此转动加在边作用上，关于 $t$ 的一阶导数为 $2\operatorname{Re}(x^*Ay)$，平方均值为 $2\mathbb E_G|x^*Ay|^2$，因两列可分别整体改相位。二阶导数均值为 $-D_x-D_y$。将此转动移到场上，自旋量的角度在球面上为两倍。设 $K_{ij}(G)=\mathbb E_G Y_iY_j$，由共同转动仍有 $\mathbb E_G T_i=\sum_j h_j K_{ij}(G)$。比较对数配分的二阶导数即得
$$
    \sum_{ij}h_i h_j K_{ij}(G)(f_i-f_j)^2
         = \tfrac12(D_x+D_y)-\mathbb E_G|x^*Ay|^2
         = \tfrac12(D_x-D_y)+\mathbb E_G R(f).                     \tag{2}
$$
注意固定 $G$ 后 $K_{ij}(G)$ 没有逐项正号的保证。最后
$$
  \operatorname{Re}\big[\overline{p_i^*p_j}
              (\bar x_i x_j-\bar y_i y_j)\big]
        = |x_i|^2+|x_j|^2-1.
$$
对 $G$ 取条件均值便得 (1)。当 $N>3$ 时先读三轴外的坐标，(1) 逐张半径表成立。

## 固定表反例

用三维最近邻格内的单个正方形 $0,1,2,3$，按环序编号。取 $r_i=1$，只有 $b_0>0$。在固定的实对称 $G$ 中取
$$
       G_{01}=G_{03}=\epsilon,\qquad G_{12}=J,\qquad G_{23}=-J,
               \qquad (f_0,f_1,f_2,f_3)=(0,1,0,-1).
$$
令 $B=\operatorname{diag}(1,-1)$。此时 (2) 左端为零。下面证明对充分大的固定 $J$，所有充分小的 $\epsilon>0$ 给
$$
                       \mathbb E_G R(f)>0 .
$$

视两个复坐标为四个实坐标，$B$ 的实形式为迹零的对称阵。记 $w=p_1+p_3$，$z=p_1-p_3$，$a=|w|$，$l=|z|=\sqrt{4-a^2}$。令 $d(t)$ 为单位三维球面 $S^3$ 在权 $e^{t s^1}$ 下的第一坐标均值。给定 $w,z,p_0$，$p_2$ 的条件均值是 $d(2Jl)z/l$。积分掉 $p_2$ 后，给定 $w,p_0$，$z$ 在垂直于 $w$ 且长度为 $l$ 的球面上均匀，因为积分结果只用到 $l$。故
$$
   \mathbb E_G[\operatorname{Re}(p_2^*B z)\mid w,p_0]
                =-\frac{l d(2Jl)}{3a^2} w^*Bw .
$$
当 $\epsilon=0$，$p_0$ 与 $w$ 独立，$w$ 方向均匀。以 $\mathbb E_*$ 记此时的条件期望，$m=\mathbb E_*p_0^*B p_0>0$。新权相对旧权正比于 $e^{2\epsilon\operatorname{Re}(p_0^*w)}$。由四维球面二阶和四阶矩，
$$
 \begin{aligned}
  \mathbb E_G\operatorname{Re}(p_0^*B w)
       &=\epsilon m\mathbb E_* a^2/2+O(\epsilon^3),\\
  \mathbb E_G\operatorname{Re}(p_2^*B z)
       &=-\epsilon^2m\mathbb E_*[a^2 l d(2Jl)]/18+O(\epsilon^4).
 \end{aligned}
$$
具体地，给定 $p_0,a$，均匀方向下
$\mathbb E[(w^*Bw)(\operatorname{Re}p_0^*w)^2]=a^4 p_0^*B p_0/12$。两式合并，
$$
   D_x-D_y
       =\epsilon^2m\left(\mathbb E_*a^2-
                 \frac J9\mathbb E_*[a^2 l d(2Jl)]\right)+O(\epsilon^4).
$$
当 $J\to\infty$，在 $\epsilon=0$ 的律乘 $a^2$ 后再归一，$l$ 依概率趋于二。事实上指数 $2J\operatorname{Re}(p_2^*z)$ 的单位系数在 $l\le2-\delta$ 上至多 $2-\delta$，而超过 $2-\delta/2$ 的开集在带 $a^2$ 的先验下有正质量。又 $d(t)\to1$，故上式括号在充分大的 $J$ 下严格为负。由 (2) 得证。

固定一组这样的参数后，可由连续性将另外三点场改成充分小的严格正数，并在 $G$ 的开邻域上保留反例。这个开集在正方形的实际高斯混合中有正概率。也可把这个方格嵌入更大有限图，先把其它高斯边系数设为零再取开邻域。

## 实际柱

在[小场选样](angular.md#场和半径)的有限柱中，取 $f$ 在两原端为一、零且中间线性，向外延伸常数。固定中心异常时 (1) 左端对三轴外的记录再平均后至少为 $cD/\log(2n)$，其中 $D$ 为截面积除以两端距离。由[体积平均](shell.md#整柱求和)和 $0\le m_i$，右侧的无序边和平均至多 $C D(\log(2n)/n)^{2\theta}$。于是同一柱上必须有
$$
              \mathbb E R(f)\ge c D/\log(2n)
$$
对充分大尺寸成立，期望包括全部记录。在这个平均里高斯相位和相位核都使用实际倾斜律。方格例子只排除较强的逐表符号，尚无这个格点平均的反向小量界。
