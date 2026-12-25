# 高斯记录的分部积分与普通开迹留下的余图

研究推导，待复核。对[逐层观测](slice.md)中的高斯记录，可以用普通单份开迹写出一个二分量共用的 Stein 核。它使整体旋转的分部积分只出现一阶导数。定量推论是，在临界闭温带的一组尺度上，将一根从远点到达观测面的普通链取出，留下的余图与原图即便只看平面上的含噪记录仍有一个幂次的矩比差距。这里用的是按普通桥平均后的余图律。

## 任意线性记录

有限铁磁 XY 图的自旋为 $s_v$，原键强 $J_{vw}$，写 $G(v,w)=\langle s_v\cdot s_w\rangle$。给任意实矩阵 $T=(T_{iv})$，取
$$
       Y_i=\sum_v T_{iv}s_v+W_i ,
$$
其中 $W_i$ 是独立标准二维高斯，与自旋独立，$Y$ 的律记为 $P$。对半径表 $0\le r_v\le1$，将全部作用和记录都用 $r_v s_v$ 替换 $s_v$，得 $P_r$。给 $v,w$ 取[含首尾时间的普通开迹测度](segment.md#纵向路径多出的指数) $d\Gamma_{vw}$，质量为 $G(v,w)$，各点原有时间一，耗去总时间 $\ell_u$ 后置 $r_u=\sqrt{1-\ell_u}$。记
$$
       G(v,w)P_{vw}=\int P_r\,d\Gamma_{vw}
$$
为关于整张记录的测度等式。下标 $v,w$ 表示对这两个端点的**全部路径**作混合。若两端不通，相应项当零。反转路径可知 $P_{vw}=P_{wv}$。

按分量 $a=1,2$ 写 $\partial_{ia}$ 为记录对应分量的导数。对有界光滑函数 $F$ 及有界一阶导数，
$$
 \boxed{\begin{aligned}
    \mathbb E[s_{v,a}F(Y)]
       &=\frac12\sum_{w,i} G(v,w)T_{iw}\,
                           \mathbb E_{P_{vw}}\partial_{ia}F,\\
    \mathbb E[Y_{i,a}F(Y)]
       &=\sum_j\mathbb E_P [K_{ij}(Y)\partial_{ja}F],\\
    K_{ij}&=\mathbf1_{i=j}+
          \frac12\sum_{v,w}T_{iv}T_{jw} G(v,w)\frac{dP_{vw}}{dP}.
 \end{aligned}}                                                       \tag{1}
$$
这是实对称矩阵，当 $T\ge0$ 时各项非负。未要求逐样本半正定。无噪声时第一式仍成立，但右端通常是奇异测度上的积分。

证明只需在第一式先测 $F=\exp(\mathrm i\sum_i t_i\cdot Y_i)$。高斯给两侧同一因子。对任意复场 $h_w\in\mathbb C^2$，有
$$
  \left\langle s_{v,a}\exp\sum_j h_j\cdot s_j\right\rangle
      =\tfrac12\sum_w h_{w,a}\int
              \left\langle\exp\sum_j h_j\cdot r_js_j\right\rangle_r
                                      d\Gamma_{vw}.
$$
实配对展开中 $v$ 的一枚外腿沿普通路径通向某枚场腿，整条路径的分量固定，终点在 $w$ 时给 $h_{w,a}$。确定终点腿的编号后消去一份场阶乘，所有未用腿都在余图中。具体地，在某点路径有 $k$ 次访问，原有 $m+k$ 对，将单点矩的配对权 $1/[2^{m+k}(m+k)!]$ 除以余图权 $1/(2^m m!)$，比值为 $2^{-k}$ 乘余半径的 $2m$ 次幂的时间单纯形积分。故每步给 $J/2$，终点另给 $1/2$，零步也一样。整个展开绝对收敛，取 $h_w=\mathrm i\sum_i T_{iw} t_i$ 即得。用 Fourier 反演先得光滑紧支撑版本，截断即得所述第一式。第二式再对高斯噪声分部。

这里用 $J$ 表示内空间中逆时针转九十度的阵，与有下标的键强分开。若 $F$ 是复值，二阶导数也有界，满足 $F(e^{tJ}Y)=e^{\mathrm i t}F(Y)$，则
$$
    \mathbb E_P |F|^2
       =\operatorname{Im}\mathbb E_P\sum_{i,j}
                  K_{ij}(J\nabla_j\bar F)\cdot\nabla_i F .           \tag{2}
$$
确实对旋转协变式求导，乘上 $\bar F$ 再用 (1)。含 Hessian 的项由 $K$ 对称、$J$ 反对称抵消。特别若 $T\ge0$，则
$$
      \mathbb E_P |F|^2
            \le\sum_{i,j}\mathbb E_P K_{ij}|\nabla_i F|^2 .
$$
第一式 (1) 还能直接测试远点的预测，不先求 $K$ 的行和。

## 一根桥在观测面上的密度

在[整层记录](slice.md#一道割面)中固定 $0<T_*<\infty$，$t\in[-T_*,T_*]$，截面 $D=[-A R,A R]^2\cap\mathbb Z^2$，$A$ 为固定充分大整数。令 $o=(0,0)$，$v_{i,-}=(k,i)$，$v_{i,+}=(k+1,i)$，$k=R,\ldots,2R$，取
$$
 Y_i=a s_{v_{i,-}}+b s_{v_{i,+}}+W_i,\qquad
       a=\sqrt\beta e^{-t},\quad b=\sqrt\beta e^t .
$$
用自由无限长柱的记录 $P=P_{k,t}$。对 $i\in D,\ \sigma\in\{-,+\}$ 置
$$
      H_{i,\sigma}(Y)=\frac{dP_{o,v_{i,\sigma}}}{dP}(Y).
$$
可先在自由有限柱上用 (1)，然后对两个固定端点及固定截面送柱长。为说明所用桥测度，有限柱普通路径触及远平面的概率至多为该镜面对称两对端点的点积乘积开根后除以原点积，见[触面估计](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)。固定截面下镜像二点指数衰减。固定有界区域内路径长度由该区域内箭头的阶乘尾控制，也可直接用路径时间积分中各点的阶乘。因而路径紧。固定有限路径、时间和半径，配分比与记录的联合极限只需固定窗自旋收敛。这说明 $P_{o,v}$ 的定义仍可沿用。每一固定截面上，高斯卷积前的记录有界，任意两种记录的密度比相对于 $P$ 有任意有限阶矩，常数可依赖截面。于是可以对各固定位置的预测使用 (1)。

记 $g(r)=G_{\mathbb Z^3}(r e_1)$，$p>1$ 取[严格幂](endpoint.md)的指数。$\operatorname{Av}$ 对 $k,t$ 均匀平均。对 $\beta_\chi\le\beta\le\beta_c$，在满足 $g(R)\le C_0 g(8R)$ 的全部二进尺度，有
$$
 \boxed{\qquad
   \operatorname{Av}\ \frac1{2|D|}\sum_{i,\sigma}
            \mathbb E_P (H_{i,\sigma}-1)^2
                     \ \ge\ \frac{c}{R g(R)}\ \ge\ c' R^{p-1}.
       \qquad}                                                       \tag{3}
$$
事实上对至少一半的 $(k,t)$，不用 $\operatorname{Av}$ 也有同样下界，常数可调整。$C_0$ 取充分大就有正下密度的尺度，因 $g(r)\gtrsim r^{-2}$，二进轴值的对数降幅总和至多为尺度指标的常数倍。

证明取 $F(Y)=\mathbb E[z_o\mid Y]$，$z_o=s_{o,1}+\mathrm i s_{o,2}$。它是有界光滑函数，固定截面时各固定阶导数有界。置 $M=\mathbb E_P |F|^2$，$B=\mathbb E_P|\nabla F|^2$。由[割面的积分恒等式 (1)、(2)](slice.md#一道割面)和[触面损失](slice.md#平面上有一个幂次差距)，
$$
     c g(R)\le M\le g(R),\qquad
     \operatorname{Av} (B/M)\le C/R .
$$
这里取合格尺度使柱上 $g_D(4R+2)\ge c g(8R)\ge c' g(R)$，故相邻割面望远镜只付常数。由 Markov 至少一半的 $(k,t)$ 有 $B\le C M/R$。另一方面以 (1) 第一式测试 $\bar F$，用 $G(o,v_{i,\sigma})\le g(R)$ 及 Cauchy 得
$$
    M=\mathbb E [z_o\bar F]\le
           C g(R)\left(\sum_{i,\sigma}\mathbb E_P H_{i,\sigma}^2
                      \right)^{1/2}\sqrt B .
$$
于是好 $(k,t)$ 上右侧和至少为 $c R/g(R)$，减去 $2|D|$ 再调整常数，得 (3)。这里可以将 $H_{i,\sigma}$ 换成 $H_{i,\sigma}-1$ 后再与梯度配对，因均值项在好割上至多为 $C g(R)R\sqrt B=o(M)$。

(3) 没有要求开温带，特别在磁化率阈值本身也成立。因此不能只靠开迹访问平面上任意固定点的概率小，来把普通桥余图和原图的两份含噪记录在均方密度意义下统一比较。这里的增长还没有转为普通温度导数的下界。

## 将远端先在一片平面上平均

(3) 的幂次不能归于固定起点。仍取同一组尺度，令 $U=\{0\}\times[-R,R]^2$，用均匀权 $w$ 写 $Z_U=\sum_{u\in U} w_u z_u$。置
$$
     c_v=\sum_{u\in U} w_u G_D(u,v),\qquad
     \widetilde H_{i,\sigma}
        =\frac1{c_v}\sum_{u\in U}
           w_u G_D(u,v)\frac{dP_{u,v}}{dP},
               \qquad v=v_{i,\sigma}.
$$
$G_D$ 用本柱核。先以 $w_u G_D(u,v)/c_v$ 抽起点，再取桥，只保留混合后的密度。对至少一半的 $(k,t)$ 同样有
$$
  \frac1{2|D|}\sum_{i,\sigma}
          \mathbb E_P(\widetilde H_{i,\sigma}-1)^2
                                \ge \frac{c}{R g(R)} .               \tag{4}
$$
用 $F=\mathbb E[Z_U\mid Y]$ 即可，割面上的积分恒等式适用于任意有限线性组合。同时反射两份起点后得到
$$
      g_{D,U}(l)=\sum_{u,u'\in U} w_u w_{u'}G_D(u,u'+l e_1)
$$
代替原来的 $g_D(l)$，时间方向为 $e_1$。$g_{D,U}(2R)\le g(R)$。在 $l=4R+2$，各对位移的一范数至多 $8R+2$，先在全格用位置比较和两步三角乘积给出 $c g(8R)$ 的下界。割去横向外侧时，各个起点仍距侧面至少 $(A-1)R$，取 $A$ 充分大后每对通过触面损失仍有 $c' g(R)$ 的柱内下界。因此仍对至少一半的 $(k,t)$ 有 $B\le C M/R$，$c g(R)\le M\le g(R)$，且每个 $c_v\le g(R)$。用 (1) 第一式对 $u$ 加权，复制 (3) 的 Cauchy 即得。

还可将 (4) 中的每个平方项再乘 $(c_v/g(R))^2$。证明只须在 Cauchy 中保留这个比值，再将均值项按上节扣除。

## 每个固定内轴上的投影

将任意线性记录 $Y_i$ 只读在同一内轴上的投影，记这些实数为 $Y^1$，记相应的真空和桥余图读数律为 $P^1,P_{vw}^1$。设 $X_j$ 是自旋沿该轴的分量，$V_j$ 为沿垂直轴的分量。有精确的正密度式
$$
     \frac12 G(v,w)\frac{dP_{vw}^1}{dP^1}
                 =\mathbb E[V_v V_w\mid Y^1].                      \tag{5}
$$
证明是先以任意只读 $X$ 的指数测试，在 $V_v V_w$ 的实配对中两枚垂直外腿必然互接，取出这条路径，仍用 (1) 的同一份单纯形积分。也可先不加噪声而观察所有 $X$，再独立加噪声并投影。由给定 $X$ 后垂直符号为铁磁 Ising，(5) 右边非负，矩阵按 $v,w$ 也是逐份半正定的。

例如任取两组非负实权 $u,v$ 和 $q\ge1$，有
$$
    \left\|\sum_{i,j}u_i v_j G(i,j)
                 \frac{dP_{ij}^1}{dP^1}\right\|_{L^q(P^1)}
             \le C q\,\sqrt{(u^{\mathsf T}G u)(v^{\mathsf T}G v)} .
                                                                    \tag{6}
$$
这由条件 Jensen、Cauchy 和[带标签配对上界](../../../ising-to-o-n/work/loop/overlap.md)直接得到。它给出了双端先作正权平均后的固定阶矩。特别在两组互距与直径均为 $R$ 阶、且归一权的各自磁方差和互协方差都与 $g(R)$ 同阶时，这份归一混合桥密度在一轴投影下有一致指数尾。

(4) 保持一枚端点作为外部给定的标号并看两轴。(6) 同时平均两枚端点且只读一轴，不能直接把它代到 (4) 中。尤其将 $P_{ij}$ 放回双轴时，(5) 右侧已经没有额外的未读自旋分量可供插入。
