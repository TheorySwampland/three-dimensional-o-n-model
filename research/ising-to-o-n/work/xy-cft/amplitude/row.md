# 用单个二点核的平方势控制任意远端的相对响应

**研究推导，待复核。** 取[双流自环估计](point.md#有限图自环)的有限铁磁 XY 图，$h\ge0$，$K$ 为横向核，$G$ 为同图撤场后的单分量二点，$B(i,j)=2G(i,j)+m_i m_j$。令 $I$ 为非空有限点集，$f$ 为任意非负权。若存在 $a>0$ 使
$$
  K(f,i)\ge b a^2,\qquad G(f,i)\le C_0 a^2
                      \qquad (i\in I),                              \tag{1}
$$
则任意非负外端 $y$ 的相对响应二次方在 $I$ 上由一枚概率源的平方势控制。源允许依赖外端，但只须一份同时控制所有格点。

## 加权二阶界

当 $K(f,y)>0$，记 $D_i=K(y,i)/K(y,f)$。有仅依赖 $b,C_0$ 的 $C$，满足对每一非负权 $w$ 支于 $I$，
$$
   \boxed{\quad
      \sum_{i\in I}w_i D_i^2
                \le \frac C{a^4}\max_{j\in I}\sum_{i\in I} w_i B(i,j)^2 .
   \quad}                                                           \tag{2}
$$
若 $K(f,y)=0$，则 $K(y,i)=0$ 在 $I$ 处处成立，直接对 $i$ 的单点权用[自环不等式 (1)](point.md#有限图自环)即可。

设 $M$ 是 (2) 的左侧，$A$ 是右侧最大值。在自环不等式取 $x=f$，探针权为 $w_iD_i$。其记号下
$$
 \begin{aligned}
    U_{fy}&\ge b a^2 K(f,y) M,\\
    H^2\le V
       &=\sum_{ij} w_i w_j D_i D_j B(i,j)^2\le A M,\\
    R_{fy}&\le C_0 a^2 K(f,y)
               \sum_i w_iD_i^2\sum_j w_j D_j B(i,j)
          \le C_0 a^2 K(f,y) M\sqrt{AM}.
 \end{aligned}
$$
第二行用 $2D_iD_j\le D_i^2+D_j^2$，第三行用 Cauchy。代入并消去 $K(f,y)^2$，即
$$
         (b a^2 M-\sqrt{AM})_+^2
                      \le C(AM+a^2M\sqrt{AM}).
$$
这就给出 (2)。该式不要求 $I$ 是盒，也不要求场或端点在 $I$ 以外。

对 (2) 的所有 $w$ 同时用有限维极小极大定理，得到一枚支于 $I$ 的概率 $\pi_y$，使
$$
  \boxed{\qquad
    D_i^2\le \frac C{a^4}\sum_{j\in I}\pi_y(j) B(i,j)^2
                     \quad(i\in I).
  \qquad}                                                           \tag{3}
$$
具体地，取概率 $w$，对 $a^4D_i^2-CB(i,j)^2$ 先按 $w$ 平均再对 $j$ 取最小，总不超过零。交换混合策略后即得。式 (3) 对应的是核的逐项平方。

## 三维弱窗上的上尾

在[三维弱窗](point.md#三维窗)的条件下，取 $I=Q'$，$a=a_s$，$f$ 是裁剪后均匀概率。(1) 由好行定义、原格行和界和 $G-K\le m m^{\mathsf T}/2$ 得到。对任意
$$
                   2\Delta<\alpha<3/2
$$
有一致尾界
$$
 \boxed{\quad
      f\{K(y,i)>L K(y,f)\}\le C_\alpha L^{-3/\alpha}
            \qquad(L>0).
 \quad}                                                             \tag{4}
$$
特别 $D_i$ 关于 $f$ 的各个 $q<3/(2\Delta)$ 阶正矩一致有界。由[单点下界](point.md#三维窗)各个固定负矩也有界，结论允许 $y$ 是极远的一点，且 $K(y,f)$ 任意小但非零。

确实对 $E\subset I$，$\rho=f(E)$，以 $w=f|_E$ 代入 (2)。用
$$
     B(i,j)\le C_\alpha a_s^2 \left(\frac{s}{1+|i-j|}\right)^\alpha
$$
逐壳求和，$s\rho^{1/3}$ 以内用 $f(i)\le C/s^3$，以外只用总质量，得
$$
              \sum_{i\in E}f_iD_i^2\le C_\alpha \rho^{1-2\alpha/3}.
                                                                    \tag{5}
$$
取 $E=\{D_i>L\}$ 即得 (4)。在这一界中 $3/\alpha>2$，严格余量使用了[严格磁维数](../endpoint/strict.md)。

(3) 另给出一项不带格距的空间控制。若非负权 $\lambda$ 支于 $Q'$，满足 $\lambda(Q_r(z))\le C_1(r/s)^d$ 对 $1\le r\le s$ 成立，$d>4\Delta$，则 $\sum_i\lambda_iD_i^2\le C_{d,C_1}$。只须取 $2\Delta<\alpha<d/2$ 再用二进求和。该维数限制尚不能覆盖每层只有一点的线。

## 零场的局部时间

当 $h=0$，记 $T_i$ 为双流横向桥的[自环局部时间](../../sector/local.md#可调的自环)，即逐点自环耦合 $t$ 时所用自环数除以 $t$ 的极限。由[切一次的等式](bridge.md#已指定终点时的下界)，$\mu_{xy}(T_i)=2G(x,i)G(y,i)$。取 $G(x,y)>0$，$\mathbb E_{xy}$ 表按该核归一的双流桥，便有
$$
       \mathbb E_{xy}\sum_{i\in E}T_i
              \le C_\alpha\,s^3 a_s^2 \rho^{1-2\alpha/3}.             \tag{6}
$$
事实上分别对 $x,y$ 用 (5) 后作 Cauchy，得到上界
$$
 C_\alpha s^3 \rho^{1-2\alpha/3}
                         G(x,f)G(f,y)/G(x,y).
$$
若一项为零，原局部时间总质量也为零。否则用[两外端乘积下界](point.md#通过一枚窗连接两端)即可。这里的 $E$ 只能取在好行中。式 (6) 给稀疏点集的局部时间上界，尚不能对任意一条从外部进入此窗的桥给出驻留时长的下界。
