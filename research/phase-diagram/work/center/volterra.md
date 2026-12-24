# 用一处完整方向的重新取样构造正的旋转速度

**研究推导，待复核。** [中段输运](../../../ising-to-o-n/work/infrared/hodge.md)的一个困难是横向响应在完整自旋空间上的负一次范数。以下把上界换成一个全为正项的单点积分方程的二阶矩。和[给定平面外坐标的角速度](../../../ising-to-o-n/work/longitudinal-zero/matched.md)不同，每走一步会重新抽取该点的整个方向，保留的是一组递减的半径。一次矩在给定所有半径后已是实际条件磁化。尚未给出所需的二次矩上界。

## 有限图

取有限图，$s_i=(Y_i,z_i)\in S^d$，$z_i$ 为实 $d$ 维列，$d=N-1\ge2$。真实作用为
$$
 \sum_{i<j}J_{ij}(Y_iY_j+z_i\cdot z_j)+\sum_i H_i\cdot z_i ,
                    \qquad J_{ij}=J_{ji}\ge0,\quad J_{ii}=0 .
$$
记真实概率为 $\mu$，$K_{ij}=\mu(Y_iY_j)$，$\ell_i\ge0$ 是任意给定源权。只在 $z$ 变量上写
$$
 r_i=|z_i|,\qquad
 b_i=H_i+\sum_j J_{ij}z_j,\qquad
 C_i(u)=\int e^{u b_i\cdot n}\,d\sigma(n).
$$
这里 $\sigma$ 是 $S^{d-1}$ 上的均匀概率，$z^{i:v}$ 把 $z_i$ 换成 $v$。定义
$$
 (Q_i f)(z)=
       \frac{r_i^2}{C_i(r_i)}
          \int_0^1 t^{d-1}\!\int e^{t r_i b_i\cdot n}
                              f(z^{i:t r_i n})\,d\sigma(n)\,dt .
$$
在闭球乘积上令 $c=(c_i)$ 是方程
$$
  \boxed{\quad c_i=Q_i\left(\ell_i+\sum_j J_{ij}c_j\right) .\quad}     \tag{1}
$$
的连续解。它存在唯一，逐项非负，各项 $c_i$ 不读 $z_i$ 的方向。

事实上 $C_i(t r_i)\le C_i(r_i)$。将 (1) 从零开始迭代，相当于沿游走从当前点 $i$ 出发，作一次 $Q_i$，然后用 $\ell_i$ 终止或用 $J_{ij}$ 移动到 $j$。每次从 $Q_i$ 中取出 $r_i^2$，并以 $t^{d-1}\,dt$ 和倾斜后的方向概率积分。若一处共访问 $k$ 次，后来的 $r_i^2$ 还含前一次 $t^2$，故该处全部因子积分至多为
$$
                       \prod_{m=0}^{k-1}\frac1{d+2m}.
$$
固定有限图时，至少一处的访问数随总步数线性增长，阶乘压过任何固定指数。因而级数一致收敛，带有界终值的迭代余项一致趋零。这就给出唯一性及以上性质。若 $\max_i\sum_j J_{ij}<d$，还可把 $Q_i$ 直接估为范数至多 $1/d$ 的正算子。临界应用不要求此较强条件。

## 局部散度

存在只读 $z$ 的实向量表 $w_i(z)\in\mathbb R^d$，满足
$$
 \boxed{\qquad z_i\cdot w_i=c_i,\qquad
        (\operatorname{div}_i+b_i\cdot)w_i
                         =g_i,\qquad
          g_i=\ell_i+\sum_j J_{ij} c_j .\qquad}                    \tag{2}
$$
散度只在第 $i$ 个球内作，以下先按弱导数理解。在 $r_i>0$ 写 $n=z_i/r_i$。取 $w_i=c_i n/r_i+u_i$，$u_i$ 切于 $S^{d-1}$。令 $\nu_i$ 是密度 $e^{r_i b_i\cdot n}/C_i(r_i)$ 乘 $\sigma$ 的概率，角平均用 $\nu_i$ 表示。由 (1) 换变量 $v=t r_i$，有
$$
  \partial_{r_i}\left[r_i^{d-2}C_i(r_i)c_i\right]
         =r_i^{d-1}C_i(r_i)\nu_i(g_i).
$$
故径向项在 (2) 左侧的贡献减去 $g_i$，关于 $\nu_i$ 均值为零，且恰为 $-F_i$，其中
$$
   F_i=g_i-\nu_i(g_i)
           -\frac{c_i}{r_i}\left(b_i\cdot n-\nu_i(b_i\cdot n)\right).
$$
取球面上零均值的 Poisson 解
$$
  \Delta_S \phi_i=r_i e^{r_i b_i\cdot n}F_i,\qquad
                    u_i=e^{-r_i b_i\cdot n}\nabla_S\phi_i .
$$
这里 $\Delta_S=\operatorname{div}_S\nabla_S$。由极坐标散度公式，这恰给出缺少的 $F_i$ 项。右端关于 $\sigma$ 均值为零，故解可由球谐展开定义，依参数可测。若 $|H_i|+\sum_j J_{ij}\le D_0$，则
$$
 \nu_i(|w_i|^2)
        \le C_{d,D_0}\left(c_i^2/r_i^2+r_i^2\,\nu_i(g_i^2)\right).
                                                                    \tag{3}
$$
这只用单位球面 Poincaré 不等式及各密度的双向界。

记球面旋转生成元 $D_{i,a}z_i=Y_i e_a,\ D_{i,a}Y_i=-z_{i,a}$，其它点不变。定义 $\mathcal R_i=\sum_{a=1}^d w_{i,a} D_{i,a}$。则对任意光滑实函数 $f$，
$$
  \boxed{\qquad
    \mu[(\ell\cdot Y) f]=-\mu\sum_i \mathcal R_i f,\qquad
                 \mu c_i=(K\ell)_i .
     \qquad}                                                        \tag{4}
$$
确实 $\mathcal R_i$ 相对于真实密度的散度为
$$
      Y_i(\operatorname{div}_i+b_i\cdot)w_i
                            -c_i\sum_j J_{ij}Y_j .
$$
求和用 (2) 即得第一式。取 $f=Y_i$ 得第二式。为核对弱导数足够，固定其它点，在 $Y_i$ 的正负两个半球分别用 $z_i$ 作坐标。球面积元正比于 $dz_i/|Y_i|$，速度在这些坐标上为 $Y_i w_i$，两因子恰好约去。径向分部只需上面的一次导数，$c_i=O(r_i^2)$，故原点不留边项。赤道上的两份边项因法向相反号且 $f$ 连续相消。切向分部只用球面 Poisson 解的弱形式，(3) 使各项可积。这里 $r_i=1$ 附近 $f$ 的径向导数至多是 $C(1-r_i)^{-1/2}$，亦可积。


## 只看半径时的一阶公式

固定所有 $r$。在 $z_i=r_i n_i$ 上的条件方向律正比于
$$
                 \exp\left(\sum_{i<j}J_{ij}z_i\cdot z_j+
                                  \sum_i H_i\cdot z_i\right).
$$
它与 $Y$ 的符号无关。记其未归一配分为 $Z(r)$，均值为 $\langle\cdot\rangle_r$，$r^{i:t}$ 将 $r_i$ 换成 $t r_i$。对 (1) 逐点积分，有
$$
   Z(r)\langle c_i\rangle_r
     =r_i^2\int_0^1 t^{d-1} Z(r^{i:t})
       \left(\ell_i+\sum_j J_{ij}
                     \langle c_j\rangle_{r^{i:t}}\right)\,dt .       \tag{5}
$$
这一次 $C_i(r_i)$ 正好约掉，没有额外的方向密度比。若有某根单位轴 $e$ 满足 $e\cdot H_i=\ell_i$，则
$$
                         \langle c_i\rangle_r=\langle e\cdot z_i\rangle_r .
$$
证明只需在点 $i$ 的球内对 $e\,e^{b_i\cdot z_i}$ 作散度积分。球面外法向为 $n_i$，故 $e\cdot z_i$ 的均值也满足 (5)。将配分吸入未知量后，用 (1) 的同一阶乘界得解唯一。

## 只须估计 $c$ 的二阶矩

各 $|H_i|+\sum_j J_{ij}\le D_0$ 的点满足
$$
    \mu|\mathcal R_i|^2
        \le \mu |w_i|^2
        \le C_{d,D_0}\,\mu g_i^2
        \le C_{d,D_0}\left(\ell_i^2+\sum_j J_{ij}\mu c_j^2\right).
                                                                    \tag{6}
$$
第一项指切向速度模长的平方。它等于 $Y_i^2 |w_i|^2+c_i^2\le |w_i|^2$。为应用 (3)，固定其余点，$r_i$ 的密度与 $r^{d-1}/\sqrt{1-r^2}$ 在 $(0,1)$ 上双向可比。由 (1) 和 Cauchy，
$$
        c_i^2/r_i^2
              \le C r_i^{2-2d}\bigg(
                    \int_0^{r_i} v^{d-1}\sqrt{\nu_{i,v}(g_i^2)}\,dv
                                \bigg)^2
              \le C r_i^{2-d}
                    \int_0^{r_i} v^{d-1}\nu_{i,v}(g_i^2)\,dv .
$$
$\nu_{i,v}$ 表示在半径 $v$ 计算，$g_i$ 也要改用该半径。乘半径密度后，外层积分只需 $\int_0^1 r/\sqrt{1-r^2}\,dr$。交换积分即得第二式。常数不要求图中其它点的场一致有界。

取[中段输运的显著样本](../../../ising-to-o-n/work/infrared/hodge.md#两个不同平面的整体旋转)，$N\ge5$。在中段 $B$ 内各 $J_{ij}$ 有界，真实场为 $w_n e_X$，两端给 $L(ae_X+b e_T)$ 及 $R(ae_X+b e_U)$，$a,b>0$，$a^2+b^2=1$。分别取 $\ell^L=L,\ell^R=R$，用 (1) 构造 $c^L,c^R$。若普通自由居中立方盒在该轴有不平移不变的聚点，则沿样本尺寸列有
$$
 \boxed{\quad
     \sum_{i\in B}\mu\big[(c_i^L)^2+(c_i^R)^2\big]\ \ge c n^2\gamma ,
       \qquad
     \sum_{i\in B}\mu(c_i^L+c_i^R)=o(n^2\gamma).
         \quad}                                                     \tag{7}
$$
这里 $\gamma=L^{\mathsf T}K R$，两端间距为 $n$。确实在 $B$ 内删去首末各一层，对只读剩余层的测试应用 (4)、Cauchy 和 (6)，其负一次范数平方分别至多为左侧相应和的常数倍。用所引文 (1) 即得第一式。第二式由 (4) 和所引文 (6) 给出。

还有
$$
   0\le\langle c_i^L\rangle_r
          =b^{-1}\langle T_i\rangle_r\le 1/b ,
            \qquad
   0\le\langle c_i^R\rangle_r
          =b^{-1}\langle U_i\rangle_r\le 1/b .
$$
所以 (7) 第一式中两个平方还可以同时改成给定半径后的方向方差。这个问题完全不涉及 $Y$ 的符号。与只用一根实轴 $T$ 解 (1) 相比，$d\ge2$ 允许在球面上消去本点的方向振荡，其余点方向造成的二阶矩仍须控制。
