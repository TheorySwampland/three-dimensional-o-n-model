# 齐次实稳定表的逐位置互补二次型

**有限多项式定理，研究推导待复核。** 不要求有格图。用到的实稳定性指全部变量在开上半平面时多项式不为零。在 XY 中可用于[负号取补的极化表](../operator/cover.md#负号场端改读空位)以及固定部分标号次数后的余表。

整体比较 (1)–(2) 已有[按振幅的协方差比较](../charge/hessian.md)。这里将该处式 (3) 在每个坐标的正余量与**全部变量取补后**的余量并列，给出 (5) 的位置分解和 (6) 的局部权比较。为说明这两个矩阵的直接对偶性，保留从无穷远留数到二次型的短推导。

## 定理

令 $P$ 为非零齐次实稳定多项式，系数非负。按系数乘 $e^{\psi\cdot n}$ 后归一，取多重次数表 $n=(n_i)$ 的概率。$\psi$ 为任意实向量。写
$$
       L_\psi=\nabla_\psi^2\log P(e^\psi)
                   =\operatorname{Cov}_\psi(n,n),\qquad
             \operatorname{osc}u=\max_i u_i-\min_i u_i .
$$
对任意实方向 $u$，有二次型不等式
$$
 \boxed{\qquad
   -(\operatorname{osc}u)L_\psi\ \preceq\,
                \partial_u L_\psi\ \preceq\,
                  (\operatorname{osc}u)L_\psi .
 \qquad}                                                           \tag{1}
$$
因此同时对全部线性读数有
$$
 \boxed{\qquad
    e^{-\operatorname{osc}u} L_\psi
             \ \preceq\ L_{\psi+u}\ \preceq\,
                            e^{\operatorname{osc}u} L_\psi .
 \qquad}                                                           \tag{2}
$$
没有变量数、次数、最小占位概率或非零谱隙的费用。常数一不能缩小。取 $P=x_1+x_2$，第一类概率为 $p$ 时沿第一标号改变对数权，第一枚方差的对数导数为 $1-2p$，令 $p\downarrow0$。固定正权比时同一例也使 (2) 的上界渐近取等。

## 一个逐点的正二次型

把 $e^\psi$ 吸收进多项式各变量，从 $\psi=0$ 计算。令 $p(x)=\log P(x)$，以下 $p$ 的导数均在全一向量处对**原变量**取，$e_i$ 为坐标向量。置
$$
      m_i=p_i,\qquad K_{ij}=-p_{ij},\qquad
      L=\operatorname{diag}(m)-K .
$$
齐次性给 $\sum_jK_{ij}=m_i$，所以
$$
      L(f,f)=\tfrac12\sum_{i,j}K_{ij}(f_i-f_j)^2 .
$$
在证明中不用先假定 $K$ 的逐点符号。对任意实 $f$ 定义
$$
    a_i(f)=\sum_j K_{ij} f_j^2-\tfrac12 p'''(e_i,f,f).
$$
则
$$
                a_i(f)\ge0,\qquad \sum_i a_i(f)=L(f,f).            \tag{3}
$$

为证非负性，考虑一次齐次的有理函数
$$
          G_i(z)=\frac{\partial_i P(z^{-1})}{P(z^{-1})},
$$
分子表示先求多项式偏导、再将各变量取倒数。若所有 $z_j$ 在开上半平面，则 $z_j^{-1}$ 全在开下半平面。冻结第 $i$ 个以外的变量，在第 $i$ 个原变量上看单变量多项式，所有根的虚部非负，因为原多项式实稳定，全部变量在下半平面时也不为零。故对数导数是若干虚部非负的倒数之和，$\Im G_i(z)\ge0$，常多项式的导数按零计。

对固定实 $f$，$w\mapsto G_i(w\mathbf1+f)$ 是把上半平面送到闭上半平面的实有理函数。它的全部有限极点均实、单且留数非正。确实非实极点用实共轭及上半平面全纯性排除；靠近实极点时若阶数大于一，或一阶留数为正，从上侧沿某条射线接近会产生负虚部。另一方面由一次齐次性，在无穷远
$$
    G_i(w\mathbf1+f)
      = wG_i(\mathbf1)+G_i'(\mathbf1)[f]
             +\frac{G_i''(\mathbf1)[f,f]}{2w}+O_f(w^{-2}).
$$
$1/w$ 的系数等于全部有限极点留数之和，故 $G_i''(\mathbf1)[f,f]\le0$。对逐坐标倒数求两次链式导数得
$$
      G_i''(\mathbf1)[f,f]
            =p'''(e_i,f,f)+2\sum_j p_{ij} f_j^2=-2a_i(f).
$$
这证明非负性。齐次性还给 $\sum_i p'''(e_i,f,f)=-2p''(f,f)$，于是求和即得 (3)。

## 全部变量取补

写 $d_i=\deg_{x_i}P$，取
$$
         P^*(x)=\left(\prod_i x_i^{d_i}\right)P(x^{-1}).
$$
这是非负系数、齐次、实稳定的多项式，因倒数将开上半平面送入开下半平面。其次数表为 $d-n$，故协方差在零处同为 $L$，对数剂量的一次导数则反号。用 $a_i^*$ 记 (3) 对取补表的二次型。

设
$$
          b_i(f)=\sum_j K_{ij}(f_i-f_j)^2 .
$$
直接对数换元，
$$
 \begin{aligned}
       (\partial_{e_i}L)(f,f)
            &=m_i f_i^2+\sum_j p_{ij} f_j^2
                     +2f_i\sum_j p_{ij}f_j+p'''(e_i,f,f)\\
            &= b_i(f)-2a_i(f).
 \end{aligned}                                                      \tag{4}
$$
异点 $K_{ij}=-L_{ij}$ 在取补时不变，故 $b_i^*=b_i$。对取补表再用 (4)，左边反号，相加相减给
$$
       \boxed{\quad b_i=a_i+a_i^*,\qquad
                        \partial_{e_i} L=a_i^*-a_i .\quad}        \tag{5}
$$
于是每枚 $b_i$ 正半定，特别 $K_{ij}\ge0$ 于异点。由 (3) 和 (5)，对任一 $f$ 两组非负权 $a_i(f),a_i^*(f)$ 总和恰都为 $L(f,f)$。用 $u$ 作权相减即得 (1)。沿线段积分即有 (2)，即使原方差为零亦可用微分不等式。

(5) 还给带位置的版本。对任意常数 $c$ 及实 $f,g$，
$$
      |(\partial_u L)(f,g)|
           \le\sum_i |u_i-c|\sqrt{b_i(f)b_i(g)} .                   \tag{6}
$$
因为全一方向的三次导数为零，每枚的两正二次型之差可分别用 Cauchy，再沿两个取补方向用一次 Cauchy。若 $u$ 支在一小块，只需对该处出发的实际边差付费。

## 真正两号场端

在有向端表上令 $n_i$ 为实际枚数，$\sigma_i=\pm1$ 为类别标号。正权 $e^{v_i}$ 作用于原始枚数。在[取补表示](../operator/cover.md#负号场端改读空位)中，等于将对数权 $\sigma_i v_i$ 作用于相应占位，差一个常数。对任意实线性计数 $F=\sum f_i n_i$，有
$$
    e^{-d}\operatorname{Var}_0 F
       \le \operatorname{Var}_{v} F
       \le e^d\operatorname{Var}_0 F,\qquad
                       d=\operatorname{osc}_i(\sigma_i v_i).
                                                                    \tag{7}
$$
这里下标零表未改权的同一份磁表，允许本来已加实正活动度。未改权的其它类别以 $v_i=0$ 一并计入极差。确实原始线性计数在取补后仍为仿射函数。给出部分精确次数时，先对这些变量取系数，余下多项式仍齐次实稳定或恒零，由求导及专门化即知。对正概率条件适用同一证明。倍数不依赖极化次数。固定有限图和类别后按生成函数的局部一致收敛传回真实表。局部改权和局部读数还可用[有向磁表的指数矩及局部极限](../operator/cloud.md#局部全变差)传到所取极限。

例如未改权时两号来自任一正纵场 $w$，然后给每枚点的正、负号分别乘 $e^{\pm v_x}$。取 $F=\sum_{x,\sigma}\sigma f_x n_{x,\sigma}$，由[横向配对](../operator/cover.md#逐位预测)，未改权的方差为
$$
        \operatorname{Var}_0 F
           =\tfrac12\sum_{x,y}w_x w_y K_w(x,y)(f_x-f_y)^2 ,
                        \qquad K_w(x,y)=E_w[Y_xY_y].
$$
在 (7) 中 $d=\operatorname{osc}v$，所以这个非齐次二次型也控制了任一有界有号实偏移后的全部线性净荷方差。只要保留共同常数，允许各处 $w_x$ 任意小。此处是二次型序，不能把它直接改成每对非对角元按同样的倍数比较。
