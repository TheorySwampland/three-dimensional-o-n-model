# 无迹二次插入允许换成两点核

**研究推导，待复核。** 先取任意有限图、零场、单位球面 $s_i$、非负铁磁边和固定有限 $N\ge3$。记 $G_{ij}=\langle s_i^1 s_j^1\rangle$，$H$ 为任意实对称逐项非负矩阵，可以有对角。置
$$
       B=\operatorname{tr}(H G H G),\qquad
       A_T(H)=\sum_{ij} H_{ij}\,s_i^{\mathsf T}T s_j .
$$
若 $T$ 实对称无迹，$\|T\|_{\rm op}\le1$，则
$$
            \boxed{\qquad \|A_T(H)\|_p\le C_N p\sqrt B
                              \quad(1\le p<\infty).\qquad}          \tag{1}
$$
这一估计把[对角无迹场](../../large-charge/tensorpressure.md#控制倾斜后的平方和)的压强方法用在两点间的作用。用处是将一枚时间切口拆在相隔固定格距的两点，仍有足够的指数矩。

## 两根正轴及两根负轴

$N\ge4$ 时，取正交的四根实轴 $X,Z,Y,U$，也用这些字母表示全部点上的实际自旋分量。令
$$
      A=X^{\mathsf T}H X+Z^{\mathsf T}H Z
                         -Y^{\mathsf T}H Y-U^{\mathsf T}H U .
$$
在 $e^{t A}$ 下写 $\langle\cdot\rangle_t$，$t\ge0$，$G_t(i,j)=\langle X_i X_j\rangle_t$。完全展开新增作用，每个新增因子的颜色矩阵为 $T_0=\operatorname{diag}(1,1,-1,-1,0,\ldots)$。每个含新因子的闭圈权为 $\operatorname{tr} T_0^\ell$，偶数时为四，奇数时为零。因此余圈均无负号，$G_t$ 逐项非负。沿仅一根 $Y$ 色路将其改为 $Z$ 色路可得
$$
      \left|\langle X_iY_j X_kY_l\rangle_t\right|
                      \le\langle X_iZ_j X_kZ_l\rangle_t .
$$
这是先给出每个开链的端点配对再作比较，未要求负轴上的实际总边强非负。

正轴平面仍可用[同号荷源稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)，因为每条边在其它各轴的总强度之模不超过正轴的总强度，新增对角用球长一改写为常数与正轴外的负二次作用。记 $z=X+\mathrm i Z$。取 $p\ge0$，同号 Rayleigh 给
$$
          \tfrac12\langle z_i z_j\bar z_p^2\rangle_t
                                   \le 4 G_t(i,p)G_t(j,p).
$$
在左边只保留 $p=\delta_k+r\delta_l$ 的一次 $r$ 项，再优化 $r>0$。平面中每个允许的端点配对权非负，故得
$$
       0\le \langle X_iZ_j X_kZ_l\rangle_t
            \le C\big(G_t(i,k)G_t(j,l)+G_t(i,l)G_t(j,k)\big).
$$
按三种端点分组相加，同轴四点也有带绝对常数的 Wick 上界。

记 $P(t)=\log\langle e^{tA}\rangle$，$B_t=\operatorname{tr}(H G_t H G_t)$。对 $X,Y$ 作同时旋转 $\partial Y=X,\ \partial X=-Y$，在 $X^{\mathsf T}H Y\,e^{t A}$ 上取导，有
$$
           0\le P'(t)=8t\,\langle (X^{\mathsf T}H Y)^2\rangle_t
                      \le C t B_t .
$$
又 $B_t'=2\operatorname{Cov}_t(X^{\mathsf T}H G_t H X,A)$，上面的同轴四点界给
$$
       \left\langle (X^{\mathsf T}H G_t H X)^2\right\rangle_t
          \le C\left(B_t^2+\operatorname{tr}((H G_t)^4)\right)
          \le C' B_t^2 ,
$$
末步用 $G_t^{1/2}H G_t^{1/2}$ 实对称。若 $H\ne0$ 则 $B_t>0$，由 Cauchy 得
$$
       \left|\log(B_t/B)\right|\le C\sqrt{t P'(t)}
                                             \le C't\sqrt{B_t}.
$$
考察首次达到 $2B$ 的时刻，在 $t\sqrt B\le c$ 上得到 $P(t)\le C t^2 B$。交换两对轴即有另一侧。旋转后的 $T_0$ 张成全部无迹实对称矩阵。确实交换一根正轴和一根负轴后相减得到任意两轴的平方差，旋转给出非对角。用固定有限组这样的矩阵线性表示即得 (1)。

$N=3$ 时，对 $X^{\mathsf T}H Y$ 的偶次用[两个实色的 Wick 界](../../os/vector/cluster.md#常数-1-的范围)逐项控制成两份协方差为 $G$ 的独立高斯表。高斯量分布为 $\sum_j d_j\xi_j\eta_j$，其中 $d_j$ 是 $G^{1/2}H G^{1/2}$ 的特征值，$\xi,\eta$ 是独立标准正态表，$\sum d_j^2=B$。高斯矩母函数 $\prod_j(1-t^2d_j^2)^{-1/2}$ 在 $|t|\sqrt B\le1/2$ 时有界，再用旋转即得 (1)。

## 两份表各有一对特殊端

以下用[远壳比较](../arrival/ring.md#结论)的三维最近邻、固定有限 $N\ge3$、周期磁化率端点 $\beta_*$、W 及其余条件，内尺度 $L$，$g=g_L$，用 $V=2G$ 作一条普通路的二点单位。$F=[f]_L$ 为内尺度光滑概率窗，$W$ 为 $V(o,W)=\sqrt g$ 的光滑远窗。外壳表 $v^{(k)}$ 同该页，$k$ 固定在格距极限以前。置
$$
        \lambda_i=\frac{v^{(k)}(i/L)}{L^3 b_L},\qquad
        H=\tfrac12\sum_i\lambda_i
                (\delta_i\delta_{i+a}^{\mathsf T}
                        +\delta_{i+a}\delta_i^{\mathsf T})
$$
其中 $a$ 为任一**固定**格移。另取
$$
           D=\sum_i\lambda_i(\delta_i+\delta_{i+a})
                                    (\delta_i+\delta_{i+a})^{\mathsf T}.
$$
两矩阵的 $\operatorname{tr}(H G H G),\operatorname{tr}(D G D G)$ 在格距上极限均至多为 $C/k$。确实平方核有一致可积性，固定格移不改变极限，之后用[远壳的平方积分](../arrival/ring.md#单臂与交叉项的二阶极限)。下面在每个固定 $k$ 下都可直接要求这两项至多 $2C/k$，先取充分大的内外尺度再取充分大的偶周期图。

取两份独立的表，撇号表示第二份。令 $X,Y$ 为正交的实际色，$J=(X+Y)/\sqrt2$，写
$$
        A=X^{\mathsf T}H Y+Y^{\mathsf T}H X,\qquad
                         B_*=J^{\mathsf T}D J'.
$$
每份表的特殊腿为 $\sqrt2 X_F$ 和 $\sqrt2 Z_W$，其中 $Z$ 可取 $X$ 或 $Y$，两份可各自选择。对 $m,m',n\ge0$，$p=m+m'+n$，有
$$
 \boxed{\quad
   0\le\left\langle 4 X_F Z_W X'_F Z'_{W} A^m (A')^{m'} B_*^n\right\rangle
                   \le C_k\,p!\,(C/\sqrt k)^p .
    \quad}                                                        \tag{2}
$$
同样允许只用一份表、$n=m'=0$。$C_k$ 不随 $p$ 改变，底数里的 $C$ 与 $k$ 无关。这里的矩都是未改图真空矩。

非负性由实色逐项展开。为证上界，令 $K=(X-Y)/\sqrt2$，$z=J+\mathrm i K$，于是 $A=\operatorname{Re}(z^{\mathsf T}H z)$。将特殊腿和 $J$ 换成 $z,\bar z$ 的线性组合，特殊腿系数取模放大，其余系数全非负。按[特殊腿抽取](../arrival/ring.md#先在相邻壳上放大指数)在两份表上分别作[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)，至多抽四次。每次抽一枚特殊腿及一个异号伙伴，取伙伴及交换的损失合计至多 $C^{p+1}$。未碰到的整份因子重新合并成 $A,A',B_*$ 的幂，至多四个不完整因子则是单线性磁窗或常数。

确实，特殊腿彼此相接只付 $V(F,W)=O(1)$。对固定 $k$，两矩阵在固定定标盒内，总和 $O_k(1/g)$，各行各列和 $O_k(1/(L^3g))$，而在支撑内 $V(i,F),V(i,W)\lesssim_k\sqrt g$。整枚因子被两次抽去只付 $O_k(1)$。剩余线性窗的系数至多为 $C_k/(L^3\sqrt g)$，固定阶矩由普通磁窗上界。未碰到的幂用 Hölder，再用 (1) 和[两份表重叠 (1)](../reconnect/overlap.md#加上两层之间的铁磁边)，每枚因子至多付 $C(p+1)/\sqrt k$。固定至多四枚因子损失的 $k$ 次幂并入 $C_k$。用 $(p+1)^p\le e^{p+1}p!$ 即得 (2)。
