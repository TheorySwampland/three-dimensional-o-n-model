# 在两份赋值间移动边强的精确耗散

**研究推导，待复核。** 在[净次数与场腿](../interface/field.md)的两份赋值中把各普通边的强度分配给两侧，允许分配比例变化。两份场强始终各占一半。普通边上一次移动的场预测差平方可以在整个参数区间积分，上界只用真实角响应。

## 记号与结论

固定有限连通图、非负轴场 $h_i X_i$，先假定场都严格正。给定 $X,Y$ 平面外全部投影，余下是圆周图。写 $r_i$ 为圆周半径，$u_i=h_i r_i/2$，有向边强 $c_{ij}=\beta_{ij}r_i r_j/2=c_{ji}$。本页 $\sum_{i,j}$ 在两种方向上各计一次。记
$$
   A_s(b)=[z^b]\exp\left\{
             s\sum_{i,j}c_{ij} z_i/z_j+\sum_i u_i z_i\right\},
   \qquad 0\le s\le1,\quad b\in\mathbb Z^\Lambda.
$$
写 $Z$ 为该圆周图的配分。则
$$
              p_s(b)=Z^{-1}A_s(b)A_{1-s}(b)
$$
是概率律，因为总权只读单位圆上的两份角指数乘积，再对角度积分，和不读 $s$。各普通边的两种方向在第二份赋值中交换。给定 $b$，两份赋值相互独立。对 $A_s$ 的一份，用 $k_i$ 表示场腿重数，$n_{ij}$ 表示 $i$ 到 $j$ 的普通边重数，给定 $b$ 的条件期望和方差以下标 $s,b$ 表示。于是 $k_i+\sum_j(n_{ij}-n_{ji})=b_i$。场腿总数 $B=\sum b_i$ 在每份内相同。

对确定实列 $\lambda$，令
$$
   F=k\cdot\lambda,\quad f_s(b)=\mathbb E_{s,b}F,\quad
   I_s=\mathbb E_{p_s}\operatorname{Var}_{s,b} F ,
   \quad b^{ij}=b-e_i+e_j .
$$
再记
$$
 \begin{aligned}
  w_{ij,s}(b)&= Z^{-1}c_{ij}A_{1-s}(b)A_s(b^{ij}),\\
  D_s &= \sum_{b,i,j} w_{ij,s}(b)\,(f_s(b)-f_s(b^{ij}))^2,\\
  \Gamma&=\tfrac12\sum_{i,j\in\Lambda}
                h_i h_j\langle Y_iY_j\rangle(\lambda_i-\lambda_j)^2 .
 \end{aligned}
$$
$\Gamma$ 中的和为全部点对，期望仍条件于平面外投影。则
$$
 \boxed{\begin{gathered}
       I_0=0,\qquad I_{1/2}=\Gamma/2,\qquad
       I_s+I_{1-s}+\mathbb E_{p_s}(f_s-f_{1-s})^2=\Gamma,\\
       \frac{dI_s}{ds}=D_s\qquad(0<s<1),\qquad
       \int_0^{1/2}D_s\,ds=\Gamma/2 ,\\
       I_s=s\sum_{b,i,j}w_{ij,s}(b)(\lambda_i-\lambda_j)
                              (f_s(b)-f_s(b^{ij})) .
 \end{gathered}}                                                     \tag{1}
$$
各式都可再对最初给定的投影平均，不需让投影本身随 $s$ 变化。

## 方差的变化

在第一份赋值中给 $k_i$ 的每枚腿乘 $e^{t\lambda_i}$，第二份不动。按 $b$ 求和以后，普通边的两种方向已各有完整强度，故 $F$ 的无条件分布不读 $s$。若第二份反向乘 $e^{-t\lambda_i}$，则按角积分，指数的场项变为
$$
       \sum_i h_i\big(\cosh(t\lambda_i)X_i+
                               \mathrm i\sinh(t\lambda_i)Y_i\big).
$$
二阶导数和全图转动给两份 $F$ 之差的二阶矩为 $\Gamma$。在给定 $b$ 后分解该二阶矩，得到 (1) 首行。零时刻第一份没有普通边，所有场重数都已由 $b$ 确定。

记 $(Tg)(b)=\sum_{ij} c_{ij}g(b^{ij})$，它在计数测度下自伴。由系数移位，
$$
       \partial_s A_s=T A_s,\qquad
       \partial_s(A_s f_s)=T(A_s f_s).
$$
因为后式只是在生成函数中插入 $\sum_i u_i\lambda_i z_i$。在 $0<s<1$，求导并交换一对反向移位，得到
$$
 \begin{aligned}
 Z\partial_s \mathbb E_{p_s} f_s^2
   &=\sum_{b,i,j}c_{ij} A_{1-s}(b)A_s(b^{ij})
       \left[2 f_s(b) f_s(b^{ij})-f_s(b)^2-f_s(b^{ij})^2\right]\\
   &=-Z D_s .
 \end{aligned}
$$
因 $F$ 的二阶矩不变，导数式成立。总数 $B$ 非负，$|f_s|\le B\|\lambda\|_\infty$。各 $A_s(b)$ 及其有限次移位可用 $A_1$ 对应量控制，所有加有限次数多项式的绝对和有限。故内部求导合法，$I_s$ 到两端连续，端点的零概率项省略。积分即得 (1) 第二行。

最后，给定 $b$，有
$$
       \operatorname{Var}_{s,b}F=
          -\sum_{ij}(\lambda_i-\lambda_j)
                               \operatorname{Cov}_{s,b}(n_{ij},F).
$$
在条件权里删去一条定向边有
$$
      \mathbb E_{s,b}(n_{ij}F)
          =s c_{ij}\frac{A_s(b^{ij})}{A_s(b)} f_s(b^{ij}) .
$$
代入得到 (1) 最后一行。若部分场为零，可先用正场近似。也可直接对 $B\ge0$ 使用相同证明，只需图中至少一处场严格正。此时 $s>0$ 的 $A_s(b)$ 在全部这类 $b$ 上严格正。在物理平均中圆周半径为零的事件是零测集。

## 删腿的表示及两侧同时读数

取 $B'=b+e_j$。在[删去一枚场腿](response.md)中用 $A_s(B')$ 作多项式，记其行概率为 $H^s_i$，相应缺口为 $d^s_{ij}$。单枚场腿的移位给
$$
    f_s(b)-f_s(b^{ij})
               =(H^s_i-H^s_j)\lambda,\qquad
    d^s_{ij}=\frac{A_s(B')A_s(B'-e_i-e_j)}
                        {A_s(B'-e_i)A_s(B'-e_j)}.                    \tag{2}
$$
所以对每个 $c\in\mathbb R$ 有
$$
        |f_s(b)-f_s(b^{ij})|^2
           \le16d^s_{ij}\sum_l (H^s_{il}+H^s_{jl})(\lambda_l-c)^2 .
$$
缺口不必在每份记录中很小，但两端同时读取时有精确的平均控制。以下固定普通边 $i,j$，求和用 $b$，写 $\bar w=w_{ji,s}(b^{ij})=w_{ij,1-s}(b)$，并始终取同一 $B'$。则
$$
 \boxed{\quad
  \sum_b\sqrt{w_{ij,s}(b)\bar w\,d^s_{ij}d^{1-s}_{ij}}
     \ \le\ c_{ij}\left\langle
                \frac{X_iX_j-Y_iY_j}{r_i r_j}\right\rangle .
       \quad}                                                       \tag{3}
$$
在 $s=1/2$ 取等。确实根号内约掉同项后，余下
$$
  \frac{c_{ij}}Z\sqrt{A_s(B')A_{1-s}(B')
                     A_s(B'-e_i-e_j)A_{1-s}(B'-e_i-e_j)} .
$$
用两个交错乘积的算术平均，每一项之和都是在一份角系数上同时移动 $e_i,e_j$ 后的内积，即为实角和的余弦期望。两份普通边的总强度不变，故两项相同。恢复全部投影平均，右端为 $\beta_{ij}\langle X_iX_j-Y_iY_j\rangle/2$，由[同号荷的二阶比较](../../../ising-to-o-n/work/center-plane/charge.md)至多为 $\beta_{ij}\langle X_i\rangle\langle X_j\rangle/2$。

对比 (1)，耗散只用 $w_{ij,s}$ 加权，(3) 同时用了两个权和两份缺口。单由这些式子还未将耗散限制到小磁化的那部分权上。
