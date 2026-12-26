# 普通盒和超一次增长下两枚弱端的命中

**原格条件定理，研究推导待复核。** 三维最近邻铁磁 XY 取磁化率端点 $\beta_\chi$ 的零场自由态。在[两枚弱端的乘积上界](../aperture/product.md)中，把普通盒和的超三半增长放宽为超一次。这里不预设全格距磁场极限、柱曲率界或二荷磁化率的下增长。

## 结论

沿用[单根命中](../column/history.md)的两个假设。记 $g_s=G_\infty(0,se_1)$ 为全格复点积轴值，$X_s=\sum_{i\in Q_s}G_\infty(0,i)$，$b_s^2$ 为轴距 $s$ 的二荷二点，即 $C_\infty(2\cdot0-2s e_1)$，$\Gamma_s=s^3 b_s$。

* 对某个 $1<q<2$，$X_l/X_s\lesssim(l/s)^{3-q}$ 于 $1\le l\le s$。
* 按盒方差归一的磁场没有高斯弱聚点。

取充分大的固定整数 $L$。有限自由原格图在 $Q_{Ls}$ 内完整，外部可任意减弱格边和振幅。$x,y$ 是两枚外端，在这座大盒以外，允许重合。当前图零场复点积为 $G$，$\mu_{xy}$ 为质量 $G(x,y)$ 的[普通桥](../arm/vacuum.md#记号与抽路)，用 $T_D$ 表路在 $D$ 中的实际时间。则 $F=\operatorname{unif} Q_{3s}$ 时
$$
 \boxed{\begin{aligned}
   \mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
          &\le C\,G(x,F)G(y,F)/g_s,\\
   \mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
          &\le C\,\Gamma_s^{-1}\int T_{Q_{10s}}\,d\mu_{xy}.
 \end{aligned}}                                                      \tag{1}
$$
特别，[两弱端命中常数](layer.md#条件和结论)一致有界。此处只将它作为零场比较，不用该文的 W、H 推论。

第一个上界的证明要在一条路径上选出许多小窗，再将路径的后段改接到大窗 $F$。当第二根 $y$ 在某些小窗上的响应太大时，直接对所有选窗使用 Cauchy 不够。下面先用二点行和给该响应找出一份概率表的势上盖。把势大且支撑半径也大的部分预先避开。其余高响应窗在一个固定半径以上才开始稀疏，对它们把改接的后段直接拼回初图即可。

## 一份概率表的势

取 $s$ 大、$K\ge2$ 为二的整数幂，$t=\lfloor s/K\rfloor$，以下总取 $s\ge 2K$。网格 $\mathcal Z=t\mathbb Z^3\cap Q_{2s}$，$U_z=\operatorname{unif} Q_{3t}(z)$，$d(z,z')=|z-z'|_\infty/t$。令
$$
   X=G(x,F),\quad Y=G(y,F),\quad
   A_z=G(y,U_z)/Y,\quad R=g_t/g_s,\quad
   k(z,z')=\frac{g_{t(1\vee d(z,z'))}}{g_s}.
$$
若 $X$ 或 $Y$ 为零，则穿过 $Q_s$ 的路径权为零，以下设两者为正。由[普通历史 (2)](../column/history.md#尺度输入)，有
$$
       X_l\asymp l^3g_l,\qquad c\,r/l\le g_l/g_r
                            \le C(r/l)^q,\qquad 1\le l\le r .
                                                                    \tag{2}
$$
特别地，所有固定倍率的比较都可统一使用。由[完整内区二点 (3)](../column/history.md#完整内区的单点)，$G(i,F)\asymp g_s$ 于 $Q_{3s}$。

存在网格上的一份概率表 $\nu$ 满足
$$
        \boxed{\qquad
              A_z\le C\sum_{z'\in\mathcal Z} k(z,z')\nu(z')
                         \qquad (z\in\mathcal Z).
               \qquad}                                             \tag{3}
$$
同一结论对 $x$ 也成立，概率表可以不同。事实上对任意非负网格权 $a_z$，置 $f=\sum_z a_z U_z$。在从 $y$ 到 $F$ 的[零背景开迹 (1)](../../switch/background.md#定理)上给每个不同访问点 $i$ 计一次 $f(i)$。其总质量为 $Y$，一次矩至少 $c g_s G(y,f)$，二次矩至多
$$
        4\sum_{i,j} f(i)f(j)G(y,i)G(i,j)G(j,F)
              \le C g_s G(y,f)\max_{i\in\operatorname{supp} f}G(i,f).
$$
若 $y$ 带振幅，先吸入边，再把其读数乘在测度外。Cauchy 给
$$
    \sum_z a_z A_z\le C\max_{i\in\operatorname{supp} f}
                             G(i,f)/g_s
                     \le C'\max_{z'}\sum_z a_z k(z,z').
$$
末步用 $i$ 所属的一个窗 $U_{z'}$。近处逐窗用 (2) 的行和，远处用全格点值。对 $a$ 的概率单纯形和 $z'$ 的混合用有限极小极大，即得 (3)。

## 在有限多个倍率中选择

固定
$$
      \tfrac12<c_0<1,\qquad c_0(q-1)<\tfrac12 .
$$
写 $\eta=2-q>0$，再取 $\delta>0$ 充分小，使
$$
      c_0(q-1)<\tfrac12-4\delta,\qquad
                (2c_0-1)\eta>10\delta .
$$
对二进 $H$ 置 $Z(H)=H^2g_s/g_{\lfloor s/H\rfloor}$。任给充分大的 $m_0$，存在只依赖 $m_0$ 和固定参数的 $m_*$，对每个充分大的 $s$，可选 $m_0\le m\le m_*$，使
$$
      K=2^m,\qquad H_0=2^{\lfloor c_0m\rfloor},\qquad
                  Z(K)\le K^{-6\delta} Z(H_0)^2 .                   \tag{4}
$$
确实令 $m_{i+1}=\lceil m_i/c_0\rceil$，则 $\lfloor c_0m_{i+1}\rfloor=m_i$。由 (2)，$u_i=\log_2 Z(2^{m_i})/m_i$ 介于 $\eta-O(1/m_i)$ 和 $1+O(1/m_i)$ 之间。在每次 (4) 失败时，
$$
       u_{i+1}> 2(m_i/m_{i+1})u_i-6\delta
                               \ge u_i+\delta .
$$
最后一步只需 $m_0$ 足够大。取多于 $2/\delta$ 步即矛盾，事先把 $s$ 取到大于最后一个倍率的两倍即可。还由 (2)，$H_0\le H\le K$ 时 $Z(H)\ge c Z(H_0)$。允许倍率随 $s$ 变动，后面用到的小量只需对这一张**有限**倍率表同时成立。

## 大响应窗的覆盖

以下采用 (4) 的倍率。存在确定的坏中心集 $\mathcal B\subset\mathcal Z$，可以用总半径至多 $C K^{1-\delta/2}$ 的网格球盖住，每球网格半径至少一。对余下的高响应中心
$$
                   \mathcal E=\{z\notin\mathcal B:
                              A_z\ge K^{1/2-\delta}\}
$$
有
$$
       \boxed{\qquad
            \frac1R\sum_{z\in\mathcal E} A_z G(x,U_z)
                                       \lesssim K^{1-3\delta}X.
              \qquad}                                              \tag{5}
$$
这项求和可以用全部这样的中心，既不要求在一条路上，也不含任何待估计的命中常数。

为证，按 $A_z\in[\lambda,2\lambda)$ 分档，$\lambda=2^j K^{1/2-\delta}$，$j\ge0$。由 (3) 和 (2)，$A_z\le C R\lesssim K^q$，只有 $O(\log K)$ 档。下文 $B(z,d)$ 用网格距离，$d$ 取二进整数 $1\le d\le128K$。在每一档中由 (3) 及二进壳求和，取使
$$
                \nu(B(z,d))\ge
                    \frac{c\,\lambda g_s}{g_{td}\log(2K)}
                                                                    \tag{6}
$$
成立的最大 $d$，其中 $c>0$ 是充分小的固定数。对 $d=1$，重合的中心也在此球中。对最大半径 $128K$，(6) 已不成立，因其右侧趋于无穷。记这一子档为 $\mathcal E_{\lambda,d}$。在子档中取极大的一组两两距离大于 $2d$ 的中心。它们的 $d$ 球互离，$2d$ 球盖住整个子档。由 (6) 得球数至多 $C(\log(2K))g_{td}/(\lambda g_s)$。

若
$$
                  \lambda>K^\delta (d/K)\,g_{td}/g_s ,             \tag{7}
$$
将整个子档加入 $\mathcal B$。每份这样的覆盖半径之和至多 $C K^{1-\delta}\log(2K)$，对 $O((\log K)^2)$ 份求和得到所需总量。

对其余子档，$d\le K$，否则 (7) 必定成立。取 $H=K/d$。由 (2) 及 (7) 的反面，
$$
      K^{1/2-\delta}\le\lambda\le C K^\delta H^{q-1},
                 \qquad H\ge H_0
$$
后一步用了 $c_0$ 的选择。现在任一网格球 $B(z',r)$，$d\le r\le 8K$，其中该子档的点数至多
$$
                         C d^3 g_{td}/g_{tr}                       \tag{8}
$$
这里取 $r$ 二进即可。若球中有该档的点 $z$，所用覆盖中 $2d$ 球与此球相交的中心，其 $d$ 球全在 $B(z,8r)$ 中。它们各有 (6) 的下界。而在 $z$ 处 $8r>d$，由最大性，(6) 在 $8r$ 时严格失效。相除后得到相交的覆盖球数至多 $C g_{td}/g_{tr}$，每球计 $C d^3$ 个点，得 (8)。

因此对任一 $z'$，
$$
        \sum_{z\in\mathcal E_{\lambda,d}} k(z,z')
                \le C d^3 (g_{td}/g_s)\log(2K).
$$
距离至多 $d$ 的项由 (2) 逐壳求和，因 $q<3$。以上的距离直接用 (8)。把 (3) 用于根 $x$，子档在 (5) 中的贡献至多为 $C X\log(2K)$ 乘
$$
 \begin{aligned}
       \lambda d^3\frac{g_{td}}{g_t}
          &\le K^\delta \frac{d^4}{K}\frac{g_{td}^2}{g_s g_t}
           \lesssim K^{1+\delta}\frac{Z(K)}{Z(H)^2}
           \lesssim K^{1-5\delta}.
 \end{aligned}
$$
这里 $td$ 与 $\lfloor s/H\rfloor$ 可差一个固定倍数。末步用 (4)。对所有档求和并吸收对数即证 (5)。

## 在线选窗绕开大团

沿用[按已选中心减小新权](../aperture/product.md#按已选中心减小新权)的网格、计数与首次入口。改动只在旧初始权 $w_z^0$ 上再乘
$$
    \psi_z=\min\left\{1,
              \left(\frac{1+\operatorname{dist}(z,\mathcal B)}
                         {K^{\delta/4}}\right)^{m_1}\right\},
               \qquad m_1>20/\delta .
$$
这里 $m_1$ 是另取的固定整数，与 (4) 的倍率指标无关。距离用网格单位，空集的因子为一。取 $0<\xi<\delta/4$，按同文 (4) 的势用已收的实际权递推，达到 $\delta_1 K$ 时停止添表，$\delta_1$ 充分小。保留其余关于首次磁矩损失的提前停止规则。

半径总和的界保证将所有坏球放宽 $K^{\delta/4}$ 后，它们在最大模半径轴上共占 $o(K)$ 个网格长度。故在[径向间隔的证明 (5)](../aperture/product.md#按已选中心减小新权)中，仍可选 $cK$ 个权因子为一的位置，初始权有固定正下界。邻近中心的 $\psi_z$ 比仍受固定常数控制。该文局部计数、累计权和命中权的证明不变。在 $\mathcal B$ 本身上即使把所有候选都收完，总权也至多 $C K^3 K^{-m_1\delta/4}\le C K^{-2}$。

## 与首入后的计费合用

若 (1) 首式失效，取[乘积上界纪录](../aperture/product.md#乘积上界的纪录) $A=A(s)\to\infty$ 及图、根，使
$$
             P=\mu_{xy}\{\gamma\cap Q_s\ne\varnothing\}
                            \ge A X Y/(2g_s)>0 .
$$
取 (4) 的 $K$。在 $\mu_{xy},\mu_{xF}$ 上都按上一节的规则选窗，仍在 $G(F,F)-G^p(F,F)$ 达到 $\eta_K g_s$ 时停止添表，$\eta_K$ 用所引文 (10) 的值。$p$ 表已读前缀留下的实际振幅。对每个入选中心 $z$，令
$$
      a_z=G^p(u,U_z),\qquad b_z=G^p(u,F),\qquad
      B_z=\mu^p_{uy}\{\text{后段命中 }Q_t(z)\},
$$
其中 $u$ 是首次进入 $Q_{(L+1)t}(z)$ 的点，未读这一步的停留。记 $\int_* d\alpha$ 是用每座窗的权 $w_z$ 对这批前缀积分再求和，不含后段。只在求和时略去 $\mathcal B$ 的项。所引文 (9) 给初图命中 $Q_{5s/2}$ 的质量至多 $CP$，故略去项至多损失 $C K^{-2}P$ 的命中积分。由该文 (11)、(12)，
$$
 \begin{aligned}
             \int_* B_z\,d\alpha&\gtrsim K P,\\
             \int_* b_z\,d\alpha&\lesssim K X,\\
             \int_* (a_z/R)^2/b_z\,d\alpha&\lesssim_\xi K^{2\xi} X .
 \end{aligned}                                                       \tag{9}
$$
零分母时商取零。说明第三行适用范围。每座完整小窗的[二次损失 (3)](../aperture/product.md#一枚远端时的二次估计)已在 $q<2$ 下证明。停后对已知窗的行和只用 (2) 中 $g_l/g_r\gtrsim r/l$ 及网格球中已有总权上界。停前只需 $K/R\lesssim1$。因此在该文最后舍去高响应窗以前，三行均可用到 $q<2$。提前停止的例外质量至多 $CP/(A\eta_K)$，固定 $m_0$ 后 (4) 给出的候选 $K$ 有限，故仍是 $o(P)$。

对每份前缀用尺度 $t$ 的纪录，恢复第二根的初始响应，
$$
              B_z\le A\, a_z G^p(y,U_z)/g_t
                    \le (A Y/g_s) A_z a_z/R .
$$
对 $A_z<K^{1/2-\delta}$ 的部分，由 (9) 和 Cauchy 得
$$
       \int_{*,\,A_z<K^{1/2-\delta}} A_z a_z/R\,d\alpha
                          \lesssim_\xi K^{1-\delta+\xi} X .
$$
对 $z\in\mathcal E$，每座窗只在首次入选时计一次，权至多一。把后段接到 $U_z$，释放所有前缀选择条件，积分至多为 $G(x,U_z)$。故
$$
       \int_{*,\,z\in\mathcal E} A_z a_z/R\,d\alpha
                          \le\frac1R\sum_{z\in\mathcal E} A_z G(x,U_z)
                          \lesssim K^{1-3\delta}X .
$$
合并得到 $K P\lesssim K^{1-\delta+\xi}P$，这与取 $m_0$ 充分大矛盾。至此证得 (1) 首式。[一次有正条件概率的命中](../aperture/product.md#由一次有正条件概率的命中得到时间)只用该首式及 $q<2$ 下的[双窗到实际时间 (4)–(5)](../column/history.md#两根外腿的一访与时间)，直接得到次式。

全程在弱根尺度 $s$ 先定一份势，再作首入。没有假定任一弱根的逐点调和上界，也没有用已削弱图的根响应给初图的概率表重新定标。
