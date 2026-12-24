# 给定记录后同一点的两个方差缺口

**研究推导，待复核。** 三维最近邻单位球面，固定 $N\ge4$、$\beta>0$。沿用[易平面压强](easy.md)的记号，在 $m_*(\beta)=0$ 时，对任意 $q>68/3$ 有
$$
  \boxed{\qquad
   M(h)\le C_q h^{1/(q-1)},\qquad
   P(s,0)-P(0,0)-2s/N\le C_q s^{q/(q-4)}
                      \qquad(0<h,s\le1).
  \qquad}                                                           \tag{1}
$$
因此**每个 $N\ge12$，在任一零磁化温度，普通自由居中立方盒和有界长宽比的自由居中长方体在原点沿全部尺寸局部收敛到唯一平移不变 Gibbs 态**。本页不涉及任意边界。

## 单点下界留下的另一项

取偶周期图，体积 $V$，真实律 $\mu$，单点项为 $h X+s(X^2+W^2)$。$Y$ 取平面外一轴。记 $M=\mu X_i$，$A=\mu(X_i^2-W_i^2)$。稀疏记录采用[二值探针](probe.md#记录)中的 $S,U_S$，噪声尺度 $\sigma$ 固定；不加入额外的二值组。尖括号表示给定记录后的均值。写
$$
 \begin{aligned}
    m_i&=\langle X_i\rangle,\quad y_i=\langle Y_i\rangle,\quad
       b_i^0=\langle W_i^2\rangle,\quad
       A_i=\langle X_i^2-W_i^2\rangle,\qquad
       d_i^0=\langle X_iY_i\rangle,\\
    D_i&=b_i^0-\operatorname{Var}(Y_i\mid S,U_S),\qquad Z_i=D_i+y_i^2 .
 \end{aligned}
$$
有
$$
   \boxed{\qquad
     0\le Z_i\le2,\qquad
     (d_i^0)^2\le 2m_i^2 Z_i,\qquad
      \mathbb E Z_i\le C(\sqrt p+\sqrt s)+o_V(1).
   \qquad}                                                         \tag{2}
$$
这里 $h$ 在正紧区间，$s$ 在 $(0,1/2]$ 的紧区间时余项一致消失，$s=0$ 单独成立；下面也给 $s$ 靠近零的用法。

事实上给定高斯记录后，$W$ 仍然是空轴，单点惩罚都是非负平方取负号。由[实场比较 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)在同一点的矩阵界，
$$
       \begin{pmatrix}
           m_i^2-A_i& m_i y_i-d_i^0\\
           m_i y_i-d_i^0& D_i
       \end{pmatrix}\succeq0.
$$
给定全部平面外坐标后，$X,W$ 是圆周的同向场图，故 $A_i\ge m_i^4\ge0$。只取二阶主子式，$|d_i^0-m_i y_i|\le m_i\sqrt{D_i}$，即得前两项。最后
$$
       \mathbb E Z_i=\mu(W_i^2-Y_i^2)+2\mathbb E y_i^2 .
$$
后者用[探针平方根界 (2)](probe.md#记录)。前者在 $s=0$ 为零。否则用[易平面观测 (2)](../anisotropy/noise.md#二次易轴的推论)在 $W$ 上估计，常数模式为 $M/(hV)$。该估计在 $s\ge V^{-1/2}$ 时余项一致为小量。在 $s<V^{-1/2}$ 时可直接与同一 $h$ 的零易平面图比较，两份二次读数 $W^2,Y^2$ 的全图和的方差都至多 $C V/h$。$Y$ 用[真实场投影](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)，$W$ 同样用这个投影，$X$ 是隐轴，$W$ 无单点惩罚。对 $s$ 的导数用协方差 Cauchy 得每点至多 $C/h$，所以这段改动也是 $o_V(1)$。

## 有限图估计

取 $p\le1/2$，$t=h/p\le M$，$p,h>0$。记 $\ell=\log(2/h)$。在 $p\ell^2\le M^4$ 时有
$$
 \boxed{\begin{aligned}
  \frac{hM}V\operatorname{Var}\sum_i Y_i^2
    \le C\left[
       \frac tM+M t^{1/3}p M^{-4}\ell
         + M^2\sqrt p+M\sqrt s+M p^{5/8}\ell\right]+o_V(1).
 \end{aligned}}                                                     \tag{3}
$$
使用[撤去一枚记录估计 (5)、(6)](leave.md#稀疏抽样)，噪声换成固定的 $\sigma$，见[有限图方差](precision.md#有限图方差)。对固定 $i$，以下 $S$ 只在 $i$ 以外独立抽样，设
$$
       a=h\mathbf1+t\mathbf1_{S\cup\{i\}},\qquad
       b_i=\langle W_i W_a\rangle,\qquad d_i=\langle Y_i W_i W_a\rangle.
$$
则 (3) 左端至多为
$$
          C M\,\mathbb E\left[t b_i^2/M_{ii}^a+d_i^2/b_i\right],
 \qquad
   \mathbb E[(b_i-2m_i)^2+(d_i-2d_i^0)^2]\le C(tM+t^2).
$$
$M_{ii}^a$ 是同一撤点估计中的两对标签量，满足
$M_{ii}^a\ge c t b_i$ 和 $M_{ii}^a\ge m_i^4$，而 $b_i\ge m_i$，$|d_i|\le b_i$。不抽 $i$ 后 (2) 的均值上界及[条件磁化的尾界](weaker.md#二值探针下的谱估计)最多再付两倍。

抽样误差还能先除以局部磁化。完整给定平面外坐标后的圆周二点和磁化记作 $K^\circ,m^\circ$。在这层 $S$ 与自旋独立，故
$$
    e_i=t\sum_{k\ne i}(\mathbf1_{k\in S}-p)K^\circ_{ik}
                              +(t-h) K_{ii}^\circ,\qquad
       \mathbb E_S(e_i^2)\le t(m_i^\circ+t).
$$
给定稀疏记录后，$e_i,Y_i e_i$ 的均值分别为 $b_i-2m_i,d_i-2d_i^0$。对 $x^2/y$ 用条件 Jensen 得
$$
       \mathbb E\frac{(b_i-2m_i)^2+(d_i-2d_i^0)^2}{m_i+t}
                  \le 2t .
$$
因 $i$ 本身没有记录，$b_i\ge m_i+t\langle W_i^2\rangle\ge c(m_i+t)$，末步只要给定所有其它自旋后看有界作用下的单点律。

在 $b_i>3m_i$ 时 $b_i\le C[t+(b_i-2m_i)^2/(m_i+t)]$，故第一项用 $M_{ii}^a\ge c t b_i$，期望代价至多为 $CMt$。在 $b_i\le3m_i$ 时，
$$
              M t b_i^2/M_{ii}^a
                          \le C M\min(m_i,t/m_i^2).
$$
在 $m_i\ge M/2$ 时取第二项，在 $m_i<M/2$ 时上式至多 $C M t^{1/3}$，而概率至多为 $C pM^{-4}\ell+o_V(1)$。这里及下文用到的[后验尾界 (3)](weaker.md#二值探针下的谱估计)只需 $p\ell^2\le M^4$，因为对阈值 $v\ge M/2$，分块边长 $O(v^{-2}\ell)$ 乘以 $\sqrt p$ 有界。该页对 $t$ 的限制没有用于尾界。

第二项用 (2) 和带分母的抽样误差，得到
$$
             M\mathbb E(d_i^2/b_i)\le C M \mathbb E(m_i Z_i)+C M t .
$$
取 $L=2M+p^{1/8}$。在 $m_i\le L$ 上用 (2) 控制 $Z_i$ 的期望，在 $m_i>L$ 上用 $Z_i\le2$ 及同一尾界，故
$$
     \mathbb E(m_i Z_i)
        \le C[L(\sqrt p+\sqrt s)+p L^{-3}\ell]+o_V(1)
        \le C[M\sqrt p+\sqrt s+p^{5/8}\ell]+o_V(1).
$$
合并即得 (3)。

## 小场的幂

取 $68/3<q<23$ 即可。置 $u=(hM)^{1/q}$，在 $M\ge u^2$ 时，选取
$$
                 t=M u^8,\qquad p=u^{q-8}M^{-2}.
$$
这时 $\ell\le C_q\log(2/u)$，$p M^{-4}\le u^{q-20}$，所以小 $u$ 时满足假设。(3) 给出
$$
       \frac{hM}V\operatorname{Var}\sum_iY_i^2
                \le C_q[u^8+M u^7+M\sqrt s]+o_V(1).                  \tag{4}
$$
确实 $M t^{1/3}p M^{-4}\le u^{q-44/3}$，$M^2\sqrt p=M u^{q/2-4}$，$M p^{5/8}\le u^{5(q-8)/8-1/2}$，带对数的两项指数均严格大于八。

先取 $s=0$，在无限图的 $M(h)>u(h)^2$ 的开分支上考察 $A(h)=1-N\mu_{0,h}Y_i^2$。在紧子区间上，由纵横比较 $M_h\le M/h$ 及 (4)，有
$$
        h|A_L'(h)|\le C_q[u_L^4+M_L^{1/2}u_L^{7/2}]+o_V(1).
$$
同[各向同性轴](easy.md#各向同性轴)，先积分再送体积趋于无穷，最后从左端起算。用 $M(h)$ 不减、左端 $A\le u^4$ 和分支外 $A\le M^2\le u^4$ 得
$$
         M^4\le A\le C_q[u^4+M^{1/2}u^{7/2}].
$$
所以 $M\le C_q u$，也有 $A\le C_q u^4$。

最后在有限图上对小的固定 $u$ 取 $\delta=u^q$，在 $0\le s\le c u^{q-4}$ 上选
$$
          h(s)=\min\{u^{q-2},\ \text{使 }h M(s,h)=\delta
                                              \text{ 的正解}\}.
$$
同[沿曲线积分](easy.md#使两个量的乘积不再增加)，记 $B=\partial_s P_L-2/N$。起点有 $M\le C_0u+o_V(1)$ 和 $B\le C u^4+o_V(1)$。只要 $u^2<M\le 2 C_0u$，(4) 右端至多 $C u^8+o_V(1)$，故有
$$
      \dot B\le B_s\le C u^8/\delta+o_V(1),\qquad
      |\dot M|\le |M_s|\le C M u^4/\delta+o_V(1).
$$
从首次到达 $2C_0u$ 以前最后一次进入 $M>u^2$ 处起算，磁化增加至多 $C c u+o_V(1)$，故选小的固定 $c$ 可排除到达。此后每段 $M>u^2$ 上都有 $M|\dot h|=h|\dot M|\le C u^4+o_V(1)$，$B$ 的增加至多 $C u^4+o_V(1)$。在其余位置 $M\le u^2$，有 $\dot h=0$ 几乎处处，且由[截断处](easy.md#到截断处的估计)有 $B\le C u^4+o_V(1)$，其中 $\sqrt s\le u^4$。从 $s=0$ 积分 $B+M\dot h$，起点场代价至多 $\delta$，终点撤场配分不增，故得 (1)。

按[平面交换](precision.md#交换平面)取 $s=b^{2-8/q}$，迭代后令 $q\downarrow68/3$，得到
$$
             2g(b)/b^2\le C_\nu \log^{-\nu}(2/b)
                 \quad\left(\nu<\frac{\log\lfloor N/2\rfloor}
                                            {\log(17/3)}\right).
$$
当 $N\ge12$ 时允许 $\nu>1$，即得所述自由盒结论。
