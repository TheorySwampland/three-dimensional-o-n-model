# 远端的归一化作用与内部插入的行列式

研究推导，待复核。沿[两端参考](remote.md)，写 $Z_i(x)=z_{[Nx]}/a_N$，$a_N^2=g_N$，$X_i(y)$ 为峰值插入整体平移到 $[Ny]$。取
$$
    W_i(x,z)=\Re[ Z_i(x)\overline{Z_i(z)}],\qquad
    m_i(x,z)=E W_i(x,z),\qquad l_i(x,z)=\ell_i(W_i(x,z)).
$$
取连续位置的最近格点版本。在 $x,z,y$ 互离处可取一个共同子列，使
$$
   \big(m_i,\ l_i,\ E[X_i(y)W_i],\ \ell_i(X_i(y) W_i)\big)
               \longrightarrow
                 \big(m(x,z),l(x,z),f(y;x,z),h(y;x,z)\big)
$$
在紧集上一致收敛，前两个均为 $C^1$ 函数，$m>0$。有
$$
           \boxed{\qquad m(x,z)h(y;x,z)=l(x,z) f(y;x,z) .\qquad}     \tag{1}
$$
未用极限场的伸缩或特殊共形生成元。关键是原格可平移内插入，且平移后仍满足[外端零响应 (2)](remote.md#两个不同方向的信号)。

## 互离核与一阶微分

给所有近插入各留一圈固定小比例的盒壁，盒子互不相交，远窗 $Y_i$ 在它们外面。期望及 $\ell_i$ 配对时，每个插入都可用在自己壁上的预测替换。对每个 $k$ 阶位置差商，先在盒内把原读数差分再取同一壁的预测。对 $X_i$，由[峰值的历史](peak.md)和[有限矩传递](transfer.md)在格步 $h\le N$ 上用 $b(h)=(N/h)^\rho$，得到乘 $N^k$ 后所需的任意固定阶矩上界。磁腿用[完整外端式 (3)](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md#完整外部预测)取 $s$ 固定、第一谐波，单位为 $a_N$。这些界允许各插入自己的当地自由参考；换到包含全部小盒的大自由图用单向删边。于是在[远端界 (1)](remote.md)中用 Hölder 估计任一固定差商，在分离紧集有共同上界。

取到二阶便得到前述 $C^1$ 收敛子列，具体对格值与一阶格差作分片线性延拓再用望远镜识别导数，不对最近格点取整函数微分。$m>0$ 来自[普通二点比较](../thresholdshell/inherit.md)。对 $l$ 及 $h$ 亦有平移不变性，由[远端第二式](remote.md)在取完局部预测后使用。

## 同步余弦的二次式

取两份独立全格角 $\theta=\alpha+\eta,\ \theta'=\alpha-\eta$，以撇号区分第二份。$y$ 固定，令 $k$ 为实光滑权，支在两个互离且避开 $y$ 的小窗之积。写
$$
   B(\alpha)=\frac1{N^6 a_N^4}
     \sum_{u,v\in\mathbb Z^3} k(u/N,v/N)
                              \cos(2\alpha_u-2\alpha_v).
$$
对全部实 $t$，
$$
   H_i^{-1} E\!\left[(X_i'-X_i)(Y_i'-Y_i)
                        (1+t B(\alpha))(1+t B(\eta))\right]\ge0.
                                                                    \tag{2}
$$
这里 $X_i$ 在 $y$ 处。由两个端点都是非负加权余弦词减常数，差各为正的同步正弦乘积之和，故[半和差积分平方](../../../ising-to-o-n/work/xy-cft/oddgain/neutral.md#以角度半和差作正核)适用。常数项 $2\ell_i(X_i(y))\to0$。二次项一致有界，理由如下。

* $Y_i,Y_i'$ 均可先减各自均值。逐项展开，每项仅有一份 $Y_i-EY_i$ 或其副本，除以 $H_i$ 后正是 $\ell_i$ 在这一份上的作用。另一份先按原律积分。$X_i$ 可在自己的小壳预测，因同步窗和远端均离开此壳。
* 对相应的两份独立局部参考，一份用大自由盒，一份用全格，$B(\alpha),B(\eta)$ 有全部固定阶矩。这是[同步积分的格点界](../../../ising-to-o-n/work/xy-cft/oddgain/neutral.md#磁场极限的正锥)。每次出现位置 $u$ 时两份各有一枚普通磁腿。逐色 Wick 和铁磁比较使各项由两组配对的点积图控制，每个积分点最多两条边，二点除以 $g_N$ 后有统一的局部平方积分上界。此处包括两处求和指标相等的项。于是按 Hölder、Jensen 和[当地有限矩界](remote.md)即可。

所以一次项趋零。恒等式
$\cos(2p\alpha)+\cos(2p\eta)=2\cos(p\theta)\cos(p\theta')$
及两份独立性将其写成
$$
   \frac4{N^6}\sum_{u,v} k(u/N,v/N)
       \left[m_i\ell_i(X_i W_i)-l_i E(X_i W_i)\right]_{x=u/N,\ z=v/N}.
$$
对固定窗传极限，得到 (1)。这里要求先控制整份二次项，不能对各格点分别使用一次项小量而略去磁单位。

## 小磁对的作用

还有
$$
                  \lim_{|x-z|\downarrow0}l(x,z)/m(x,z)=0.          \tag{3}
$$
只需在任一固定有界域内证明。令 $r=|x-z|$，把原格两磁腿在半径 $rN/16$ 的各自小盒上预测。由全正比较，两份预测模至多 $C a_{\lfloor rN\rfloor}/a_N$。因此它们的乘积除以 $m_i$ 是支在 $O(rN)$ 盒的有界读数。减全格均值，给定半径 $N$ 的真外部时由[整盒预测 (3)](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md#完整外部预测)在大自由图的 $M$ 阶范数至多 $C r^{1/2}$。盒心可平移，在大图上先切出四倍参考即可。给定此壁后才使用[远端界 (1)](remote.md)，故 $\limsup_i |l_i/m_i|\le C r^{1/2}$。
