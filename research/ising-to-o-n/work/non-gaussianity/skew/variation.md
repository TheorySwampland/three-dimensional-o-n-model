# 磁极点输运表的总变差

**研究推导，待复核。** 沿用[三个比例](../plateau/portion.md)的四分量、三维最近邻、偶周期磁化率端点 $\beta_*$、W 与可积牛顿纪录，以及磁极点的有限图列。由两块条件圆周各加一份定向场，将该页 (3) 从两个选区上的检验加强至所有点对上的总变差。

## 结论

使用该页所有格点单位与记号，特别 $X,Y,Z,W$ 在这里都不带 $\sqrt2$。简记 $M=z_f$，$M'=z'_f$，$k_i=\widehat{X_iX_f}$，$k'_i=\widehat{Z_iZ_f}$，$m_i=k_i k'_i$。给定逐点振幅 $r_i=|z_i|^2$ 的均值记为帽。用 $\mathsf P_{ij}=w_iw_j P_{ij}$ 记任一表的加权版本，$\|\mathsf P\|_1=\sum_{ij}|\mathsf P_{ij}|$。归一化 $w_i a_i,w_i m_i$ 为概率 $\nu_A,\nu$。则
$$
  \boxed{\begin{aligned}
    \|\mathsf K-\tfrac14R_A R_B\,\nu\otimes\nu\|_1&\to0,\\
    \|\mathsf L-\tfrac18 R_A^2 R_B\,\nu\otimes\nu\|_1&\to0,\\
    \|\mathsf C-\tfrac18 R_A^2 R_B\,\nu_A\otimes\nu\|_1&\to0 .
  \end{aligned}}                                                     \tag{1}
$$
收敛可取任意固定有限阶平均范数。交换两块也成立。特别可按 $r$ 及一端位置 $i$ 选择不同的另一端集合，再按第一端选择误差符号。

作为输入，[径向集中和三个总量](../plateau/portion.md#消去比例里的角度随机性)给出
$$
  |M|^2-R_A\to0,\quad |M'|^2-R_B\to0,\quad
     \sum_i w_i a_i=R_A^2/8+o(1),\qquad
     \sum_i w_i m_i=R_A R_B/4+o(1).
$$
另由该页 (3) 在两份选区均为全图时的结论，及[磁极点](../arrival/polemode.md#固定增边参数)的张量极限，
$$
 \begin{gathered}
     \|\mathsf K\|_1=R_A R_B/4+o(1),\qquad
     \|\mathsf L\|_1,\ \|\mathsf C\|_1=R_A^2 R_B/8+o(1),\\
          \sum_i w_i z_i^2=M^2+o(1),\qquad
        \sum_i w_i z_i Z_i=M Z_f+o(1),\\
            \sum_i w_i (X_i,Y_i)^{\mathsf T}(Z_i,W_i)
                     =(X_f,Y_f)^{\mathsf T}(Z_f,W_f)+o(1) .
 \end{gathered}                                                       \tag{2}
$$
各误差都可取任意固定有限阶平均范数。$R_A,R_B$ 联合趋于两份独立的 $\chi^2_2$。

## 定向与一侧比较

给定 $r$，在第一块加一份 $e^{t X_f}$，$t>0$，归一后均值下标用 $t$。令
$$
       d_l(t,u)=\sum_{j\ge0}
                  \frac{(t/2)^{l+2j}u^j}{j!(j+l)!},
        \qquad
       b_l(t)=\frac{\widehat{d_l(t,|M|^2)}}{\widehat{d_0(t,|M|^2)}} .
$$
在第二块同时使用时加撇号。若 $A$ 是第一块净荷 $l\ge0$ 的单项式或此类单项式的非负组合，则
$$
             \widehat{\operatorname{Re} A}_t
                    \ge b_l(t)\widehat{\operatorname{Re}(A\bar M^l)} .
                                                                    \tag{3}
$$
确实，先平均全角，左侧分子恰为
$\widehat{\operatorname{Re}(A\bar M^l)d_l(t,|M|^2)}$。两项分别是非负系数的角余弦和，故原条件圆周的 Ginibre 给出 (3)。$l=0$ 时 $b_0=1$。有场下同样可用余弦的正关联，场是沿一根固定轴的非负磁窗，等价于加一个角度固定为零的外点。

固定 $t$ 后，对 $l=1,2$ 有
$$
         b_l(t)= B_l(t,R_A)+o_{\mathbb P}(1),\qquad
        B_l(t,u)=d_l(t,u)/d_0(t,u),\qquad
          B_l(t,u)\longrightarrow u^{-l/2}\quad(t\to\infty) .
                                                                    \tag{4}
$$
最后的收敛在 $0<u_0\le u\le u_1$ 一致，将比值写成 $u^{-l/2}$ 乘圆周密度正比于 $e^{t\sqrt u\cos\theta}$ 时 $\cos(l\theta)$ 的均值即可。第一步使用径向集中。具体地，在给定 $r$ 的角图上 $\widehat{e^{v X_f}}\le e^{v^2 R_A/4}$，同样适用于 $Y_f$。故在 $R_A,R_B$ 均位于任意固定正紧区间的事件上，可对任意固定 $t$ 在两图分别乘入 $e^{tX_f},e^{tZ_f}$ 后保留 (2) 涉及真实自旋的所有误差在一次平均趋零，分母至少一。以下只在这类事件上使用带场量，最后扩大区间。先在原图列取极限、再送 $t\to\infty$。

## 跨组核

置
$$
  G_{ij}(t)=\tfrac12\widehat{(X_iX_j+Y_iY_j)}_t,\qquad
  G'_{ij}(t)=\tfrac12\widehat{(Z_i Z_j+W_iW_j)}_t.
$$
则 $K_{ij}=G_{ij}(0)G'_{ij}(0)$。令 $K_{ij}(t)=G_{ij}(t)G'_{ij}(t)$。由 (3) 及有场 Ginibre，
$$
      K_{ij}(t)\ge K_{ij},\qquad
          K_{ij}(t)\ge 4 b_1(t)^2 b'_1(t)^2 m_i m_j .
$$
确实 $\widehat{X_iX_j}_t\ge\widehat X_{i,t}\widehat X_{j,t}$，$\widehat{Y_iY_j}_t\ge0$，而 $\widehat X_{i,t}$ 表示 $X_i$ 的倾斜均值，至少为 $2 b_1(t) k_i$。记号带撇号时同理。横向二点非负可给定全部轴的绝对值后用独立 Ising 符号。

固定 $t$ 时，$\|\mathsf K(t)\|_1$ 是 (2) 的最后一个矩阵的 Frobenius 范数平方在两份带场图上的条件均值除以四，故等于 $R_A R_B/4+o_{\mathbb P}(1)$。第二项下界在双重极限中亦有同样的总量，由 (4) 及 $m_i$ 的加权和即得。因此两项下界的表按总变差相差趋零，给出 (1) 的第一行。

## 两种三腿和四腿

按圆周不变性有
$$
 \begin{aligned}
   8 a_i&=\widehat{z_i^2\bar M^2},\\
   4L_{ij}&=\widehat{z_i z_j\bar M^2}\,G'_{ij}(0),\\
   4C_{ij}&=\widehat{z_i^2\bar z_j\bar M}\,k'_j.
 \end{aligned}
$$
例如最后一式，四枚实轴的张量是三种 Kronecker 配对的线性组合。两枚 $i$ 各接 $j,f$ 的两种配对有相同系数 $\widehat{X_iX_f Y_iY_j}$，每种复色配对再乘四。

先看 $L$。由 (3) 及 $\widehat{Y_iY_j}_t\ge0$，
$$
        4 b_2(t) L_{ij}
            \le\widehat{\operatorname{Re}(z_i z_j)}_t\,G'_{ij}(0)
            \le 2 K_{ij}(t).
$$
于是 $L$ 上界与 $R_A K/2$ 按加权总变差相差趋零，因 $1/b_2(t)$ 在双重极限中趋于 $R_A$。其总量恰与 $L$ 相同到小误差，故 (1) 第二行成立。

再令
$$
       C_{ij}(t)=\frac{k'_j}{4 b_1(t)}
                       \widehat{\operatorname{Re}(z_i^2\bar z_j)}_t .
$$
由 (3) 有 $C_{ij}(t)\ge C_{ij}$。而且
$$
 \begin{aligned}
     \widehat{\operatorname{Re}(z_i^2\bar z_j)}_t
       &=\widehat{(X_i^2-Y_i^2)X_j}_t+
                         2\widehat{X_iY_iY_j}_t\\
       &\ge \widehat{(X_i^2-Y_i^2)}_t\ \widehat X_{j,t}
        \ \ge 16 b_1(t)b_2(t)a_i k_j .
 \end{aligned}
$$
第一个不等式用二倍角余弦和一次余弦的 Ginibre，另一个三次积在看完绝对值后仍有非负的符号均值。所以
$$
                      C_{ij}(t)\ge 4 b_2(t)a_i m_j .
$$

只在第一块加场，第二块保持零场，以此条件均值记作 $\widehat{\cdot}_{t,0}$。由 (2)，
$$
 \begin{aligned}
 4b_1(t)\|\mathsf C(t)\|_1
   &=\operatorname{Re}\widehat{\left[
        \left(\sum_i w_i z_i^2\right)
            \left(\sum_j w_j\bar z_j Z_j\right)Z_f
                                                     \right]}_{t,0}\\
   &=\tfrac12 R_A R_B\,\widehat X_{f,t}+o_{\mathbb P}(1)
     =\tfrac12 R_A^2 R_B b_1(t)+o_{\mathbb P}(1).
 \end{aligned}
$$
末式用角平均，
$\widehat X_{f,t}=\widehat{|M|^2 d_1(t,|M|^2)}/\widehat{d_0(t,|M|^2)}$。
故 $\mathsf C(t)$ 在固定 $t>0$ 时与 $\mathsf C$ 总量相差趋零。乘积下界的总量在双重极限中也趋于同一值，给出 (1) 第三行。三份结论都已在固定正紧区间事件上按概率证明。由 (2) 的原图高矩和两份径向量的极限律，去掉这项限制，再用一致可积性即得 (1)。

这项改进允许有界的点对读数。若用它测试[两张表的散度差](../plateau/portion.md#两张输运表的极限)，空间导数除以相应 $w_j$ 以后还须有界，或另行估计其尾部。
