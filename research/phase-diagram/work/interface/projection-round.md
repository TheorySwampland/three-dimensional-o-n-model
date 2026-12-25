# 零温的单色冲突至多损失一个对数

**研究推导，待复核。** 这是[两种冲突](quadrant.md)的零温版本，端点振幅允许逐点任取，图和耦合也任意。[四角绕数](vortex.md)所需的对数因子已经足够。关键是先在第一象限的最低能量解上把两套符号问题分别松弛成电网络。随后把松弛解投回圆周。背景解可能有大能量，所以要在投影之前扣去它的能量，投影时只对离单位圆的偏差收费。

## 结论

在任意有限图上取非负边权 $J_{ij}$，每条无向边计一次。令 $S$ 为若干端点，在 $S$ 上给定 $a_i,b_i\ge0$、$a_i^2+b_i^2=1$，另给两组号 $x_i,y_i\in\{-1,1\}$。记
$$
   F(x,y)=\min_{|s_i|=1,\ s_i=(a_i x_i,b_i y_i)\ (i\in S)}
                        \frac12\sum_{ij} J_{ij}|s_i-s_j|^2 ,
       \qquad L(x,y)=F(x,y)-F(+,+).
$$
点数为 $m$。有绝对常数 $C$ 使
$$
    \boxed{\quad
       L(x,y)\le C\log(2+m)\,[L(x,+)+L(+,y)] .
          \quad}                                                    \tag{1}
$$
给外点的一色线性场可作为位于坐标轴上的端点处理。适用于全部内部点均为自由圆周点的情况。这里并没有把内部另有离散符号点的模型换成圆周图。四角例子中点数为边长平方的量级，故对数的级别不能普遍改善。

## 第一象限解

忽略零权边和不接端点的分量。由连续性可以先令全部端点的两坐标均正。取全正端点的最低能量解 $u_i=(a_i,b_i)$，在内部也用这组记号。可以把所有坐标取绝对值而不增能量，故 $u_i$ 在第一象限。内点必沿邻点加权和方向，故两坐标都正。定义
$$
     (Lv)_i=\sum_j J_{ij}(v_i-v_j),\qquad
     V_i=\tfrac12\sum_j J_{ij}|u_i-u_j|^2 .
$$
本节中 $L$ 作用在列向量上表示图 Laplace 算子，与上面的冲突代价按参数区分。内部有 $Lu=Vu$。因而 $q_i=a_i+b_i-1/2$ 满足
$$
               q_i>0,\qquad
               (Lq)_i=V_i(q_i+1/2)\ge\tfrac43 V_i q_i
                       \quad(i\notin S).
$$
对任意端点为零的实表 $z$，将其写成 $q_i(z_i/q_i)$，展开平方，得
$$
   \mathcal E(z):=\sum_{ij}J_{ij}(z_i-z_j)^2
      =\sum_{ij}J_{ij}q_iq_j(z_i/q_i-z_j/q_j)^2+
                        \sum_i\frac{(Lq)_i}{q_i}z_i^2
      \ge \tfrac43\sum_i V_i z_i^2.                                \tag{2}
$$
特别地，对 $S$ 上为零的 $f$，记
$$
      \mathcal E_a(f)=\sum_{ij}J_{ij}a_i a_j(f_i-f_j)^2.
$$
同一等式将 $q$ 换成 $a$ 给出
$$
     \mathcal E_a(f)=\mathcal E(af)-\sum_i V_i a_i^2 f_i^2
         \ \ge\ \tfrac14 \mathcal E(af).
                                                                    \tag{3}
$$
$b$ 满足完全相同的估计。

## 两张独立电网

对任意两张实表 $f,g$，令 $v_i=(a_i f_i,b_i g_i)$，其中 $f,g$ 在端点上分别为给定的 $x,y$。记 $D(f,g)=\mathcal E_a(f)+\mathcal E_b(g)$。前面的平方展开在保留端点项时给出
$$
   \mathcal E(v)-\mathcal E(u)
       =D(f,g)+\sum_{i\notin S}V_i(|v_i|^2-1).                      \tag{4}
$$
对向量的能量取各分量之和。端点项因 $f_i^2=g_i^2=1$ 恰好消去。给定 $x$，在 $F(x,+)$ 的极小解上用 (4)，得到
$$
         \min_{f|_S=x}\mathcal E_a(f)\le2L(x,+).
$$
对 $g$ 同理。以下各取电网的极小表，截断到 $[-1,1]$ 不增能量。记 $D=D(f,g)$，则 $D\le2[L(x,+)+L(+,y)]$，且 $|v_i|\le1$。

设 $A_i=a_i(1-|f_i|),\ B_i=b_i(1-|g_i|)$。因 $1-|f_i|,1-|g_i|$ 在端点为零，用 (2)、(3) 得
$$
  \mathcal E(A)+\mathcal E(B)+\sum_i V_i(A_i^2+B_i^2)\le C D.
$$
令 $d_i=1-|v_i|^2=A_i(2a_i-A_i)+B_i(2b_i-B_i)$。对相邻点，用
$$
 |A_i a_i-A_j a_j|\le|A_i-A_j|+A_j |a_i-a_j|
$$
及 $B$ 的对应估计，有
$$
     \mathcal E(d)+\sum_i V_i d_i^2\le C D .
$$
另一方面 $|a_i f_i-a_j f_j|\le |a_i-a_j|+\min(a_i,a_j)|f_i-f_j|$。故
$$
           \sum_{ij}J_{ij}(d_i^2+d_j^2)|v_i-v_j|^2\le C D.         \tag{5}
$$

## 投回圆周

在半径 $1/2$ 的圆盘内均匀取 $z$，排除距某一 $v_i$ 不足 $1/(4\sqrt m)$ 的位置。排除的面积份额至多 $1/4$，故对任一点
$$
                \mathbb E |v_i-z|^{-2}\le C\log(2+m).
$$
写 $e_i=(v_i-z)/|v_i-z|$，从 $z$ 经过 $v_i$ 的射线交单位圆于 $s_i=v_i+r_i e_i$。端点不变。由 $|s_i|=1$，
$$
      r_i=\frac{d_i}{\sqrt{1-|z|^2+(z\cdot e_i)^2}+v_i\cdot e_i}.
$$
分母至少为 $1-|z|\ge1/2$，因为 $v_i\cdot e_i\ge z\cdot e_i$。置 $w_i=s_i-v_i$，由此式有
$$
   |w_i-w_j|\le C|d_i-d_j|+
               C d_j |v_i-v_j|(1+|v_i-z|^{-1}).
$$
这里用了 $|e_i-e_j|\le 2|v_i-v_j|/|v_i-z|$。由 (5) 和 $\mathcal E(d)$ 的界，得到
$$
                       \mathbb E\mathcal E(w)\le C D\log(2+m).
$$
把 $s$ 的两坐标分别除以 $a,b$ 后，写成 $f',g'$。用 (4) 及 $w|_S=0$，再用 (3) 中的等式，
$$
 \begin{aligned}
    2 L(x,y)&\le D(f',g')
      \le 2 D+2D(f'-f,g'-g)\\
      &=2D+2\mathcal E(w)-2\sum_i V_i|w_i|^2 .
 \end{aligned}
$$
取期望即得 (1)。

有限温度的 $-\log Z$ 还包括熵。这里按射线作的逐点投影不保持自旋先验，不能直接作有限温度的换元。如果[选中环带](surface-power.md#可以同时使用幂次多个环带)中的[内侧配分](inside.md#两侧配分)能得到类似的对数级比较，则由 $R\ge n^{1/4}$，内侧点数至多 $C nR^2\le C R^6$，对数可以由该处的严格幂次节省吸收。仍需处理符号点与真实配分。
