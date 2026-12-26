# 三色反对称矩阵与真实报告的无迹三阶检验

**研究推导，待复核。** [无迹对称投影的共同核](killing.md)在三阶含有一份向量及一份全反对称张量。在真实全轴报告的均方下，两者都可以用低一阶的反对称部分控制。三分量时，所得常数还允许从零积分。对去掉初图线性投影的带外窗，只用同一真实报告的一对无迹对称三阶分量。

## 任意联合律

固定整数 $N\ge3$，$U$ 取 $N$ 个实分量，$q=(q_i)$ 为有限批各有 $N$ 个分量的输入，联合有界。取全色常速报告，给定时刻 $s>0$ 的充分统计量为
$$
                  h=s q+\sqrt s\,Z ,
$$
其中 $Z$ 是独立标准高斯。给定 $h$ 作后验，即以 $\exp(h\cdot q-s|q|^2/2)$ 倾斜归一。记
$$
      u=\mathbb E_s U,\quad
      T_l=D_h^l u=\operatorname{cum}_s(U,q,\ldots,q),\quad
      K=\operatorname{Cov}_s(q,q).
$$
$T_l$ 含 $l$ 份 $q$，$P_1$ 和 $B_1$ 分别对输出和第一枚输入的内部指标作无迹对称投影、反对称投影。范数取有序位置和内部指标的平方和开根。令
$$
                    b_N=\max\left(N-2,\frac{3N-2}{2(N-1)}\right).
$$
则任意整数 $l\ge2$ 及任意 $\gamma>b_N$ 都有
$$
 \boxed{\quad
  \mathbb E |T_l|^2
       \le \frac{\gamma}{s}\mathbb E|B_1 T_{l-1}|^2+
                         C_{N,\gamma}\mathbb E |P_1 T_l|^2 .
       \quad}                                                       \tag{1}
$$
期望对真实报告律取。可先给定先前的任意资料，冻结输出的选择及输入位置权，再独立读一次新报告。这里不要求后验另留空轴，或要求 $U$ 为非负磁窗。

### 散度

若 $F(h)$ 是取值于报告空间的光滑向量场，导数有界且自身有界，有
$$
 \begin{aligned}
   s^{-1}\mathbb E |F|^2+\mathbb E\operatorname{tr}((D F)^2)
     &=\mathbb E\langle F,K F\rangle\\
     &\quad+\mathbb E\big[\operatorname{div}F+
                           F\cdot(\mathbb E_s q-h/s)\big]^2\ge0 .
 \end{aligned}                                                       \tag{2}
$$
右边末项是括号平方的期望。确实给定 $q$，展开
$\mathbb E_Z (s^{-1/2}F\cdot Z-\operatorname{div}_h F)^2$，两次高斯分部积分即得左边，导数取 $h$。再给定 $h$ 分解条件方差即得右边。因为常向量不影响迹项，若只用最右边的非负性，也可在给定 $q$ 时先从 $F$ 减去 $\mathbb E_Z F$。

### 三色取法

先写 $l=2$，$C_i=D_{h_i}u$，$B_i=(C_i-C_i^\top)/2$。对每个 $a<b<c$ 取一个向量场
$$
             F_i^{abc}=e_a(B_i)_{bc}
                          +e_b(B_i)_{ca}+e_c(B_i)_{ab}.
$$
各项的平方和为 $(N-2)|B_1 T_1|^2/2$。这里 $B_i$ 是一个位置的矩阵，$B_1 T_1$ 表对全部位置取第一枚输入的反对称投影。计算 $\operatorname{tr}((D F^{abc})^2)$ 时可在行、列都只留这三种颜色，因其它行恒为零。以 $D_*F^{abc}$ 表这个限制。

固定两个位置 $i,j$，写 $T_{p r d}=(T_2)_{p,ir,jd}$。在[共同核 (1)](killing.md#有限维的共同核)上有
$$
      T_{p r d}=\delta_{pr}v_{ij,d}+\delta_{pd}v_{ij,r}
                          -\delta_{rd}v_{ij,p}+A_{ij,prd} ,
$$
其中 $A_{ij}$ 为内部指标的三形式。两枚输入可共同交换，故 $v_{ij}=v_{ji}$，$A_{ij}=-A_{ji}$。此时 $D_*F^{abc}$ 的 $(i,j)$ 块为
$$
     A_{ij,abc} I_3+
     \begin{pmatrix}
         0&v_{ij,c}&-v_{ij,b}\\
         -v_{ij,c}&0&v_{ij,a}\\
         v_{ij,b}&-v_{ij,a}&0
     \end{pmatrix}.
$$
因此 $D_*F^{abc}$ 在位置与颜色联合指标上反对称。对三色求和得
$$
 \begin{aligned}
  -\sum_{a<b<c}\operatorname{tr}((D F^{abc})^2)
       &=(N-1)(N-2)|v|^2+\tfrac12 |A|^2,\\
                      |T_2|^2&=(3N-2)|v|^2+|A|^2 .
 \end{aligned}                                                       \tag{3}
$$
这里 $|A|^2$ 包括全部有序的内部指标和位置。$\tfrac12$ 来自每组三个不同颜色贡献三个对角元，而有序三形式范数计六次。

对一般 $T_2$ 逐位置对正交投影到该共同核，核的投影保持输入交换对称。由[共同核 (2)](killing.md#有限维的共同核)，余项平方至多 $C_N |P_1 T_2|^2$，已用交换对称性求和。$T_2\mapsto(D_* F^{abc})_{a<b<c}$ 是范数只依赖 $N$ 的线性映射。故对任意 $\epsilon>0$，由 (3) 及交叉项的平方估计有
$$
 -\sum_{a<b<c}\operatorname{tr}((D F^{abc})^2)
        \ge\left(\frac{N-2}{2b_N}-\epsilon\right)|T_2|^2
                               -C_{N,\epsilon}|P_1 T_2|^2 .
$$
用 (2) 并取 $\epsilon$ 充分小即得 (1)。对 $l>2$ 先固定其余 $l-2$ 个位置与颜色，对 $D_h^{l-2}u$ 的每个相应输出应用同样的向量场计算，再求和即可。此时 (2) 始终使用原来的后验 $K$。

## 从零积分

令 $\Pi_d$ 是初图二次均值下向输入 $q$ 的次数至多 $d$ 的多项式投影，逐输出取。不要求投影的表示系数唯一。假设 $\Pi_d U=0$，且 $d>b_N$。任取 $b_N<\gamma<d$，则
$$
 \boxed{\quad
      \mathbb E|u_t|^2
           \le C_{N,\gamma} t^{1+\gamma}\int_0^t
                         s^{-\gamma}\mathbb E|P_1 T_2(s)|^2\,ds .
       \quad}                                                       \tag{4}
$$
这里用 $u_s=u(s,h_s)$ 的真实全轴常速过程，$h_s=sq+W_s$。

确实 $L(s)=\mathbb E|T_1(s)|^2$ 满足
$$
 \begin{aligned}
 L'(s)&=\mathbb E|T_2(s)|^2
                      -2\mathbb E\operatorname{tr}(T_1 K T_1^\top)
       \le \frac{\gamma}{s} L(s)+C_{N,\gamma}\mathbb E|P_1 T_2(s)|^2,\\
 \mathbb E|u_t|^2&=\int_0^t L(s)\,ds .
 \end{aligned}
$$
两式都是[条件累积量的漂移](../overlap/filter.md#三阶漂移中的抵消)和 (1) 的直接结果。固定有限图时，$L(s)=O(s^d)$，$\mathbb E|T_2(s)|^2=O(s^{d-1})$。为见此点，令 $r=\sqrt s$，在 $h=r z$ 下展开
$$
     u(r^2,r z)
          =\frac{\mathbb E [U e^{r z\cdot q-r^2|q|^2/2}]}
                 {\mathbb E e^{r z\cdot q-r^2|q|^2/2}} .
$$
分子的前 $d+1$ 项因正交性为零，各 $z$ 导数仍然如此。对 $z$ 微分一次、两次后分别除以 $r,r^2$。在 $0\le r\le1$ 时固定阶余项由有限图常数乘 $e^{C(1+|z|)}$ 控制，真实 $z=Z+r q$ 可积到任何固定幂。这给上述阶数。故 $s^{-\gamma} L(s)$ 在零端为零，乘积分因子后积分即得 (4)。

## 临界薄带

取[带外窗](../overlap/outside.md#结论)的三维最近邻单位球面、固定有限 $N\ge3$、偶周期磁化率端点的周期极限态、W、宽二荷纪录和至少两种磁质量。取该文 $r=1$ 的 $S,t$，把预定窗换成全部颜色组成的向量 $U$。 由[末预测正底](../overlap/outside.md#真预测的方差)及[薄带线性投影](strip.md#结论)有
$$
         \liminf_R\|\mathbb E_t U\|_2>0,\qquad
                       \|\Pi_1 U\|_2=o(1).
$$
后一式的带外窗在截断前与整个真面线性正交，[初始回归](../overlap/startup.md#初始回归)的整带估计也适用于这里的观测子集。

取最小的偶整数 $d>b_N$，令 $U^\perp=U-\Pi_d U$。则对固定 $b_N<\gamma<d$，存在 $c>0$，使充分大 $R$ 时
$$
 \boxed{\quad
  \|\Pi_d U\|_2^2\ge c\qquad\text{或}\qquad
  t^{1+\gamma}\int_0^t s^{-\gamma}
       \mathbb E|P_1\operatorname{cum}_s(U^\perp,q,q)|^2 ds\ge c .
       \quad}                                                       \tag{5}
$$
这是条件期望收缩与 (4) 的结果。由初始反号对称 $\Pi_d U=\Pi_{d-1} U$。尤其 $N=3$ 时 $b_3=7/4$，$d=2$，只需扣掉整带的小线性投影，第一种情形不发生。$N=4,5$ 时 $d=4$，第一种情形还包含三次预测。这里的扣除在任何报告开始以前已确定。

(5) 是均值检验。它在零端有奇异的时间权，但每个固定图上的积分有限。没有断言该权可以丢掉，也未将均值正底提升为报告上的固定正概率。
