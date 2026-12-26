# 正场检验失效时任意长的齐次柱

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限 W](../normalization.md)及[标准柱曲率界 H](../../os/vector/twist.md)。令 $a_R=\sqrt{G_\infty(0,R e_1)}$，$H_R=1/(R^3 a_R)$，$D_R=[-6R,6R]^2\cap\mathbb Z^2$。对 $n\ge2$，取自由柱
$$
              \Lambda_{R,n}=[1,n]\times D_R .
$$
两组纵场 $u,v$ 分别为第一层、末层上的 $\beta_\chi$，这与在第 $0,n+1$ 层全钉正等价。纵向为内部 $X$ 分量，$Y$ 为横色。给每点再加齐次纵场 $b\ge0$，置
$$
           T_R(n;b)=\sum_{x,y}u_xv_y E_{u+v+b}[Y_xY_y].
$$
若[正场检验 U](../winding/replace.md#正场混合压强与任意多同号腿的硬端替换)失效，则对任意 $z_i\to+\infty$ 可取 $R_i\to\infty$，沿这一列对**全部** $n\ge4R_i-1$ 同时有
$$
 \boxed{\qquad T_{R_i}(n;z_i H_{R_i})
                      \ge c\exp(-C n/R_i).\qquad}                    \tag{1}
$$
常数不依赖 $i,n,z_i$。这里先构造一列宽度，不声称可预先指定所有宽度。

## 从一个自由环到一根方柱

写 $F(A,B\mid w)$ 为在背景纵场 $w$ 下，将两组互不交的角全钉正的混合对数密度。两端以有限非负场近似时同样用 $F$。由 Ginibre 第二不等式，$F$ 随两端各自的场强或硬支撑增加而不减。背景场的增减另行处理。

U 失效时，选定统一的小 $\delta>0$，对每个给定的 $z=z_i$，在任意大的 $R=R_i$ 可令
$$
      F(I_R,\partial Q_{8R}\mid w)\ge\delta,\qquad
          w=z H_R\mathbf1_{Q_{6R}\setminus Q_{2R}}
$$
在该检验的自由环 $Q_{8R}\setminus Q_{\lfloor R/8\rfloor}$ 上成立。把第二端扩到 $\partial Q_{6R}$ 及更外全部点。由给定 $\partial Q_{6R}$ 后内外独立，$F$ 只须第二端的这一个壳。再删掉更外部，$I_R$ 在壳全正时的条件密度不变，其无条件的全正密度由 Ginibre 只减，故在截短后的自由环仍有
$$
                          F(I_R,\partial Q_{6R}\mid w)\ge\delta .
$$

将壳分成六面，棱角只算一次。把每面的硬钉按相同的大有限场逼近，逐面望远镜。至少有一面 $B$，其背景是 $w$ 加上此前各面的场，与 $I_R$ 的混合压强至少 $\delta/12$。可先固定 $R$ 及逼近精度，使未分片的有限场压强至少 $\delta/2$。经有号坐标置换取 $B$ 在 $x_1=6R$。将第一端扩至 $x_1\le 2R$ 在环内的全部点，第二端扩至完整的 $x_1=6R$ 一面，都加到任意大的强度。用[正背景的混合压强界 (2)](../risk/background.md#已有正场时垂直端的混合压强和单轴真表)，所得 $F$ 至多为这两端场的横向响应乘 $2\log2$。在响应中可去掉此前各面的场，因横向核随非负场减弱只增；此步在两端送硬以前使用，允许此前各面的场和目前端点重叠。也可同时撤去 $w$ 在两硬端上的部分。送硬以后，中间正好留下 $4R-1$ 层完整柱，每层均有齐次场 $z H_R$，两端作用在柱内的边给出 $u,v$。横向响应的极限可先对两组端角作相对偏转，切换积分变量后只微分界面键，见[指定混合曲率](../screen/ground.md#先把背景钉住)。于是
$$
                 T_R(4R-1;z H_R)\ge\delta/(24\log 2).              \tag{2}
$$

## 归一化的端面代价

固定 $R$ 充分大和任意 $b\ge0$。一层角为 $\varphi$，以乘积 Haar 测度作基准，写
$$
 \begin{aligned}
   V(\varphi)&=\beta_\chi\sum_{i\sim j\ {\rm 层内}}
                        \cos(\varphi_i-\varphi_j)
                        +b\sum_i\cos\varphi_i,\\
   v_0(\varphi)&=e^{V(\varphi)/2},\qquad
   f_\alpha(\varphi)=v_0(\varphi)
                   \exp\!\left(\beta_\chi\sum_i\cos(\varphi_i-\alpha)\right),\\
   S(\varphi,\psi)&=v_0(\varphi)
              \exp\!\left(\beta_\chi\sum_i\cos(\varphi_i-\psi_i)\right)
                                                   v_0(\psi).
 \end{aligned}
$$
$S$ 是紧、自伴、半正定且核严格正的算子。半正定由中间卷积因子的非负 Fourier 系数。最大特征值 $\rho>0$ 简单，因 Rayleigh 极大化时符号变化可用绝对值严格改进。以 $\Omega$ 表正的单位首向量，$A=S/\rho$，$f=f_0,\ g=\partial_\alpha f_\alpha|_{\alpha=0}$。相同角度反射使一次导数的期望为零，两端混合导数给
$$
 \begin{aligned}
   T_R(n;b)&=\frac{(g,A^{n-1}g)}{e_n},\\
   e_n&=(f,A^{n-1} f),\qquad
   b_n=(v_0,A^{n-1}v_0),\qquad c_n=(f,A^{n-1}v_0).
 \end{aligned}
$$

对 $n\ge2R-1$，有
$$
          (f,\Omega)^2\le e_n\le C (f,\Omega)^2,\qquad
                       T_R(n;b)\le C .                              \tag{3}
$$
所有常数与 $R,n,b$ 无关。响应在去掉 $b$ 后只增。两面分离固定正比例或更多，按[接线分片](../../lee/series.md#串联与分片)及[柱曲率 H](../../os/vector/twist.md#把三维环带压到一个标准柱体)有统一上界。具体可将一面切成固定座小方片，每片直径至多 $R/16$，另一面在每片半径 $R/8$ 的同心四倍盒外，补原图、扩大接线后即用 H。同样的上界适用于直接钉住首末层。由正背景的混合压强界得
$$
                    e_n b_n\le C c_n^2 .
$$
又 $c_n/b_n$ 是自由柱中第一面附加场的指数均值。按 Ginibre 在远端加层只增，故至多为 $(f,\Omega)/(v_0,\Omega)$。

说明 $b_n\le C(v_0,\Omega)^2$。在长 $n$ 的自由柱两端各接 $m$ 层，分别积分掉，给首末层非负函数 $L(\varphi_1)$ 与 $J(\varphi_n)$，都具有非负 Fourier 系数。以 $E$ 表原长 $n$ 自由柱的期望，有
$$
       \frac{b_n b_{n+2m}}{b_{n+m}^2}
       =\frac{E[LJ]}{E[L]E[J]}
       \le\frac{E[L\mid\varphi_n=0]}{E[L]}
       \le\frac{p(\varphi_1=0,\varphi_n=0)}
               {p(\varphi_1=0)p(\varphi_n=0)}
       \le C .
$$
其中 $p$ 是原柱的 Haar 密度。第一次用[任意角与全正比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)逐项上盖 $E[L\mid\varphi_n]$，第二次按 Bayes 将分式写成在 $L$ 倾斜后 $\varphi_n=0$ 的相对密度，给定 $\varphi_1$ 后再按全正上盖。硬角密度可先用有限场逼近。最后一步即上述两面压强界。令 $m\to\infty$ 得到所称 $b_n$ 上界。合并得 $e_n$ 上界，谱正性给下界。

## 延长柱体

$d_n=(g,A^{n-1}g)>0$ 关于 $n$ 对数凸，$g$ 非零且各个 Bessel 系数严格正。对 (2) 的 $R_i,b=z_i H_{R_i}$，取 $n_0=2R_i-1,n_1=4R_i-1$，则 $d_{n_1}\ge c(f,\Omega)^2$，$d_{n_0}\le C(f,\Omega)^2$。故对 $n\ge n_1$，
$$
          d_n\ge d_{n_1}
             \left(\frac{d_{n_1}}{d_{n_0}}\right)^{(n-n_1)/(n_1-n_0)} .
$$
除以 (3) 即得 (1)。这一步不需要在柱内选择中间端面上的磁预测。

最后，$T_R(n;b)$ 可以直接理解为无中间场时两端真实横路的一个下界，见[沿路增场的因子](../screening/layer.md#在一层内逐窗加场)。若要把 (1) 用于总时间趋零的开路，仍须限制在与两硬面保持正宽间隔的中段。不同半径的柱如何拼成逐层变宽的管，也没有由本页解决。
