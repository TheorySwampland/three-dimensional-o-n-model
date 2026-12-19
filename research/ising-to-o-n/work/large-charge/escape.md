# 相邻荷插入越出子区域与自由柱曲率

在三维零场最近邻铁磁 XY 取 $\beta=\beta_\chi$。横截面 $B_R=[-4R,4R]^2$ 取自由边界，采用[主文](proof.md)的格点传递核。记
$$
 m(R)=E_1(R),\quad d_p=E_p(R)-E_{p-1}(R),\quad
 \gamma_p=d_{p+1}-d_p,\quad \gamma_0=2m(R).
$$

**结论。** 对固定 $K>0$，有只依赖 $K$ 和临界模型的 $C$，使 $R\ge 2$、$q\ge1$ 时
$$
 \boxed{\quad d_{q+1}\le m(\lfloor R/2\rfloor)-R^{-K}
       \quad\Longrightarrow\quad
       \gamma_q(R)\ge R^{-C q}.\quad}                                    \tag{1}
$$
因此，对任意固定 $K>0$，在满足
$m(\lfloor R/2\rfloor)-m(R)\ge 2R^{-K}$ 的半径上有
$$
 \boxed{\displaystyle E_2(R)-2E_1(R)\ge R^{-C}.}                          \tag{2}
$$
这样的半径对 $K=3$ 有无穷多个，且任意固定 $\xi>5/3$ 时，每个充分大的 $N$ 与 $N^\xi$ 之间都有一个这样的二进半径。式 (1) 也给出对任意固定 $p\ge2$ 的二择一，或者 $d_p>m(\lfloor R/2\rfloor)-R^{-K}$，或者前 $p-1$ 个曲率全部有多项式下界。以往[自由侧壁余量](landing.md)只给 $\exp[-Cq\log^2(2R)]$ 量级。此处没有假设横向周期性或角点到深内区的点积有多项式下界。

## 带荷的一步越出比较

取有限连通自由横截面 $B$，写 $z_x=e^{\mathrm i\omega_x}$，$\psi_j$ 是荷 $j$ 的归一首向量，Fourier 系数非负。置
$$
 a_p(x)=\langle\psi_p,z_x\psi_{p-1}\rangle,\qquad
 d_p=E_p(B)-E_{p-1}(B).
$$
令 $D\subsetneq B$ 非空，取 $m_D$ 为在 $D$ 上只保留内部边、侧壁自由、时间无限时的一荷能隙。若 $D$ 不连通则取各分量一荷能隙的最小值。写 $\partial^+ D$ 为 $B\setminus D$ 中与 $D$ 相邻的点。令 $G_D$ 为此自由柱的零场点积。若 $d_p<m_D$，则对 $x\in D$，
$$
 \begin{aligned}
 a_p(x)&\le\frac\beta2
 \sum_{\substack{w\in D,\,y\in\partial^+ D\\w\sim y}}
 \sum_{t\in\mathbb Z} G_D((0,x),(t,w))e^{t d_p}\,a_p(y),\\
 &\le C |D|\left(1+\frac1{m_D-d_p}\right)
              \max_{y\in\partial^+ D}a_p(y).                             \tag{3}
 \end{aligned}
$$
常数与荷、截面、区域一致。第一式是在从左端荷 $p-1$ 过渡到右端荷 $p$ 的约定下写的，另一时间方向给相同的双侧求和。

**证明。** 在 $[-n,n]\times B$ 的有限自由柱取端层半权，固定 $o\in B$。记未归一化荷积分为 $Z_J(l)$，取
$$
 l=(p-1)(-n,o)-p(n,o)
$$
（点表示单位荷）。在 $(0,x)$ 放一个额外正荷。先对任意有限无源区域 $V$，即 $\operatorname{supp}l\cap V=\varnothing$ 且 $X=(0,x)\in V$，证明
$$
 Z_J(l+X)\le
 \sum_{W\in V,\,Y\notin V,\,W\sim Y}
 \frac{J_{WY}}2 G_{J|_V}(X,W)\,Z_J(l+Y).                                \tag{4}
$$
沿 $X$ 的正荷开路在 $V$ 内展开，到第一次越出 $V$ 为止。在当前点 $z$ 没有背景荷，故对当前耦合 $J'$ 的递推恰是
$$
 Z_{J'}(l+z)=\sum_{w\sim z}\frac{J'_{zw}}2\int_0^1 Z_{J'_s}(l+w)\,ds ,
$$
其中 $J'_s$ 将 $z$ 的全部入射边乘 $\sqrt s$。可逐项展开验证，在 $z$ 的一个额外正荷对应多出的一个负半边，均匀选走该半边后，若余下 $j$ 对则积分为 $1/(j+1)$。总阶数逐步下降，因此逐阶展开至首次越出无余项，所有项非负。

对固定的越出前段，记 $d_z'$ 为在点 $z$ 已取的所有 $\sqrt s$ 的乘积，$J''=d'Jd'$。越出后的读数满足
$$
 Z_{J''}(l+Y)\le
 \frac{Z_{J''}(0)}{Z_J(0)}Z_J(l+Y)
 \le\frac{Z_{J''|_V}(0)}{Z_{J|_V}(0)}Z_J(l+Y).
$$
第一步是归一化荷余弦的 Ginibre 增边。第二步由[路径配分比单调性](../sector/fold.md)将 $V$ 外及跨界的边降为零。越出边的 $Y$ 端此前未动，$W$ 端的历史因子连同该步的标记积分，恰给内部开路在 $W$ 停止的权重。去掉 $J_{WY}/2$ 后，对前段求和即为 $G_{J|_V}(X,W)$，含 $X=W$ 和重复访问，见[零场递推 (3)](passage.md)。这证明 (4)。

取 $V=[-n+1,n-1]\times D$。对时间层 $t$ 上的 $Y=(t,y)$，将 (4) 两边同除以
$$
 \|K^n z_o^{p-1}\|\,\|K^n z_o^{p}\|,
$$
其中 $K$ 此处表示传递算子。相应的荷积分除以该量为
$$
 \frac{\langle K^{n-t}z_o^p,\ z_y K^{n+t}z_o^{p-1}\rangle}
      {\|K^n z_o^{p-1}\|\ \|K^n z_o^p\|}.
$$
每个固定 $t,y$ 的极限是 $e^{td_p}a_p(y)$。对所有 $|t|\le n$，范数上界及首投影给 $C_{B,p,o} e^{td_p}$ 的支配。另一方面内部点积由增边至无限柱和一荷算子范数至多为 $e^{-m_D |t|}$，此处 $t$ 是内部端点的层号。因此由 $m_D>d_p$ 可在侧面取可和极限，两端越出的贡献至多 $C_{B,p,o}|D| e^{-m_D(n-1)+n d_p}$，趋于零。固定截面和荷取极限后，支配常数已消失。再对双侧几何级数求和即得 (3)。本引理对任意固定正 $\beta$ 都成立。

## 从大值位置走出四角

回到 $B_R$，$M=|B_R|$，$s=\lfloor R/2\rfloor$。设 (1) 左侧成立。由[整数凸性](../lee/spectrum.md)，对每个 $1\le j\le q$ 有 $d_j,d_{j+1}\le m(s)-R^{-K}$。固定这样的 $j$，置
$$
 A_x=a_j(x),\quad B_x=a_{j+1}(x),\quad W_x=A_x+B_x,\quad
 O_{xy}=\langle\psi_{j+1},z_x z_y\psi_{j-1}\rangle .
$$
由[首投影矩阵](lorentz.md)，
$$
 WW^{\mathsf T}/2-O\succeq0
$$
因为它等于该文的 $H$ 加 $(A-B)(A-B)^{\mathsf T}/2$。于是 $O_{xy}\le W_xW_y$，并且
$$
 \delta(x,y)=\sqrt{O_{xy}/(W_xW_y)}
 \quad\text{满足}\quad
 \delta(x,y)\le\delta(x,z)+\delta(z,y).                                  \tag{5}
$$
确实，把此半正定矩阵写成向量 $h_x$ 的 Gram 矩阵，则
$2\delta(x,y)^2=\|h_x/W_x-h_y/W_y\|^2+O_{xx}/W_x^2+O_{yy}/W_y^2$，用欧氏三角不等式即可。这里 $\delta(x,x)$ 允许非零。

由[两个落点 (3)](landing.md)，存在 $x,y$ 使 $O_{xy}\ge1/M$。故 $W_x,W_y\ge 1/(2M)$，$\delta(x,y)\ge1/(2\sqrt M)$。取
$$
 \theta=c M^{-2}(1+R^K)^{-1}
$$
且 $c>0$ 充分小。从 $x$ 出发可在 $W\ge\theta$ 的点中沿最近邻路走到距每个角点至少 $R$ 的区域。否则，含 $x$ 的连通分量 $D$ 全在某一个角点的最大模半径 $R$ 的邻域内，因四个这样的邻域互不相邻。它能平移嵌入 $B_s$，故 $m_D\ge m(s)$，这里用点积随增边不减及长时间指数率。其外邻点均有 $W<\theta$。对 $p=j,j+1$ 分别用 (3)，得 $W_x\le C M(1+R^K)\theta<1/(2M)$，矛盾。对 $y$ 同理。取无重复点的路径，各长至多 $M$。

## 只在角区之外作一次长距离比较

将上述两条路的内端用一步连接。每个最近邻步的同层点积至少为固定正常数，长步由[单面进入内区](face.md)至少为 $cR^{-C}$。若两端相同也可保留一步。沿此链用 (5)，至少有一步 $v,w$ 满足
$$
 \delta(v,w)\ge \frac{1}{2\sqrt M(2M+1)},\qquad
 O_{vw}\ge\frac{\theta^2}{4 M(2M+1)^2}.
$$
由[落点乘积不等式 (3)](landing.md)，
$O_{vv}O_{ww}\ge G((0,v),(0,w))^2 O_{vw}^2$，故有某点 $z$ 满足 $b_z=O_{zz}^2\ge R^{-C_K}$。全程没有逐步相乘最近邻点积。

最后由[分隔取样 (5)](landing.md)，令 $\kappa_j=\gamma_{j-1}+\gamma_j+\gamma_{j+1}>0$，
$$
 \gamma_j\ge \frac{\log 2}{l}
   \left(b_z-\frac{8}{e^{l\kappa_j}-1}\right).
$$
取 $l=\lceil \log(1+16/b_z)/\kappa_j\rceil$，得到
$\min(1,\gamma_j)\ge R^{-C'_K}\min(1,\gamma_{j-1})$。因 $\gamma_0=2m(R)\ge c/R^2$，由 $j=1$ 迭代到 $q$ 即得 (1)。

## 一荷的下降与二荷的严格余量

若 $m(s)-m(R)\ge2R^{-K}$，则 $\gamma_1\ge R^{-K}$ 或 $d_2=m(R)+\gamma_1\le m(s)-R^{-K}$，这证明 (2)。

最后取 $K=3$，设 $2^i$ 为不小于 $N$ 的最小二进半径，$2^j$ 为不大于 $N^\xi$ 的最大二进半径。由[自由柱能隙下界](scale.md)，$m(2^i)\ge cN^{-5/3}/\sqrt{\log(2N)}$。由[临界上界](../infrared/sharpness/cylinder.md)，$m(2^j)\le C_\xi N^{-\xi}\log(2N)$。后者也可直接从[同尺度自由盒下界 (1)](slide.md)推出，取 $r$ 为截面半径的小固定倍数，使盒子能放入柱内，轴距 $r$ 的点积至少为 $c/r^2$ 而至多为 $e^{-rm}$。故总降幅大于 $2\sum_{l=i+1}^{j}2^{-3l}$，至少有一个所需半径。

临界性在此用于跨尺度的一荷上下界以及[从自由面进入内区](face.md)的多项式代价。式 (1) 的前提并未由假想的近线性谱推出。即便在 (2) 的半径上，下界也远低于 $1/R$。
