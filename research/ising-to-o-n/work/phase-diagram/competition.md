# Q1　正场与单条长环奖励的共同极限

三维最近邻单位球面铁磁，任意有限 $N\ge3$，边长 $n$ 的偶环面，$V=n^3$，$\beta_n\to\beta>0$。以下两个参数均乘同一个无量纲小量 $h\downarrow0$，只要求 $hV\to\infty$。在零场配分上加场 $u h X$，并在图中指定一条不接场腿的闭环 $L$，乘以
$$
                \frac{\ell_L}{V}\exp(s h\ell_L).
$$
对选环求和。所得配分与零场配分之比记为 $Z_n(s,u)$，归一化概率记为 $\mathbb Q_n^{s,u}$。此处 $s$ 是长度奖励系数，逆温始终写成 $\beta$。以 $J$ 计全部场腿，以 $K$ 计全部格边副本，$K_{\rm cl}'$ 只计指定环之外的闭环副本。$u\ge0$，$s$ 可为实数。

用[删环分拆](partition.md)中的 $m=m_*(\beta)$，$c=3\beta\nu(Y_0Y_{e_1})$，$d=3\beta\nu(X_0X_{e_1}-Y_0Y_{e_1})$，$X$ 为磁化轴，$Y$ 为横轴。置
$$
             \alpha=\frac{m}{2d}\quad(m>0),\qquad
             \alpha=+\infty\quad(m=0).
$$

## 一　压强曲面

对任意上述序列，
$$
 \boxed{\quad \frac{\log Z_n(s,u)}{hV}\ \longrightarrow\
    F(s,u)=\max_{0\le z\le1}\{u m z+s d(1-z^2)\} .\quad}            \tag{1}
$$
允许 $s,u$ 同时趋向所取定值。特别在 $u>0$ 时，
$$
 F(s,u)=
 \begin{cases}
   um,&s\le u\alpha,\\
   s d+u^2 m^2/(4s d),&s>u\alpha .
 \end{cases}                                                       \tag{2}
$$
若 $m>0$，写 $z_*=1$ 于第一段，$z_*=u\alpha/s$ 于第二段。若 $m=0$ 则取 $z_*=1$。对 $u>0$，在 $\mathbb Q_n^{s,u}$ 下有
$$
 \boxed{\quad
  \left(\frac{\ell_L}V,\frac{J}{hV},
                \frac{K_{\rm cl}'}V,\frac KV\right)
   \longrightarrow \left(d(1-z_*^2),\,um z_*,\,Nc,\,Nc+d\right).
     \quad}                                                        \tag{3}
$$
任意固定正偏差的概率至多为 $\exp(-c_1 hV)$，$c_1>0$，也有各固定阶矩收敛。其余开链合计每点占 $d z_*^2$ 个副本。式 (1)–(3) 在相应参数域的紧集上一致，(3) 只取 $u>0$ 的紧集。

## 二　单环配分的上下界

对[指定环的零场有限测度](partition.md#二删环与另一轴的全部观测) $\mu_1$ 积分，连同按访问表升维后重新抽取的零场自旋，记为 $\mathcal E_1$。设 $x=\ell_L/V$，$\bar s$ 为残留自旋前 $N$ 维的整盒平均，$\bar X$ 为其场轴投影。由删环计数，
$$
                       Z_n(s,u)=\mathcal E_1 e^{hV(sx+u\bar X)} .
                                                                    \tag{4}
$$
$K/V$ 在原零场下以体积速率指数集中于 $\kappa=Nc+d$，且有任意固定正指数参数的总副本矩母函数上界 $\exp(C V)$，见[分拆式 (8)](partition.md)与[总副本估计](maximum.md)。$\kappa>0$ 也可从压强严格高于零及凸性得到，取不交的完美匹配，保留其余边展开的零次项即可。因 $x\le K/V$，即使乘上 (4) 的权，也可按体积指数精度截去 $x$ 大于充分大常数的部分。

若 $m>0$，对任意 $\epsilon>0$，除体积指数小的 $\mathcal E_1$ 质量外，
$$
                     x+\frac{d}{m^2}|\bar s|^2\le d+\epsilon.       \tag{5}
$$
确实，用[长环条件化第二节](saturation.md#二门槛不超过宏观总质量)中未除以门槛事件概率的两个估计。为允许变动逆温，注意其中对 $A_Y-c-(d/m^2)\bar Y^2$ 的下尾仅用有限多个线性化方向，每个方向的压强割线上界在 $\beta_n\to\beta$ 时仍成立。若不存在足够小的统一扰动，可取源趋零并取子列，扰动态的任一局部聚点为 $\beta$ 的零场 Gibbs 态，与纯态均值的平方下界矛盾。总能量上尾同样由极限压强在 $\beta$ 可微给出。由 (5) 得 (1) 的上界，$s<0$ 时只用 $x\ge0$ 和 $|\bar s|\le m+o(1)$ 即可。

由[分拆式 (2)、(10)](partition.md)，在 $0<x<d$ 中任一开区间有正的极限质量，且 $|\bar s|^2-m^2(1-x/d)$ 在均方中趋零。残留方向均匀，故每个 $0<z<1$ 都可在 $x=d(1-z^2)$、$\bar X=mz$ 的任意小邻域内取得正下极限质量。这给 (4) 下界，端点用连续性。

若 $m=0$，在 $\mathcal E_1$ 下 $x>\epsilon$ 的质量体积指数小，用[最大环上尾式 (1)](maximum.md)及总副本矩界。$|\bar X|>\epsilon$ 也如此，因在原图各方向磁化都为零，原自旋的平均坐标有体积指数上尾，用[删环式 (3)](partition.md)以另一轴切环传给 $\mu_1$。总质量趋于 $\kappa>0$，故 (1) 仍成立。

对 $u>0$，$F$ 在 $s,\log u$ 上处处可微，在 $s=u\alpha$ 两边导数相同。分别改变这两个参数，对 (1) 作 Chernoff 估计，证明 (3) 前两项。$K/V$ 的固定正偏差仍为体积指数小，因为普通总副本指数矩可由将 $\beta_n$ 乘固定的 $e^t$ 计算，弱场和 $e^{sh\ell_L}$ 的影响为 $o(V)$ 的对数代价。具体地先用 $\ell_L\le K$，以 $K/V$ 估计选环和，在有场配分中把边强再乘 $e^{|s|h}$，最后移去场只损失 $u h V$。$K/V$ 可由 $C_\eta e^{\eta K}$ 控制，取 $\eta$ 远小于固定的 $|t|$。再用零场压强可微即可。这些估计亦控制各固定阶矩。

## 三　用两根横轴分离另一些闭环

给 $Y,Z$ 两轴的边强分别乘 $e^{yh}$ 和 $e^{vh}$，场仍为 $u h X$，不指定环。取 $y=\max(s,0)$。记该配分除以零场配分为 $R_n$。当 $v\le y$，由[小扰动上界式 (3)](recolor.md)，
$$
 \limsup_n\frac{\log R_n}{hV}
 \le (y+v)c+\max_{|e|=1}
       \{um e_X+d(y e_Y^2+v e_Z^2)\}
    =(y+v)c+F(s,u).                                                 \tag{6}
$$
若 $y=0$，也允许所有充分小的正 $v$，此时 $v<u\alpha$。$m=0$ 时任意固定 $v$ 都允许。

逐环展开，闭环 $C$ 给因子
$$
                  B_C=\frac{N-2+e^{yh\ell_C}+e^{vh\ell_C}}{N},
$$
开链因子不变。对指定的 $L$ 用 $B_L\ge e^{sh\ell_L}/N$，对其它闭环用 $B_C\ge e^{(y+v)h\ell_C/N}$。乘 $\ell_L/V$ 后求和，得到
$$
 Z_n(s,u)\,\mathbb E_{\mathbb Q_n^{s,u}} e^{(y+v)hK_{\rm cl}'/N}
      \ \le\ N R_n\,\mathbb E_{y,v}(K/V),
$$
右边在改过边强的配对律下取期望。该均值有界，因为每色的副本均值是相应边强乘自旋乘积均值。取 $v=-y\pm\eta$，$\eta>0$ 足够小，(6) 给出两侧 Chernoff 界，得 $K_{\rm cl}'/V\to Nc$。当参数自身随 $n$ 变动且 $y\to0$，同样可取固定小 $\eta<u\alpha$，用极限中的最大值即可。式 (3) 得证。整个证明沿任意收敛参数列有效，常数的局部一致性也可由子列反证得到。

## 四　同一温度的分界

在 $u=1$ 时，给指定闭环的奖励每步仅为 $s h$。将 $s=0$ 的压强扣掉，
$$
 G_\beta(s):=\lim_n\frac1{hV}\log\frac{Z_n(s,1)}{Z_n(0,1)}
       = \frac{d}{s}(s-\alpha)_+^2,\qquad s>0,                     \tag{7}
$$
无磁化时右端按零解释。故最小启动奖励系数恰是[普通正场开链长度](recolor.md)的极限均值 $2d/m$ 的倒数，这里长度以 $h$ 为单位缩放。在 $s>\alpha$，多出的宏观闭环恰好从开链总量中拿走 $d[1-(\alpha/s)^2]$，其它闭环总量保持 $Nc$。这一公式只针对 $h\downarrow0$ 和 $hV\to\infty$ 的共同极限，没有交换为固定正场下的无限体积临界参数。
