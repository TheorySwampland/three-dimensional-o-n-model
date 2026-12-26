# 极点实磁参数在低维片上的平方密度

**研究推导，待复核。** 三维最近邻单位球面在偶周期磁化率端点，先取该温度的偶周期热力学极限。固定有限 $N\ge3$，取 W、可积二荷纪录以及[余报告](../onset/sobolev.md)的主窗、磁根和空间本征基。$M=v^{\mathsf T}Y,\ X=P Y,\ P=I-vv^{\mathsf T}$。在独立两份初图上写
$$
        U=M\cdot M',\qquad B=\langle X,X'\rangle,\qquad
        W=U+B,\qquad
        f_R(h)=\mathbb E e^{B+h\cdot(M+M')-|h|^2}.
$$
$h$ 取任意实向量。$f_R$ 是非负径向函数。下文用这一径向性从全维积分传到低维参数，未要求固定 $u\ne0$ 时 $f_R(u/\eta)$ 收敛。

## 实磁参数的小球

有一致上界
$$
    \boxed{\qquad
          \int_{|h|\le H} f_R(h)\,dh\lesssim H^N\qquad(H\ge1).
        \qquad}                                                     \tag{1}
$$
并且对 $dt$ 的一次均值，
$$
           f_R(t/\eta)\longrightarrow
                         D^N\,\mathcal L(t)^2,\qquad
           D=\prod_{j\ge2}(1-\ell_j^2)^{-1/2}.                      \tag{2}
$$
先看全积分。记 $\bar M=(M+M')/2,\ \Delta=M-M'$。有
$$
       e^{B+h\cdot(M+M')-|h|^2}
               =e^{W+|\Delta|^2/4-|\bar M-h|^2} .
$$
在 $e^W$ 归一律下，$\Delta$ 有标准实高斯极限，且 $e^{|\Delta|^2/4}$ 一致可积。
确实[主模积分](../largefield/level.md#先取压强的一个水平)在 $e^U$ 下保留 $\Delta$ 时，独立实场给协方差 $2I$，差模式权 $e^{-|\Delta|^2/4}$ 后为 $I$。它与极限余重叠独立，用[极点余重叠](../onset/report.md#未缩放的余重叠)通过 $e^B$。一致可积性由[两层差 (8)](../duplicate/approach.md#同一场的竖边展开)，取 $q=1$。因此
$$
   \int f_R(t/\eta)\,dt
      =\eta^N\pi^{N/2}\mathbb E e^{W+|\Delta|^2/4}
      \longrightarrow D^N\int\mathcal L(t)^2\,dt .
$$
这里用了[全耦合压强](terminal.md)。每个固定 $t$ 在独立的 $t/\eta$ 实场下，$B$ 依律收敛到[余模式高斯内积](../largefield/pressure.md#初始强场的重叠)，其指数期望是 $D^N$，故
$\liminf f_R(t/\eta)\ge D^N\mathcal L(t)^2$。结合全积分即得 (2)。

由全积分，(1) 中只需证 $1\le H\le 1/(\sqrt2\eta)$。取 $q=1-1/(2H^2)$。先限于 $B\le L H^2$，$L$ 是充分大的固定数。此时
$$
 \begin{aligned}
   B+h\cdot(M+M')-|h|^2-qW
       &=(1-q)B+\tfrac q4|\Delta|^2
               -q|\bar M-h/q|^2+(1/q-1)|h|^2\\
       &\le C_L+\tfrac q4|\Delta|^2-q|\bar M-h/q|^2.
 \end{aligned}
$$
对 $h$ 积分，最后一项给有界代价。$e^{q W}$ 归一律下 $\mathbb E e^{q|\Delta|^2/4}\le C$，仍用两层差估计。而[补偿图上界 (2)](../duplicate/approach.md#结论)在场零处给 $\mathbb E e^{qW}\lesssim H^N$，可用 $q_*=1$，因为全耦合压强已知。

处理 $B>L H^2$。取 $r_0=1/2,\ Z=|B|+r_0(|M|^2+|M'|^2)/2$。由[高于临界的指数尾](../onset/tail.md#有限个低模式)及[保留主模实二次 (2)](../onset/sobolev.md#主模加实二次)的证明，对任一固定 $0<\zeta<1/3$，在 $1\le k\le K_*=\tau^{-4/3+\zeta}$ 有
$$
                 \Pr\{Z>k\}\lesssim e^{-(1+c)k}.
$$
在 $LH^2<Z\le K_*$，被积式至多为 $e^{Z+C H^2}$，取 $cL>C+1$，在球内积分即够。在 $Z>K_*$ 上先对 $h$ 作全积分。转入 $e^W$ 的概率律后只剩 $e^{|\Delta|^2/4}$，并有 $\tau Z$ 的一致小指数矩，由[余尾估计](../onset/tail.md#用全耦合处理余尾)。故 Hölder 给至多 $C\eta^{-N}e^{-c'\tau K_*}=o(1)$，从而 (1) 成立。

## 切到一个低维片

取任一线性子空间 $E\subset\mathbb R^N$，维数 $0\le d\le N$。在 $E$ 上用 Lebesgue 测度 $du$，在 $E^\perp$ 上取协方差 $\beta I$ 的中心高斯测度 $d\nu_\beta(w)$，其中 $0<\beta<\infty$ 固定。零维测度约定为单位点质量。令 $h=u/\eta+w$，则
$$
             f_R(h)\ \longrightarrow\ D^N\mathcal L(u)^2
                \qquad\text{于 }L^1(du\,d\nu_\beta).              \tag{3}
$$
在 $d=0$ 时有界的 $h$ 用[余报告的参数紧收敛](../onset/sobolev.md#导数的平方)，高斯权的尾用 (1)。

以下取 $d\ge1$。写 $n=N-d$，换成 $t=\eta h$ 之后，联合测度关于 $dt$ 的密度正比于
$$
               \eta^{-n}e^{-|\Pi_{E^\perp} t|^2/(2\beta\eta^2)}.
$$
在半径 $r$ 的球面上，此权的平均至多为 $C_\beta\min(\eta^{-n},r^{-n})$。事实上单位球面上到 $E$ 的距离不超过 $x$ 的相对面积为 $O_N(x^n)$，对高斯作分层积分即可。利用径向性，在 $|t|\ge\delta$ 上以该权积分
$|f_R(t/\eta)-D^N\mathcal L(t)^2|$，由 (2) 得趋零。在 $|t|<\eta$ 上，(1) 给代价 $O(\eta^d)$。在 $\eta\le |t|<\delta$ 的各二进环上，(1) 给的代价以环外径 $r$ 表示为 $O(r^{N-n})$，总共 $O(\delta^d)$。极限函数有界，满足同样的小球估计。最后 $\mathcal L(u+\eta w)^2\to\mathcal L(u)^2$ 在联合测度下可用支配收敛，因为[单层剖面](../largefield/pressure.md#记号和结论)在远处有高斯上界且 $u\perp w$。得到 (3)。

## 单层全纯报告

如[有号收缩](fock.md#单层的全纯平方范数)，在余模式取标准圆复高斯 $z$，律记为 $\gamma$。给定 $b\in\mathbb R^N$，取
$$
     \Phi_{R,h,b}(z)=
          \mathbb E e^{h\cdot M-|h|^2/2+\mathrm i b\cdot(M-h)+z^{\mathsf T}X}.
$$
有
$$
 \boxed{\qquad
       \Phi_{R,h,b}(z)\ \longrightarrow\
         \mathcal L(u)e^{-|b|^2/2}
                  \exp\{\tfrac12\sum_{j\ge2}\ell_j z_j^{\mathsf T}z_j\}
                  \qquad\text{于 }L^2(du\,d\nu_\beta\,d\gamma).
      \qquad}                                                       \tag{4}
$$
这里及以后无穷模式由有限模式的二次均值极限解释。两侧范数上界对 $b$ 一致，可同时对任一固定概率律的 $b$ 积分。

确实从任一子列可再取子列使 (3) 在几乎处处成立。固定这样的 $(u,w)$，则
$$
    \|\Phi_{R,h,b}\|_{L^2(d\gamma)}^2
       =\left(e^{-|h|^2/2}\mathbb E e^{h\cdot M}\right)^2
              \mathbb E_h e^{B+\mathrm i b\cdot\Delta}\le f_R(h),
$$
其中 $\mathbb E_h$ 用独立两层各自加实场 $h$ 并归一。括号趋于 $\mathcal L(u)>0$。在 $b=0$ 时左边恰是 $f_R(h)$。故由 (3) 的逐点收敛，$\mathbb E_h e^B\to D^N$。
由[初场重叠的联合收敛 (3)](../largefield/pressure.md#初始强场的重叠)，$e^B$ 于是沿这列一致可积，$\Delta$ 的极限为协方差 $2I$ 的独立高斯。因此任意 $b$ 时上述范数平方趋于 $D^N\mathcal L(u)^2 e^{-|b|^2}$。

在正极限特征值的有限组坐标上，对任意固定全纯单项式取内积，得到实场下相应磁矩乘上相位和单层剖面。仍由初场联合收敛及其矩界，该内积趋于 (4) 右端的内积。这样的单项式已能在二次均值中逼近右端，因为每个有限模式的全纯高斯指数可作正交 Taylor 展开，乘积的范数平方因子为 $(1-\ell_j^2)^{-N/2}$。所得极限范数平方恰好用尽上面的范数极限，便有逐 $(u,w)$ 的强收敛。最后用 (3) 支配平方差的积分，得到 (4)。
