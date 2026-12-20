# 最近邻能量与三维体磁化起点

对三维最近邻零场、单位球面、整数 $N\ge2$ 的铁磁模型，记 $G_0$ 为每条格边权一的正 Laplace 算子在原点的格林核。记 $m_*(\beta)$ 为平移不变 Gibbs 态中最大的磁化长度，$\beta_{\rm ord}=\inf\{\beta>0:m_*(\beta)>0\}$。以下为研究推导，待独立复核。

## 结论

通过将[球谐反射代价](port-rp.md)与同一周期立方体上的最近邻点积联立，有
$$
   \boxed{\qquad
       \beta_{\rm ord}<G_0(N-1/10)\quad(N\ge2),\qquad
       \beta_{\rm ord}<0.48\quad(N=2).
   \qquad}                                                            \tag{1}
$$
所有有限小数均表示有理数。这里仅以上述定义为准，不预设有序温区的连通性。

## 两个读数用同一个次数分布

在任一偶周期立方体上取无向边 $xy$。令 $g=\langle s_x\cdot s_y\rangle$，$b$ 为[分量求和后的精确边代价 (5)](port-rp.md#计算边代价)。由对称性，它们不依赖边。若对每个周期立方体有统一上界 $b\le b_*<1/G_0$，则 $m_*(\beta)>0$，理由与[周期红外界取迹 (6)](port-rp.md#三维体磁化起点的上界)相同。

首先有
$$
                           g+b/6\ge1 .                                \tag{2}
$$
事实上以实际的 $b$ 作为点积核在非常数子空间的红外系数。将矩阵界与正 Laplace 算子相乘后取迹，左侧为 $6|\Lambda|(1-g)$，右侧为 $b(|\Lambda|-1)$。

记 $t_l$ 为单边球面核 $\exp(\beta s\cdot s')$ 在第 $l$ 次球谐上的特征值，$a_l$ 为删去该边后外部两端核的特征值除以其常数特征值。由[两端图级数](port-arc.md#两端核在反向点的展开)，$1=a_0\ge a_1\ge a_2\ge\cdots\ge0$。置
$$
  c_l=\binom{l+N-2}l,\qquad c_{-1}=0,\qquad d_l=c_l+c_{l-1},\qquad
  p_l=\frac{d_l t_l a_l}{\sum_{m\ge0} d_m t_m a_m}.
$$
以 $L$ 表示按 $p_l$ 取值的非负整数。记 $r_n=r_n(\beta)$ 为 $n$ 分量时的单边点积期望，$r=r_N$，并置
$$
  D_l=1/r_{N+2l}-r_{N+2l},\qquad
  A_l=\frac{c_lD_l-c_{l-1}D_{l-1}}{d_l},\qquad
  e_l=l/\beta+r_{N+2l},
$$
其中 $c_{-1}D_{-1}=0$。则
$$
                    b=\mathbb E A_L,\qquad g=\mathbb E e_L.           \tag{3}
$$
第一式是边代价公式。第二式将该边的单独强度求导，其他边固定，利用 $t_l'/t_l=e_l$，见[球谐转移](port-cycle.md#球谐转移)。

## 边代价的定量下降

令 $\Delta_n=\beta(r_n-r_{n+2})$。由单边递推，
$$
    \beta D_l=N+2l-\Delta_{N+2l},\qquad
       \Delta_n=r_n r_{n+2}(2-\Delta_{n+2}),\qquad
       0<\Delta_n<1 .
$$
最后的上界也可由[单边系数界 (2)](port-rp.md#结论)得到。还有
$$
               1>\frac{\Delta_{n+2}}{\Delta_n}>\frac{n}{n+4}.           \tag{4}
$$
为证首个不等号，考虑 $r_n-2r_{n+2}+r_{n+4}$ 关于 $\beta$ 的函数。近零时 $r_j\sim\beta/j$，故该差为正。若有首次零点，则在该点
$r_n-r_{n+2}=r_{n+2}-r_{n+4}=\eta>0$。
由单边微分方程 $r_j'=1-(j-1)r_j/\beta-r_j^2$，该差的导数为
$2\eta(2/\beta-\eta)>0$，与首次零点矛盾。再由
$r_{n+2}/r_n=(n+\beta r_{n+2})/(n+2+\beta r_{n+4})>n/(n+2)$，
取 $\Delta$ 递推式的相邻比，即得 (4) 下界。

令 $n=N+2l$，$l\ge1$。由 (4) 相乘，
$$
 \Delta_N-\Delta_n
   <\Delta_N\left(1-\frac{N(N+2)}{n(n+2)}\right)
   \le\frac{4l}{n+2}\Delta_N,\qquad
 \Delta_{n-2}-\Delta_n<\frac{4}{n+2}\Delta_N.
$$
由于 $c_l/d_l=(N+l-2)/(n-2)$，直接代入得
$$
 \begin{aligned}
 \beta(D_0-A_l)
   &=\frac{2l(1-\Delta_N)-(N-2)(\Delta_N-\Delta_n)
                           -l(\Delta_{n-2}-\Delta_n)}{n-2}\\
   &\ge \frac{2l}{N+2l-2}\,(1-K_N\Delta_N),\qquad
              K_N=1+\frac{2(N-1)}{N+4}.
 \end{aligned}                                                         \tag{5}
$$

下面只在 $1-K_N\Delta_N>0$ 的范围应用 (5)。由 $a_l$ 不增及 $r_{N+2l}\le\beta/(N+2l)$，对 $l\ge1$ 有
$$
          (l+1)p_{l+1}\le \beta\frac{l+N-2}{2l+N-2}p_l
                        \le \beta(1-1/N)p_l .
$$
故 $\mathbb E L^2\le[1+\beta(1-1/N)]\mathbb E L$。由 (3) 有 $\mathbb E L\ge\beta(g-r)$。按 $l p_l$ 的归一化权重使用 Jensen，
$$
 \mathbb E\left[\frac{2L}{N+2L-2}\mathbf1_{L\ge1}\right]
        \ge \frac{2\mathbb E L}{N+2\beta(1-1/N)} .
$$
$L=0$ 处约定为零，若 $\mathbb E L=0$ 则直接成立。联立 (2)、(3)、(5)，得
$$
 \boxed{\qquad
        \beta b\le N-\Delta_N
              -(1-K_N\Delta_N)
                  \frac{2\beta(1-r-b/6)}{N+2\beta(1-1/N)} .
 \qquad}                                                              \tag{6}
$$
因此，只要
$$
 \frac{\beta}{G_0}>
      N-\Delta_N-(1-K_N\Delta_N)\rho_N,
        \qquad
 \rho_N=\frac{2\beta(1-r-1/(6G_0))}{N+2\beta(1-1/N)},                    \tag{7}
$$
就有统一的 $b_*<1/G_0$。确实将 (6) 右侧的 $b$ 移到左侧，系数仍严格正。

## 格林核区间

用到的数值范围为
$$
                     0.2527<G_0<1.517281/6<0.2529 .
$$
上界见[格点 Green 迹的整数和与余项](../../ising-ii/random.md#三维磁化起点在严格收缩区内)。同一整数和给出前 $401$ 项大于 $1.49307$，即
$$
  10^5\sum_{j=0}^{400}36^{400-j}\binom{2j}j
                \sum_{i=0}^j\binom ji^2\binom{2i}i >149307\cdot36^{400}.
$$
这里各项除以 $36^{400}$ 后为三维简单随机游走第 $2j$ 步的回原点概率。为估计余项下界，令 $p(k)=\sum_{i=1}^3\cos(k_i)/3$。在半径 $\sqrt6$ 的球内有 $p(k)\ge1-|k|^2/6$，另取该球按 $(\pi,\pi,\pi)$ 平移后的周期像，两个球不交且给同样积分。于是对 $j>400$ 的 $p(k)^{2j}$ 归一积分求和，得到余项至少为
$$
   \frac{3\sqrt6}{\pi^2}\int_0^1
              \frac{t^{1/2}(1-t)^{802}}{1-(1-t)^2}\,dt
   \ge \frac{3\sqrt6}{2\pi^2} \mathrm B(1/2,803)>0.0232 .
$$
最后用 $\mathrm B(1/2,803)=2\prod_{k=1}^{802}2k/(2k+1)>0.06255$，
$\pi<22/7$ 和 $\sqrt6>2.449$ 即可。因 $6G_0$ 等于全部回原点概率之和，得到所需下界。

## 统一的维数估计

取 $N\ge3$ 和 $\beta=G_0(N-1/10)$。有 $r<\beta/N<0.253$，故 $\Delta_N<2r^2$ 保证 $1-K_N\Delta_N>0$。只需在 (7) 证明
$$
                  \Delta_N+(1-K_N\Delta_N)\rho_N>0.1.                  \tag{8}
$$
先处理 $N\ge6$。置 $x=\beta/N$，则 $0.248<x<0.253$，单边递推给出
$$
     0.233<\frac{x}{1+x^2}<r
       <\frac{x}{1+x^2 \frac{N}{N+2}/(1+x^2)}<0.243.
$$
因此
$$
    \Delta_N>2 r^2\frac{N}{N+2}(1-r^2)>0.076,\qquad
    \rho_N>\frac{2\cdot0.248}{1+2\cdot0.248}
                     (1-0.243-0.66)>0.032 .
$$
因 $K_N<3$，(8) 左侧至少为
$0.076+(1-3\cdot0.076)0.032=0.100704$。

对 $N=3,4,5$，令 $v=0.2527(N-1/10)$，$w=0.2529(N-1/10)$，取
$$
   r_- = \frac{v}{N+w^2/(N+2)},\qquad
   r_+ = \frac{w}{N+v^2/(N+2+w^2/(N+4))}.
$$
则 $r_-<r<r_+$，并且
$$
  \Delta_N> 2r_-\frac{v}{N+2+w^2/(N+4)}
            \left(1-\frac{w^2}{(N+2)(N+4)}\right),
        \qquad
  \rho_N>\frac{2v(1-r_+-1/(6\cdot0.2527))}
                       {N+2v(1-1/N)} .
$$
这是由单边递推和 $\Delta_{N+2}<2r_{N+2}r_{N+4}$ 得到的有理式。代入的严格下界如下。

| $N$ | $\Delta_N$ | $\rho_N$ |
|---:|---:|---:|
| 3 | 0.0670 | 0.0384 |
| 4 | 0.0746 | 0.0371 |
| 5 | 0.0799 | 0.0364 |

先用 $\rho_N$ 的下界，再代入 $\Delta_N$ 下界，三行均给出 (8)。于是 (7) 严格成立，在稍小的 $\beta$ 时仍成立。由此证明了 (1) 的 $N\ge3$ 部分。

## 圆周自旋

令 $N=2$，$\beta=0.48$。由
$$
           t_l=I_l(\beta)=\sum_{j\ge0}
                         \frac{(0.24)^{l+2j}}{j!(l+j)!}
$$
得 $0.23334<r<0.23335$，$4.0521<D_0<4.0522$。直接取 $l=0,1$，保留 $0\le j\le5$，余和用首个省略项的 $1.01$ 倍控制即可。对 $l\ge1$，(5) 给
$$
           A_l\le(1+\Delta_2/3)/\beta <2.125,
                 \qquad \Delta_2=2-\beta D_0.
$$
利用 [XY 两端图的 Fourier 递减比](../../os/terminal.md#两个方向的比较)，有 $a_l\le a_1^l$。另一方面
$t_l/t_0\le (0.24)^l/l!$，$e_l\le 25l/12+0.24/(l+1)$。

现证 $a_1>0.12$。若不然，(2) 乘以正的归一化分母再除以 $t_0$，得
$$
  0\le r+D_0/6-1+
       2\sum_{l\ge1}(t_l/t_0)a_l(e_l+A_l/6-1).
$$
令 $u=0.24\cdot0.12$。按 $l=0,1,2,\ge3$ 分开，右端至多为
$$
 \begin{aligned}
    &0.23335+4.0522/6-1\\
    &\quad+2\cdot0.23335\cdot0.12(25/12+0.12+2.125/6-1)\\
    &\quad+u^2(50/12+0.08+2.125/6-1)
                 +\frac{25u^3}{12(1-u/3)}
       <-0.001 .
 \end{aligned}
$$
尾项只用 $e_l+A_l/6-1\le25l/12$。这给出矛盾。

于是 $p_0\le(1+2r a_1)^{-1}$，代价满足
$$
    b<2.125+\frac{4.0522-2.125}{1+2\cdot0.23334\cdot0.12}
                 <3.95<1/G_0 .
$$
这里所有数值比较均有严格余量，用稍小的 $\beta$ 仍可作同样比较，故 $\beta_{\rm ord}<0.48$。又 $1.9 G_0>0.48$，完成 (1)。

本页使用球谐代价本身，不需要[方片上的额外修正](port-plaquette.md)。周期边的外核次数单调只在同一有限周期图上使用，并没有假定所有无限体积态都有该性质。
