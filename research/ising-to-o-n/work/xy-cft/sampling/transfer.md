# 只在一层似然上承担平移微分

**条件定理，研究推导待复核。** 假设 W。接[实际外幂伸长](partition.md)、[高频投影](continuum.md)及[两表上的截断平均](../isolation/project.md)。用一张中间表的平移链，提升到任意多的报告方向。在这些方向上使用实际的创新流或确定性逆热流。两份漂移的差可以完整地放进四向量源，无须在这一步取小量。真正的误差只落在一层稀有的似然区间。

## 单段及多段

沿用[两种实验及 $Z_{k,N}$ 的定义](partition.md#必要尾)。$J_{s,t}$ 是**全表**上的实际传播，$W_k=\|\bigwedge^k J_{0,1}\|$。若不共形，则有 $c>0$，对任意 $\epsilon>0$、任意固定整数 $N\ge1$、$k=4,5$，充分大 $L$ 及 $0\le u\le cL$，
$$
       \boxed{\quad
         \Pr\{N Z_{k,N}(0)\ge u\}
              \ge L^{-C_{\epsilon,N}}
                            e^{-(1+\epsilon+\alpha_k/N)u},
                    \qquad \alpha_4=1/4,\quad\alpha_5=0 .
              \quad}                                                \tag{1}
$$
特别有
$$
       \Pr\{W_5\ge e^u\}\ge L^{-C_\epsilon} e^{-(1+\epsilon)u}.
                                                                    \tag{2}
$$
这只用一个大立方体上的同一段实际演化。对任一实验，若有 $\epsilon>0$ 并在某一列 $\log L=o(u_L)$、$u_L=o(L)$ 上证得
$\Pr\{W_5\ge e^{u_L}\}\le e^{-(1+\epsilon)u_L}$，则可由 W 得共形。这里未证明这个上尾。

## 中间表与两个似然

用[光滑网格和原窗的正交嵌入](continuum.md#用任意细的有限表检验)取有限中间表 $E$，格宽 $\delta$，$M=L/\delta$。先固定足够大的常数振幅。任取含 $E$ 的有限表 $D=E\oplus F$，范数估计不准含 $\dim D$。记 $\mu_t$ 为 $D$ 上的实际报告律，$\nu_t$ 为 $E$ 的实际报告加 $F$ 的独立纯噪声。记各自的均值、协方差为 $m,C$ 及 $\bar m,\bar C$，横线在 $F$ 上补零。设
$$
         \Delta=m-\bar m,\qquad
                    R_t=\log(d\mu_t/d\nu_t),\qquad
               \mathcal B_t=\{1\le |R_t|\le2\}.
$$
创新表采用 $tS+B_t$，确定性表采用 $tS+Z$。以下 $\nabla$ 及 $d$ 均对报告坐标求导。由似然式，创新表有 $\nabla R=\Delta$，确定性表有 $\nabla R=t\Delta$。两边 $\nabla\Delta$ 分别为 $C-\bar C$、$t(C-\bar C)$。

对创新表的整段时间，$e^{R_t}$ 也是两份路径律在时刻 $t$ 前的密度比，因给定当前值的过去具有共同的纯高斯桥。实际创新 $W$ 下
$$
                dR_t=\Delta\cdot dW_t+\tfrac12|\Delta|^2dt .
$$
由[投影差 (6)–(7)](continuum.md#在同一轨道上比较协方差)和 BDG，有与 $p$ 无关的 $B,\eta>0$ 使
$$
         \left\|\sup_{t\le1}|R_t|\right\|_{p,\mu}
                               \le C_p L^B\delta^\eta ,
                                  \qquad p\ge2 .
$$
从零开始在 $|R|=1$ 时停。因在该面 $d\mu/d\nu$ 至少为 $e^{-1}$，$\nu$ 下曾触面的概率至多为 $\mu$ 下的 $e$ 倍。这里对有界停止时刻用的是从时刻一的可积密度作条件平均的鞅。于是
$$
      \sup_{0<t\le1}(\mu_t+\nu_t)\{|R_t|\ge1\}
                     \le C_p (L^B\delta^\eta)^p .                    \tag{3}
$$
确定性表在时刻 $t>0$ 的同一对单时刻实验由创新表取精度 $t^2$ 再除以 $t$ 得到，故也有 (3)。没有把两种流的跨时刻事件等同。

取光滑 $0\le\zeta\le1$，于 $[-1,1]$ 为一、$[-2,2]$ 外为零，记 $q=\zeta(R)$。下文的 $q$ 只用于似然；[时段上的截断](partition.md#有限表的目标)另记 $\chi_r$。依据 [累积量估计 (3)](continuum.md#同时增读与累积量)，在各自的真实 $\mu_t$ 下，$m,C,\bar m,\bar C$ 及一阶空间导数在任何固定阶有 $L$ 多项式界，幂与阶数无关，张量一律用 Hilbert–Schmidt 范数。对带横线的量只须取 $E$ 的边缘。于是下列量在任何固定 $L^p(\mu_t)$ 中都可估计，
$$
         \mathbf1_{\mathcal B_t},\quad
                    dq,\quad \nabla dq .
$$
除由固定次数的乘法所需的多项式外，它们还可付 (3) 的任意小固定正幂，因为后两者支在 $\mathcal B_t$。

## 提升平移链

以 $a$ 为**只在 $E$ 上**的平移三向量密度，以 $c$ 为它的四向量源。创新表取 $c=d a$，用[连续时间演化 (2)](analytic.md#两个演化恒等式)。确定性表用[速度差的源 (5)](../interior/speed.md#确定性演化和源项)。这两个符号在本节带时间参数，以下从公式中省略。两者在 $F$ 的坐标上补零，完全不读 $F$ 的报告。对 $\nu_t$，$a$ 消去准确形式。对时变的紧支光滑三形式 $\xi$，有
$$
 \frac d{dt}\langle a,\xi\rangle_{\nu_t}
     =\langle a,(\partial_t+\mathcal L_{\bar m}+
                             \lambda\Delta_{\rm flat}/2)\xi\rangle_{\nu_t}
       +\langle c,d\xi\rangle_{\nu_t},
                 \qquad \lambda=
                 \begin{cases}
                    1&\text{创新表},\\
                    0&\text{确定性表}.
                 \end{cases}                                      \tag{4}
$$
$\mathcal L$ 为 Lie 导数。创新表的纯噪声坐标只增加独立平坦热流，确定性表的纯噪声不动。$a,c,\nabla a$ 的固定阶矩在 $\nu_t$ 下只付 $M$ 的固定幂，不含 $D$ 的维数，见[密度导数](analytic.md#两个演化恒等式)及[未截断有限表](../interior/white.md#有限维时不必截断信号)。创新表的均值及商微分也可按条件 Jensen 直接估计。平移微分所用的真实窗全部支在半径 $O(L)$ 内。

置
$$
        \widehat a=e^{-R}q a,\qquad
               \widehat c=e^{-R}q(c-\Delta\wedge a).
$$
则
$$
 \boxed{\quad
   \frac d{dt}\langle\widehat a,\xi\rangle_{\mu_t}
     =\langle\widehat a,(\partial_t+\mathcal L_m+
                                 \lambda\Delta_{\rm flat}/2)\xi\rangle_{\mu_t}
          +\langle\widehat c,d\xi\rangle_{\mu_t}
                              +\langle e_t,\xi\rangle_{\mu_t}.
       \quad}                                                       \tag{5}
$$
对每个固定 $p>1$，有
$$
            \|\widehat a\|_{p,\mu_t}+\|\widehat c\|_{p,\mu_t}
                              \le C_p M^{D_p} .                      \tag{6}
$$
$e_t$ 为三向量余项。对任意 $b>0$，当 $L^B\delta^\eta\le1$ 时，有固定 $D_*$ 与 $b$ 无关，使
$$
     \int_0^1\|e_t\|_{1,\mu_t}\,dt+
      \left|\langle\widehat a_1,\omega\rangle_{\mu_1}
                        -\langle a_1,\omega\rangle_{\nu_1}\right|
                  \le C_b M^{D_*}(L^B\delta^\eta)^b.                 \tag{7}
$$
这里 $\omega$ 从原稠密窗拉回，且 $|\langle a_1,\omega\rangle_{\nu_1}|\ge c_*$，$\|d\omega\|_{2,\mu_1}\le e^{-c_*L}$。$B$ 可增大固定量但不依赖 $b$。

证明 (5) 时，在 (4) 取 $q\xi$。用
$\mathcal L_\Delta\xi=\iota_\Delta d\xi+d\iota_\Delta\xi$，第一项收到 $\widehat c$ 中，第二项因 $\langle a,d(q\iota_\Delta\xi)\rangle_{\nu_t}=0$ 只留下 $dq$。具体余项以 $\nu_t$ 配对为
$$
 \begin{aligned}
   \langle e_t,\xi\rangle_{\mu_t}
       ={}&\langle c,dq\wedge\xi\rangle_{\nu_t}
            +\langle a,dq\wedge\iota_\Delta\xi\rangle_{\nu_t}\\
          &+\langle a,(D_{\bar m}q)\xi\rangle_{\nu_t}
            +\lambda\langle a,\nabla_{\nabla q}\xi\rangle_{\nu_t},\\
 D_{\bar m}={}&\partial_t+\bar m\cdot\nabla+\lambda\Delta_{\rm flat}/2 .
 \end{aligned}                                                      \tag{8}
$$
$D_{\bar m}q$ 只作用在标量上。所有项在 $\mathcal B_t$ 内，可据 $\nu_t\le e^2\mu_t$ 换权。$a,c$ 的矩在这里也可用 $\mu_t\le e^2\nu_t$。同样的换权在 $|R|\le2$ 上给 (6)。原配对的差按 (3) 的 $\nu_1$ 部分估计。

在创新表上，$D_{\bar m}q=(\zeta''(R)-\zeta'(R))|\Delta|^2/2$。末项按 $\nu_t$ 分部积分，得到与 $\xi$ 配对的
$$
       a\big(H_{\mu_t}dq+\Delta\cdot\nabla q\big)
                                    -\nabla_{\nabla q}a ,
$$
其中 $H_{\mu_t}$ 为 $d$ 的加权伴随，因 $-\nabla\log\nu_t=-\nabla\log\mu_t+\Delta$。逐坐标分部积分或[加权平方恒等式 (3)](analytic.md#两个演化恒等式)给
$$
         \|H_{\mu_t}dq\|_2^2
            \le \|\nabla dq\|_2^2+t^{-1}\|dq\|_2^2 .                \tag{9}
$$
这一步不取 $\Delta_{\rm flat}q$ 和负对数密度梯度的单独上界，两者相消后只用一形式的范数。故按前述估计，(9) 开方后为固定幂乘 $(1+t^{-1/2})$ 和 (3) 的固定正幂。

在确定性表上，$\mu,\nu$ 各自解速度 $m,\bar m$ 的连续性方程，故 $D_{\bar m}R=H_{\mu_t}\Delta^\flat$，$\Delta^\flat$ 为向量的欧氏对偶。由 $-\nabla^2\log\mu_t=I-t^2 C$，有
$$
         \|H_{\mu_t}\Delta^\flat\|_2^2
                           \le\|\nabla\Delta\|_2^2+\|\Delta\|_2^2 .
$$
乘在其前面的 $\zeta'(R)a$ 在 $\mathcal B_t$ 内，用四阶矩及 (3) 即有稀有因子。两种情形中分部积分可先在有限维截紧再放开，各固定表的后验矩随数据至多多项式增长。这样 (8) 全部成为零阶配对。固定使用有限个低阶矩，只对 (3) 选择任意大的 $p$，得到 (7)。余项全程未对辅助方向的真窗求平移导数。

## 在大表上做时段截断

取[实际伸长的截断](partition.md#有限表的目标)
$\chi_r=\chi(NZ_{k,N}(r)-u)$，$\mathcal E=\{NZ_{k,N}(0)\ge u\}$。$\chi_r$ 及传播一律使用 $D$ 的真实系数。记
$$
             R_* = C_b M^{D_*}(L^B\delta^\eta)^b.
$$
我们证明对任一固定 $p>1$，
$$
  c_*\le
    C M^{D_*'}e^{u-c_*L}+C e^{u+2} R_*
          +C_p N M^{D_p'} e^{(1+\alpha_k/N)u}\Pr(\mathcal E)^{1-1/p}.
                                                                    \tag{10}
$$
这里 $D_*',D_p'$ 也不含 $D$ 的维数，$D_*'$ 不依赖 $p,b,N$。

对确定性表，(5) 沿流积分给
$$
 \begin{aligned}
       \widehat a_1&=H_{\mu_1} B+E_1,\\
       B(Y_1)&=\int_0^1\mathop{\bigwedge}\nolimits^4
                                        J_{s,1}\widehat c_s(Y_s)\,ds,\\
       E_1(Y_1)&=\int_0^1\mathop{\bigwedge}\nolimits^3
                                        J_{s,1} e_s(Y_s)\,ds .
 \end{aligned}
$$
这是局部恒等式，取紧支测试沿流拉回并用 $d$ 的交换性即可。初值为零。与 $\chi_0\omega$ 配对，$E_1$ 的费用至多 $e^{u+1}R_*$，因在截断支撑上所有子段三次伸长都有这个上界。$B$ 与外微分的配对按[确定性截断](partition.md#确定性逆热流中的截断)的 (8)–(9)，用 (6) 估计源，另以 (7) 换回末端配对，即得 (10)。

对创新表，按[末段截断 (10)–(11)](partition.md#创新实验中的末段截断)，把 $a_s$ 换成 $\widehat a_s$，$d a_s$ 换成 $\widehat c_s$。由 (5) 多出
$$
         \int_s^t\langle e_w,G_{w,t}F_t\rangle_{\mu_w}\,dw,\qquad
                          F_t=E_W[\chi_t\varphi_{t,1}^*\omega].
$$
时间分割充分细时，$G_{w,t}F_t$ 中的三次伸长在 $\chi_t$ 支撑上至多 $e^{u+2}$，故多出项加总至多 $e^{u+2}\|\omega\|_\infty R_*$。可把 $\|\omega\|_\infty$ 的固定幂计入 $D_*$。在[同一公式 (11)](partition.md#创新实验中的末段截断)的末行，用
$$
          |\chi_t-\chi_s|
              \le C N\mathbf1_{\mathcal E}
                               \int_s^t\Lambda_k(A_w)\,dw
$$
代替确定上盖。由 Hölder，$\widehat a_s$ 与 $\Lambda_k(A_w)$ 各用 $2p$ 阶。外微分截断时同样对 $\widehat c_s$ 与 $\int_0^1\|\nabla A_w\|\,dw$ 各用 $2p$ 阶。此处 $\nabla A$ 的 Hilbert–Schmidt 范数即三阶后验累积量的范数。由 (6) 及[全阶累积量 (3)](continuum.md#同时增读与累积量)即有统一的 (10)。

说明创新表中暂用的有界性。固定有限 $D$，先只把实际 $\mu$ 对应的信号按半径 $K$ 截断，参考 $\nu$、$a,c,\omega$ 不动。此时 (4)–(5)、(8)–(9) 及全部分段恒等式照用截后 $\mu$、$R$ 成立。分割可依赖 $K,D$，因为只在保证每一小段损失至多一时用确定上界。最后估计中只保留实际 $\Lambda_k(A),\nabla A$ 的矩，(7) 右端的稀有量先以截后两份律在 $|R|\ge1$ 处的概率估计。对于 (3) 也可直接使用截后密度的整段创新式和停止时刻，此时上盖先写成 $\Delta$ 的时间一阶及二阶积分矩的常数倍再取相应幂。初始末端配对用 (7) 的证明，$d\omega$ 先用其截后报告下的二阶范数。

令 $K\to\infty$。在固定有限表上，耦合相同的真信号及观测布朗运动，报告几乎必然终将一致。截断前后的后验矩在每个正时刻收敛，且对所有固定阶一致可积。实际后验可用 Jensen，参考表的均值、协方差及固定阶导数在任意给定表上随数据至多多项式增长，常数可依赖 $D$，对 $0\le t\le1$ 一致。后者由有限个磁窗的平方指数矩和似然分母的 Jensen 下界即得。因而 $\Delta$ 的上述积分矩和实际累积量的矩均收敛到原来的量，(3)、(6)、(7) 及各固定阶上界在送极限后恢复。$\widehat a,\widehat c$ 若用 (6) 的换权证明，直接使用不动的 $a,c$ 和这些矩即可。$d\omega$ 有全空间多项式上界，二阶亦收敛。由[连续性 (6)](partition.md#斜投影和连续性)，$\limsup_K\Pr(\mathcal E_K)\le\Pr(\mathcal E)$，因事件在阈值处取闭端。故得到未截断有限表的 (10)，上盖完全不依赖 $\dim D$。

## 先定中间表再送全表

给定 $\epsilon>0$，先取 $p$ 足够大使
$$
        (1+\alpha_k/N)/(1-1/p)
                              \le 1+\alpha_k/N+\epsilon/3
$$
对全部 $N\ge1$ 成立。若 (10) 前两项和小于 $c_*/2$，就有
$$
        \Pr(\mathcal E)\ge c_{\epsilon,N}
                    M^{-D_\epsilon} e^{-(1+\alpha_k/N+\epsilon/3)u}.
$$
在此取 $\delta=L^{-P}e^{-\theta u}$。先取 $\theta>0$ 使 $\theta D_\epsilon<\epsilon/3$，还可令 $\theta\le1$。线性区间常数 $c>0$ 按 $D_*'$ 和 $c_*$ 取足够小，使 $M^{D_*'}e^{u-c_*L}$ 可忽略。另取固定 $P$ 使 $P\eta>B$，再取 $b$ 足够大使
$$
          b\eta\theta>1+D_*\theta,\qquad
                    b(P\eta-B)>(P+1)D_* .
$$
这样第二项也可忽略，且 $c$ 与最后的 $p,b,\theta,P$ 无关。得到 (1) 的有限 $D$ 一致版本。

对每个 $L,u$，固定该 $E$，令 $D$ 增至全表。因已有统一下界，只需普通依概率收敛。由[创新表投影极限](continuum.md#在同一轨道上比较协方差)或[逆热流反向比较](../interior/white.md#反向比较)，$A_t$ 在时间一阶算子距离下收敛。再用 (6) 的连续性和闭端阈值，得到 (1)。最后由伸缩换元允许任意固定振幅。与[直接投影时段](partition.md#全表的时段)相比，此处无须把时段伸长以超过 $e^{-u/(kN)}$ 的精度逼近，故 $N=1$ 也适用。
