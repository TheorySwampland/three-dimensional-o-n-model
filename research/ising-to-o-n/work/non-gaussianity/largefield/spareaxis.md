# 留一根空轴时的中心矩和任意弱腿

**研究推导，待复核。** 取有限铁磁球面图，固定 $N\ge2$，允许确定半径。留一根空轴 $e$，其余轴上的实场任意，方向和大小可以逐点变化。还允许逐点加 $-Y_{i,\perp}^{\mathsf T}D_iY_{i,\perp}$，其中 $D_i\succeq0$，$\perp$ 表 $e^\perp$。$Y_i$ 含确定半径，以下位置表 $I$ 任意固定。令
$$
    X_i=Y_i-\mathbb E Y_i,\quad
    G_{ij}=\mathbb E Y_i^e Y_j^e,\quad j,i\in I,\qquad
                         H=\|G\|_{\rm F}.
$$
$G$ 逐项非负，由给定其它轴后 $e$ 轴的符号图可知。取任意非负磁窗 $U$，支撑不限，令 $k_i=\mathbb E U^eY_i^e$，$c=\|k\|_2$。记 $\mathcal X$ 为 $I$ 上全部中心坐标拼成的向量。

## 结论

对 $n\ge1$ 及任一实坐标色 $a$，
$$
 \boxed{\begin{aligned}
       \|\mathbb E\mathcal X^{\otimes n}\|_{\rm F}
                        &\le C_N^n\sqrt{n!}\, H^{n/2},\\
       \|\mathbb E[(U^a-\mathbb E U^a)\mathcal X^{\otimes n}]
                                            \|_{\rm F}
                        &\le C_N^n\sqrt{n!}\, c H^{(n-1)/2}.
 \end{aligned}}                                                      \tag{1}
$$
$n=1$ 时零次幂按一计。后一式只付 $c$，即使 $U$ 与 $I$ 的相关性非常弱。该结论不要求 $U^a$ 也在空轴。

## 中心标签

给每枚标签选一个与 $e$ 垂直的实单位方向 $d_j$，用
$$
       Z_j=(Y_{i_j}^{d_j}-\mathbb E Y_{i_j}^{d_j})
                                  -\mathrm iY_{i_j}^e .
$$
标签可另用非负窗作同样的和，方向可各自不同，位置可重复。则
$$
                       \mathbb E\prod_j(1+z_j Z_j)
$$
为上半平面实稳定式。确实 $e$ 共用，而 $z_j(d_j-\mathrm i e)$ 的纵向实部等于横向虚部的长度。加一个小正纵场再退回零，由[实图锥定理](../../continuity/cone-source.md#实铁磁图)及[中心标签的截取](center.md#中心化单腿)得到，横向的确定均值只带来实分式线性变换。实系数由 $e$ 轴整体反号对称得到。一次项为零，二次项 $-b_{jl}\le0$ 由二标号稳定性。将 $d_j$ 改号即得
$$
        0\le b_{jl}\le 2G_{i_j i_l}.
$$
若标签 $0$ 取窗 $U$，同法有 $b_{0l}\le2 k_{i_l}$。选 $d_j$ 的正负两号作和差，可恢复任一实际中心坐标。

## 单独留出外腿

固定 $n$ 枚内部标签，令 $\alpha_j>0$，
$$
     f(t)+x g(t)=
        \mathbb E\left[(1+x Z_0)
                    \prod_{j=1}^n(1+t\alpha_j Z_j)\right].
$$
由稳定性，$f(t)=\prod_{l=1}^n(1+t\lambda_l)$，$\lambda_l$ 实，必要时补零，
$$
          \sum_l\lambda_l=0,\qquad
           \sum_l\lambda_l^2\le4\sum_{j<l}\alpha_j\alpha_l G_{i_j i_l}.
$$
而 $g/f$ 在上半平面虚部非正，原点值为零。检查每个实极点及无穷远的首项知极点均简单且多项式部至多一次，故
$$
       \frac{g(t)}{f(t)}
          =-c_* t-\sum_{\lambda_l\ne0}
                       c_l\frac{t}{1+t\lambda_l},
    \quad c_*,c_l\ge0,\quad
               c_*+\sum_l c_l=\sum_j\alpha_j b_{0j}.
$$
若 $\deg f=n$ 则 $c_*=0$。所以 $g$ 的最高槽 $t^n$ 的系数绝对值至多
$$
   2\sum_j\alpha_j k_{i_j}
              \left(\frac{\sum_l\lambda_l^2}{n-1}\right)^{(n-1)/2}
$$
由均方不小于几何平均即得。$n=1$ 时末因子取一。

取 $p>0$ 使 $G p\le(H+\epsilon)p$，可由非负预解级数得到。置
$$
         R_j=\sum_{l\ne j}G_{i_j i_l}p_{i_j}/p_{i_l},
                 \qquad \alpha_j=(R_j+\epsilon)^{-1/2}.
$$
由加权算术几何平均，$\sum_l\lambda_l^2\le 2n$。除掉 $\prod_j\alpha_j$，对 $\alpha$ 中的 $\epsilon$ 送零，得
$$
      \left|\mathbb E Z_0\prod_{j=1}^n Z_j\right|
          \le C^n\sum_j k_{i_j}\prod_{l\ne j} R_l^{1/2}.             \tag{2}
$$
无外腿时直接对 $f$ 的首项作相同估计，所得上界为 $C^n\prod_j R_j^{1/2}$。

取平方并对所有位置求和。对 (2) 的和先作 Cauchy。固定 $j$，将每个 $R_l$ 选一项，画从 $l$ 到所选槽号的箭头，$j$ 没有出边。先删所有无入边且有出边的槽，凭 $Gp\le(H+\epsilon)p$ 每删一槽至多付 $H+\epsilon$。最后除根 $j$ 外只剩不交的有向圈，长度 $m\ge2$ 的圈至多付 $\operatorname{tr}G^m\le H^m$，根单独付 $\sum_i k_i^2=c^2$。无外腿时没有根。所有映射和 Cauchy 的额外倍数合计至多 $n^{n+1}\le C^n n!$。还原实际颜色并加上坐标求和，送 $Gp$ 中的 $\epsilon$ 至零，即得 (1)。
