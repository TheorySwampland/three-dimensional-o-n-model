# 三维无序 XY 二点函数的全方向 Ornstein–Zernike 渐近

**研究定理，推导待复核。** 取格距一，三维最近邻零场自由 XY，固定 $0<b<\beta_\chi$。记 $G(x)=\langle s_0\cdot s_x\rangle_b$，$\xi=\xi_b$ 为[方向范数](wulff.md)。不加临界曲率、近高温小参数或预设的层谱隙。设 $\mathcal K$ 为 $\xi$ 的对偶单位球。则

* $\partial\mathcal K$ 为实解析曲面，第二基本型定号且处处非退化。$\xi$ 在原点外实解析，Hessian 在径向以外正定，即核恰为径向，单位球的第二基本型亦非退化。
* 存在单位球面上的正实解析函数 $c_b$，使
$$
      \boxed{\qquad
              G(x)=\frac{c_b(x/|x|)}{|x|}\,e^{-\xi(x)}
                            \left(1+O_b(|x|^{-1})\right) .
           \qquad}                                                  \tag{1}
$$
误差对所有格方向同时成立。
* 对每根格轴的单磁层谱，在零横动量的一个邻域内有孤立、具有实解析色散和严格正谱重的首原子。它与剩余单磁谱的间距在该邻域有共同正下界。这里不声称整个带电 Hilbert 空间在原子以上都没有不可见谱。以下所有邻域和常数均可依赖 $b$。

## 收敛域和支撑点

写 $\widehat f(z)=\sum_x e^{z\cdot x} f(x)$。对每个 $a\in\partial\mathcal K$，用[一次层](landmark.md)及[非负再生分解 (5)–(6)](renewal.md#四个解析级数)，取该点的局部高度 $s(x)=\sigma\cdot x$。记
$$
               K=A*D,\qquad R_0=B*D*C,\qquad
               E_0=E+\mathbf1_{\{s<0\}}G .
$$
$K,R_0$ 支在 $s\ge1$，这三份核均在 $a$ 附近绝对指数可和。对实 $z$ 在该邻域，由非负性及 $\widehat R_0(z)>0$，
$$
       \widehat G(z)<\infty\ \Longleftrightarrow\
                         \widehat K(z)<1,\qquad
       \widehat G(z)=\widehat E_0(z)+
                 \frac{\widehat R_0(z)}{1-\widehat K(z)}
                         \quad(\widehat K(z)<1).                   \tag{2}
$$
$\mathcal K$ 内部有收敛，由 $G(x)\le e^{-\xi(x)}$；外部必发散，由[每个格方向的指数率](wulff.md#同一方向范数)在严格分离的一根整数射线上即知。故边界在此邻域中恰为 $\widehat K=1$。确实边界值由连续性为一，而 $\partial_\sigma\widehat K>0$，等值面一侧收敛，另一侧发散，各等值点都在两侧闭包内。

$K$ 的支撑生成整个格群。确实在中段用一枚零步段，随后选任一根正高度步，故每个 $\sigma_i\ne0$ 对应的 $\sigma_i e_i$ 都在支撑内。若 $\sigma_j=0$，则可在同一高度先走一步 $e_j$ 再选上述任一正高度步。两种中段内部均无一次层，权严格为正。取差即得 $e_j$。所以
$$
               D^2\widehat K(a)=\sum_x e^{a\cdot x} K(x)\,x x^\top
$$
正定。由解析隐函数定理得到 $\partial\mathcal K$ 的实解析性和严格正曲率。这也排除同一支撑平面上有两点，因为两者间的线段将整个在边界上。由紧凸性，每个单位方向 $v$ 恰有一个支撑点 $a(v)$。法向映射微分可逆，故 $a(v)$ 实解析，$\xi(x)=a(x/|x|)\cdot x$，$\nabla\xi(x)=a(x/|x|)$。严格正曲率的逆给出所述 Hessian 性质。这里每个局部仍用在初始支撑点上选定的同一 $\sigma$。

## 两个横向 Fourier 变量

以 $\sigma$ 为第一行补成整可逆矩阵，另两行记作 $T$，从而 $x\longleftrightarrow (s(x),T x)\in\mathbb Z\times\mathbb Z^2$ 双射。在固定支撑点 $a$ 及其小边界邻域，用概率
$$
            \Pr_a(X=x)=K(x)e^{a\cdot x},\quad
            D_1=s(X)\ge1,\quad D'=T X .
$$
置
$$
   P_a(w,p)=\mathbb E_a w^{D_1} e^{\mathrm i p\cdot D'},\quad
    R_a(w,p)=\sum_x e^{a\cdot x}R_0(x) w^{s(x)}e^{\mathrm i p\cdot T x},
$$
$E_a$ 对 $E$ 作同一定义，只取非负高度的无再生块。三者在 $|w|\le1+\epsilon$ 及实 $p$ 的固定复邻域解析，缩小常数后对局部 $a$ 一致。对 $|w|<1$，
$$
  \sum_{n\ge0}w^n\sum_{s(x)=n} e^{a\cdot x+\mathrm i p\cdot T x}G(x)
          =E_a(w,p)+\frac{R_a(w,p)}{1-P_a(w,p)}
                                                                    \tag{3}
$$
先取实 $p$。在 $|w|\le1$，$P_a(w,p)=1$ 只能有 $w=1,p=0\bmod 2\pi$，因为 $D_1\ge1$ 且取平均达到一要求支撑上每个相位都等于一，由整格生成性即得。这一处为简单零点，$\partial_w P_a(1,0)=\mathbb E_a D_1>0$。

由紧性和解析隐函数定理，在 $p=0$ 附近可令该根为 $w=e^{\lambda_a(p)}$，$\lambda_a(0)=0$。只有这一根在一个稍大于单位圆的固定盘中。减去对应主部后可在该盘取 Cauchy 估计。在任一固定小邻域以外的实 $p$，另取稍小的盘，分母无零点。因此存在 $\delta>0$ 使
$$
 \sum_{s(x)=n} e^{a\cdot x+\mathrm i p\cdot T x}G(x)
     =C_a(p)e^{-n\lambda_a(p)}+O(e^{-\delta n}),\qquad
     C_a(p)=\frac{R_a(e^{\lambda_a(p)},p)}
             {e^{\lambda_a(p)}\,\partial_w P_a(e^{\lambda_a(p)},p)}
                                                                    \tag{4}
$$
于零的小邻域成立，$C_a(0)>0$。该邻域以外仅需误差项，指数可再缩小。减主部得到的误差在零的小复邻域中亦可取同样的估计。所有局部常数可对 $a$ 的更小闭边界片统一。

直接微分 $\mathbb E_a e^{\lambda_a(p)D_1+\mathrm i p\cdot D'}=1$，给
$$
 \begin{aligned}
      v_a&=\mathbb E_a D'/\mathbb E_a D_1,\\
      \lambda_a(p)&=-\mathrm i v_a\cdot p
                            +\tfrac12 p^\top\Sigma_a p+O(|p|^3),\\
      \Sigma_a&=\frac{\mathbb E_a[(D'-v_a D_1)(D'-v_a D_1)^\top]}
                         {\mathbb E_a D_1}>0 .
 \end{aligned}                                                     \tag{5}
$$
正定仍由支撑张成三维。特别实 $p$ 足够小时 $\Re\lambda_a(p)\ge c|p|^2$。在任意 $x/|x|$ 的支撑点取 $a=a(x/|x|)$，$\mathbb E_a X=\nabla\widehat K(a)$ 正好沿 $x$。故 $n=s(x)\ge c'|x|$ 且 $T x=n v_a$。适用的 $a$ 用有限个上述图覆盖。

把 (4) 对横向变量反演。线性相位由 $T x=n v_a$ 消去；余下的积分在 $p=0$ 为正定高斯主项，
$$
      e^{\xi(x)}G(x)=
                \frac{C_a(0)}{2\pi n\sqrt{\det\Sigma_a}}
                               \big(1+O(n^{-1})\big).
$$
具体在 $|p|\le n^{-2/5}$ 换成 $u=\sqrt n\,p$，展开幅度至一次、相位至三次，$n^{-1/2}$ 项是奇函数，余项被 $C n^{-1}(1+|u|^8)e^{-c'|u|^2}$ 控制。其外用 (5) 及圆外的指数误差。于是 (1) 的系数在本图中为
$$
               c_b(v)=\frac{C_{a(v)}(0)}
                          {2\pi\,s(v)\sqrt{\det\Sigma_{a(v)}}}.
$$
该式局部实解析，在重叠图上因格方向稠密及渐近唯一而一致。以上没有用任意非格方向的转移算子。

## 零横动量邻域的孤立谱

取第一坐标为时间，$m=m_{\rm ax}(b)$。由 $\xi(x)\ge m|x|_\infty$ 及 $\xi(e_1)=m$，$a=m e_1$ 正是该轴的支撑点，此时 $s=x_1$。可取 $T x=x_\perp$。各块对横向坐标反射及交换对称，因原图权、切层及辅助连边均有这些对称性。故 (4) 的 $\lambda_a(p), C_a(p)$ 在实 $p$ 邻域为实偶函数。令 $E_b(p)=m+\lambda_a(p)$，则
$$
 \boxed{\qquad
   \sum_{x_\perp}e^{\mathrm i p\cdot x_\perp}G(n,x_\perp)
           = C_a(p)e^{-n E_b(p)}+O(e^{-(m+\delta)n}) .
       \qquad}                                                     \tag{6}
$$
$E_b(0)=m,\ C_a(0)>0$，$D^2 E_b(0)=\Sigma_a$ 为正标量矩阵。取小邻域使 $C_a(p)>0,\ E_b(p)<m+\delta/2$。由[单磁的层谱正性](../../../ising-to-o-n/work/infrared/scale.md#频率比较)，左边对每个 $p$ 都是 $[0,1]$ 上正测度的 $n$ 次矩。取 $n$ 次根，再除以首指数取极限，得其顶点 $e^{-E_b(p)}$ 恰有质量 $C_a(p)$。去掉此原子余下仍为正测度，故 (6) 使其支撑包含于 $[0,e^{-(m+\delta)}]$。零的任意较小横向邻域外，按 (4) 在原邻域余下部分用 $\Re\lambda_a\ge c|p|^2$，得到一致的严格高于 $m$ 的能量下界。

特别在零横动量，(6) 的 $C_a(0)$ 正是[整层原子](../mass/inversion.md#整层谱的原子)的权，本页给它与余谱之间的正间隙。未证明 $\delta$ 与 $m$ 的比值在趋临界时有正下界。沿临界变化的[角片和两尺度率](radius.md)因此仍需独立的尺度论证，不能直接使用 (1) 的余项。
