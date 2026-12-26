# 用一枚实频和一枚虚频检验热磁化率

**研究推导，待复核。** [局部盒热差判据](spread.md)的一条平行路线。三维最近邻自由 XY，在 $0<\beta<\beta_\chi$ 上记 $m=m(\beta)$、$\xi=1/m$、$H_n=\sum_{x_t=n}G_\beta(x)$，沿一根坐标轴取
$$
 L_\beta(s)=\sum_{n\in\mathbb Z}H_ne^{sn},\qquad
 F_\beta(k)=L_\beta(\mathrm i k)=\widehat G_\beta(k e_t),\qquad
 \chi=L_\beta(0).
$$
$L_\beta(s)$ 定义在 $|\operatorname{Re}s|<m$。令 $b(T)=m^{-1}(1/T)$，$\chi(T)$ 在长度自变量下表示 $\chi(b(T))$。$X_T$ 始终是**临界**盒和，$F_c$ 是[临界轴谱代表](../../../ising-to-o-n/work/large-charge/exponent.md#轴向谱的单步降幅)，$F_c(1/T)\asymp X_T$。

## 命题

令 $s_\beta>0$ 由
$$
                        L_\beta(s_\beta)=2\chi                         \tag{1}
$$
确定。用 $\dot L_\beta(s)$ 表**固定频率**时的逆温偏导，$\chi'$ 对逆温求导。每个大 $T$ 测两个无量纲非负量
$$
 \begin{aligned}
 P_T &=X_T \sup_{b(T)\le\beta\le b(2T)}
                 \left(\frac1{F_\beta(1/T)}-\frac1\chi\right),\\
 Q_T &=\frac1{\chi(2T)}
           \int_{b(T)}^{b(2T)} \dot L_\beta(s_\beta)\,d\beta .
 \end{aligned}
$$
有无条件估计
$$
          \boxed{\qquad \chi(2T)\gtrsim
                      \frac{X_T}{P_T Q_T}.\qquad}                   \tag{2}
$$
特别地，若 $P_T Q_T$ 在全部大二进 $T$ 有界，则对全体大实数 $R$ 有 $\chi(R)\asymp X_R$。还得到
$$
        g_{b(R)}(\lfloor 3R\rfloor)\asymp X_R/R^3                 \tag{3}
$$
于临界盒和有向内幂界 $X_l/X_R\le C(l/R)^\alpha$、$\alpha>0$ 的每个 $R$。这是[磁可见性判据](limit.md#一个二阶矩与一个层谱检验)的原格形式，给热磁非退化，未得出可见质量恰等于 $1$。若只在一个长度序列上有 $P_TQ_T\le C$，结论是 $\chi(2T)\asymp X_T$ 沿该列成立。

一组较强而便于使用的输入为
$$
  \boxed{\begin{aligned}
  F_\beta(m)^{-1}-\chi^{-1}&\lesssim F_c(m)^{-1},\\
  \dot L_\beta(s_\beta)&\lesssim\chi' .
  \end{aligned}}                                                   \tag{4}
$$
实频项也可取 $m$ 的任一固定正倍数，虚频项从 (1) 到达，毋须测到发散边界。第二行内只出现一个实际温度。若两行对充分近临界的温度成立，则有加强
$$
                 \chi(2T)-\chi(T)\gtrsim X_T .
$$
**(4) 尚未对 XY 证明。** 下文给出频率矩阵条件及直接从能量估计得到的范围。

## 一枚频率把磁化率加倍

按[整层谱](inversion.md#整层谱的原子)写 $H_n=\int v^{|n|}\,d\rho(v)$。将 $(1+v)/(1-v)d\rho(v)/\chi$ 推到 $w=v/(1-v)^2$，得概率 $\pi$，支撑在 $[0,1/(4\sinh^2(m/2))]$。上端有正原子。于是
$$
 \frac{L_\beta(s)}\chi
   =\int\frac{d\pi(w)}{1-4w\sinh^2(s/2)},\qquad
 \frac{F_\beta(k)}\chi
   =\int\frac{d\pi(w)}{1+4w\sin^2(k/2)},\qquad
 \xi_2^2=\int w\,d\pi(w).
$$
$\xi_2^2=\sum_x x_t^2G_\beta(x)/(2\chi)$。第一式在 $0<s<m$ 连续严格递增至无穷。且
$$
                  m/\sqrt2\le 2\operatorname{arsinh}
                    \big(\sinh(m/2)/\sqrt2\big)\le s_\beta<m ,      \tag{5}
$$
左端用 $\sinh$ 的凸性。令 $u=4\sinh^2(s_\beta/2)$，$h=(1-uw)^{-1}$。在 (1) 下，
$$
 \frac{\partial_s L_\beta(s_\beta)}\chi
     =\coth(s_\beta/2)\int h(h-1)\,d\pi,\qquad
   1=\left(\int(h-1)\,d\pi\right)^2
       \le u\xi_2^2\int h(h-1)\,d\pi .                              \tag{6}
$$
后一式是 Cauchy–Schwarz，取第二因子的平方为 $(h-1)/h=uw$。当质量尺度在整格磁化率中几乎不可见时，$\xi_2 m$ 小，(6) 强迫加倍位置的斜率很大。

实轴上 $k\asymp m$ 时有
$$
       \frac1{F_\beta(k)}-\frac1\chi
          \asymp \frac{m^2\xi_2^2}{\chi} .                           \tag{7}
$$
因为 $0\le4w\sin^2(k/2)\le C$，把第二个谱公式从一扣除即得。因此 (4) 第一行给 $P_T\lesssim1$。

## 频率移动与热差

$\beta\mapsto s_\beta$ 局部绝对连续。在每个固定的 $(\beta,s)$，$0<s<m(\beta)$，取小温度频率矩形使谱隙留有严格余量。由[逐键上界 (3)](inversion.md#温度导数的两侧)，
$$
        0\le\dot L_\beta(s)\le (2+\cosh s)L_\beta(s)^2
                  \qquad(s\text{ 实}).                              \tag{8}
$$
矩形内用最大温度与最大绝对频率的可和上盖，允许对每一层在逆温上积分后求和，另可保留任意固定次数的频率导数。因而在一个同时的满测度温度集上有逐键公式和移动频率的链式法则。具体地，层导数逐项取共同 Lebesgue 点，绝对可和上盖控制余尾。$\partial_s L>0$ 在加倍根附近有正下界，由差商即给根的局部 Lipschitz 性。

对 (1) 作全微分，保留两种导数的区别。由 $\dot L_\beta(s_\beta)\ge\dot L_\beta(0)=\chi'$，以及 (5)–(7)，
$$
 \left|\frac{d}{d\beta}\log s_\beta\right|
   =\frac{|\dot L_\beta(s_\beta)-2\chi'|}
             {s_\beta\,\partial_s L_\beta(s_\beta)}
   \lesssim\frac{m^2\xi_2^2}\chi\,\dot L_\beta(s_\beta)
   \lesssim \frac{P_T}{X_T}\dot L_\beta(s_\beta).                   \tag{9}
$$
最后一项在 $b(T)\le\beta\le b(2T)$ 使用。由 (5)，$\log s_\beta$ 的两端差至少为 $\tfrac12\log2$，对 (9) 积分得 (2)。若有 (4)，则积分上界可改为 $C(\chi(2T)-\chi(T))/X_T$。上述推导未要求 $s_\beta$ 自身单调。由[几何尾界](limit.md#同一格距和磁单位)还有 $\chi(2T)\lesssim X_T$，以单调性和固定倍率比较填入所有实数即可。

## 实频的矩阵条件

在只需正小频率 $k=1/T$ 时，一个足够的半正定序是
$$
          \dot F_\beta(k)\ \le\
               \frac{\chi'}{\chi^2} F_\beta(k)^2
         \qquad (b(T)\le\beta<\beta_\chi).                          \tag{10}
$$
它要求在该区间内几乎处处成立，**上界的系数是一**。按 $\beta$ 积至临界，得 $F_\beta(k)^{-1}-\chi^{-1}\le F_c(k)^{-1}$。若只给一列可和侧逼近定义 $F_c$，沿该列取极限即可。第一行 (4) 的隐常数不受此系数一的限制。实际只需
$$
 \int_{b(T)}^{\beta_\chi}
     \left(\frac{\dot F_\beta(1/T)}{F_\beta(1/T)^2}
                   -\frac{\chi'}{\chi^2}\right)_+\,d\beta
                    \lesssim X_T^{-1}.                              \tag{11}
$$
这只测累计的错误方向。不能把 (10) 的系数一任意放大后照用，因为余项 $C/\chi$ 可能远大于 $1/X_T$。

要在实空间测试 (10)，令 $\mathcal H_{ij}=H_{i-j}$ 为整层核，$\dot{\mathcal H}_{ij}=\sum_{x_t=i-j}\partial_\beta G_\beta(x)$。对 Fourier 支撑在指定低频带的 $\ell^2$ 测试 $v$ 检验
$$
             \langle v,\dot{\mathcal H}v\rangle
                          \le \frac{\chi'}{\chi^2}\|\mathcal H v\|_2^2 .
$$
这恰是该频带上的 (10)，因两侧卷积核可和，乘子连续。还可用更强的三维卷积矩阵版本，低频带需覆盖所测轴点的邻域。它允许有符号测试。逐点的 Ginibre 导数非负或以 $G*G$ 卷积逐点上盖都没有直接给出这种带符号的比较。

## 虚频和原格能量

以 $W_\beta(x)=\partial_\beta G_\beta(x)$ 表[局部热差 (2)](spread.md#只用一项输入)的逐键协方差和。几乎处处有 $\chi'>0$，仅一条最近邻键的自身方差即为正。于是 (4) 第二行正是
$$
       \sum_x\cosh(s_\beta x_t)\frac{W_\beta(x)}{\chi'}\lesssim1 .     \tag{12}
$$
以 $G_\beta/\chi$ 抽样，这个矩恰为二。这里改用**热导数的归一化分布**，只需一个指数矩，不要求其逐点受磁分布控制。

由[整层二荷幂降 (4)](warm.md#层谱原子和定温宽度)，(8) 在 $|s|<m$ 可改成 $C\xi^{-\delta}L_\beta(s)^2$。理由是层导数中每个二荷项均至多 $C\xi^{-\delta} H_iH_j$，按平移差指数加权仍保持卷积。故在 (1) 处只有
$$
        \dot L_\beta(s_\beta)\lesssim \xi^{-\delta}\chi^2 .
$$
这和 $\chi'$ 自身的上盖同阶，没有给出 (12)。用 (9) 反向可知，若 $P_T$ 有界而 $\chi(2T)/X_T$ 趋零，则 (12) 的左端在该倍增温区以 $\chi' d\beta$ 加权的平均至少有 $cX_T/\chi(2T)$ 阶的发散。

## 只控制虚频的部分结果

若只知 $Q_T\lesssim1$，在 $\chi(2T)\le A\chi(T)$ 的区间上仍有
$$
              \xi_2(b(2T))\gtrsim_A T .
$$
事实上在此区间 $\chi\xi_2^2$ 随 $\beta$ 不减，将 (9) 中间项估成
$$
       \frac{C}{T^2}
           \frac{\chi(2T)\xi_2^2(b(2T))}{\chi(T)^2}
                                      \dot L_\beta(s_\beta)
$$
再积分即可。对 $T=2^j$ 考虑前 $N$ 个指标，因 $\chi(2^N)\lesssim 2^{pN}$，坏步 $\chi(2T)>2^A\chi(T)$ 所占比例的上极限至多为 $p/A$。故若全部大二进 $Q_T$ 有界，可以在下密度任意接近一的指标上取得当前热图磁单位的有隙非退化。这里单位为 $\chi(2T)$，由[整层尾与位移二阶矩](limit.md#一个二阶矩与一个层谱检验)取极限。没有从单一虚频比较推出临界磁单位也可用。

## 固定的有限倍数控制可见谱底

把 (1) 右边改为 $\Lambda\chi$，$\Lambda>1$ 固定，根记为 $s_{\beta,\Lambda}$，$Q_T$ 也相应改为 $Q_T(\Lambda)$。有以下独立于[虚频边界比较](pole.md#一项弱比较及其后果)的判据。

取一列 $R\to\infty$ 使
$$
                  \liminf_R\chi(R/v)/X_R>0\qquad(v>0)
$$
成立。例如 (2) 下 $P_T Q_T$ 在所有大二进 $T$ 有界就够。假定 $Q_T(\Lambda)$ 在这些 $T$ 上有界，允许上界依赖 $\Lambda$。那么每一个固定 $u>0$ 处，逆温 $b(R/u)$ 的磁极限必有非零分离二点，且
$$
        \boxed{\qquad
                  u\le M_u\le \sqrt{\frac{\Lambda}{\Lambda-1}}\,u .
        \qquad}                                                       \tag{13}
$$
这里 $M_u$ 是[层谱中可见的质量](limit.md#一个二阶矩与一个层谱检验)，纯接触时暂记为无穷。特别地，原先 $\Lambda=2$ 的一项检验就给上界 $\sqrt2\,u$。若对任意大的固定倍数分别成立，则每个 $u$ 均有 $M_u=u$。这个结论不要求各固定倍数的常数在 $\Lambda\to\infty$ 时一致，也没有预设原格原子相对磁化率的振幅。

证明固定 $u$ 及给出热磁极限的子列。若违反上界，选 $v_1>u$、$D<M_u$ 使
$$
                         \sqrt{\Lambda/(\Lambda-1)}\,v_1<D .
$$
考虑 $u\le v\le v_1$ 的全部逆温 $\beta=b(R/v)$。把[层谱](limit.md#一个二阶矩与一个层谱检验)按 $E=-R\log z$ 推前，$z$ 为单步转移值，用当前的 $\chi$ 归一成概率 $\pi_{\beta,R}$。则
$$
                 \sup_{\beta}\pi_{\beta,R}([0,D])\longrightarrow0 .      \tag{14}
$$
事实上取 $n=\lceil Rt\rceil$、$t>0$。每个分量在 $n$ 及更大层的归一质量为 $z^n/(1+z)$，对 $E\le D$ 至少为 $e^{-Dn/R}/2$。整层和由 Ginibre 放大至逆温 $b(R/u)$，而所有 $\chi/X_R$ 由最热端 $v_1$ 一致下盖。故 (14) 左边的上极限至多为 $C e^{Dt}$ 乘最冷端极限的右尾。该尾至多 $C'e^{-M_u t}$，纯接触时为零。令 $t\to\infty$ 得 (14)。此处未要求变动的 $v$ 先有磁场极限。

在当前温度令
$$
 h(E)=\left(1-
        \frac{\sinh^2(s_{\beta,\Lambda}/2)}{\sinh^2(E/(2R))}\right)^{-1},
 \qquad B_{\beta,\Lambda}=\int h(h-1)\,d\pi_{\beta,R}.
$$
$\int h=\Lambda$，且 $E\ge v$、$s_{\beta,\Lambda}<v/R$。当 $E>D$ 时 $h(E)\le(1-(v_1/D)^2)^{-1}<\Lambda$，故 $[0,D]$ 上的 $h$ 积分有一致的严格正下界。由 (14) 及 Cauchy，
$$
    \inf_{\beta}B_{\beta,\Lambda}\to\infty,\qquad
        \sup_{\beta}\left|R s_{\beta,\Lambda}-v\right|\to0 .            \tag{15}
$$
第二式因为若 $s_{\beta,\Lambda}$ 低于 $m=v/R$ 一个固定比例，则全部 $h$ 都有界。

另一方面，由 (6) 第一式的同一计算，
$$
 \left|\frac{d}{d\beta}\log s_{\beta,\Lambda}\right|
      \le C_\Lambda\frac{\dot L_\beta(s_{\beta,\Lambda})}
                                 {\chi B_{\beta,\Lambda}}.
$$
所取温区由有界多个二进区间覆盖，$\chi\gtrsim X_R$ 在所取温区一致成立，而覆盖区间的最冷端各有 $\chi(2T)\lesssim_{u,v_1}X_R$。所以 $Q_T(\Lambda)$ 有界及 (15) 使对数频率的总变化趋零。两端实际差却趋于 $\log(v_1/u)>0$，矛盾。下界 $M_u\ge u$ 来自正层谱。

本节只对一个固定倍数使用积分上盖。若希望直接从这个倍数取得磁化率比较，在 (5) 中将 $1/\sqrt2$ 换为 $\sqrt{1-1/\Lambda}$，(6) 第二式的左边换成 $(\Lambda-1)^2$。当 $\Lambda>4/3$，两端对数差仍有正下界，故 (2) 的证明原样给 $\chi(2T)\gtrsim_\Lambda X_T/(P_T Q_T(\Lambda))$。
