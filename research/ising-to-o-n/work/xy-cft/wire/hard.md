# 普通桥的命中常数反控硬端响应

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。用 $Q_s(c)=c+[-s,s]^3$，$g_s=a_s^2,\ b_s^2$ 为全格自由一荷、二荷轴值，$\Gamma_s=s^3 b_s$。在原图上以 $C(P)$ 表复荷矩，$C_S(P)$ 表 $S$ 中各角全硬钉为零时的读数，$m_S(x)=C_S(x)$。$\mu_{xy}$ 是单位为复点积的零场普通桥，$T_D$ 为它在 $D$ 上的实际总时间，$G(x,y)=C(x-y)$。以下 $G(x,F)$ 以概率窗 $F$ 为第二端。

固定[命中与时间](../kelvin/budget-hit.md#真实时间与条件)中的充分大整数 $L$。令 $\Lambda_L(r)$ 为下式所需的最小常数，约定至少为一，
$$
        \mu_{xy}\{\gamma\cap Q_r\ne\varnothing\}
           \le \Lambda_L(r)\,\Gamma_r^{-1}
                              \int T_{Q_{10r}}\,d\mu_{xy} .         \tag{1}
$$
允许任意有限自由原格子图，$Q_{Lr}$ 内最近邻边、顶点和单位振幅完整，外部允许任意删弱格边和振幅，$x,y$ 在 $Q_{Lr}$ 外。$L\ge 20$ 可固定，平移任意。每个 $r$ 的常数有限，见所引文。记
$$
           \Lambda_{\le R}=\max_{1\le r\le \max(1,\lfloor R\rfloor)}
                                                \Lambda_L(r).
$$

## 结论

任取固定 $\theta>0$。常数允许依赖 $\theta,L$。令 $V=Q_s$，$s\ge1$，图在 $Q_{4s}$ 内完整，$F$ 是 $Q_{3s}$ 上的均匀概率。对 $u\notin Q_{3s}$，
$$
                \boxed{\quad m_V(u)\le
                           C\Lambda_{\le\theta s}G(u,F)/a_s .\quad} \tag{2}
$$
图若在 $Q_{8s}$ 内完整，$x,y$ 在 $Q_{8s}$ 外，则
$$
 \boxed{\begin{aligned}
      C_V(x+y)
          &\le C\Lambda_{\le\theta s}^{\,2}
                       \mu_{xy}\{\gamma\cap Q_{4s}\ne\varnothing\}\\
          &\le C'\Lambda_{\le\theta s}^{\,3}\,
                         \Gamma_s^{-1}\int T_{Q_{6s}}\,d\mu_{xy}.
 \end{aligned}}                                                     \tag{3}
$$
在此也可把 $\Lambda_{\le\theta s}$ 统一换成单个 $\Lambda_L(\lfloor\eta s\rfloor)$，其中 $0<\eta\le\theta$ 是固定的足够小常数，半径小于一时用常数一。图的完整性只要求上述盒内的顶点、振幅和内部格边，外部只允许原格删弱。特别两端可以任意弱，也可在同一处。两式对非负端权按标签线性相加。求幂的次数不随可读端的响应大小改变。

## 一条路必经完整分隔层

先在 $V$ 上加任意有限非负纵场 $h$，其它位置无场。用 $K_h$ 表实际横向核，$m_h(u)=K_h(u,h)$。取 $r=\lfloor\eta s\rfloor$，$\eta>0$ 固定充分小。先设 $r\ge1$。用 $O_\eta(1)$ 座中心在 $\partial Q_{2s}$、半径 $r$ 的格盒 $J$ 覆盖该面。每座 $10J$ 都在 $Q_{3s}$ 内。取常数 $L'\ge L$ 足够大，再在选 $\eta$ 时保证 $L'\eta\le1/4$。这样 $L'J$ 与 $V$、$u$ 的距离均至少为 $s/2$，且其上原图完整。$L'J$ 对 $h$ 的角曲率有统一上界，由[相位曲率单调](../../lee/phase/rayleigh.md)补满原格并加大两端，再用[固定比例的接线分片](../../lee/series.md#串联与分片)和 H 即得。

令 $f_J$ 是 $10J$ 上的均匀概率。考虑 $u$ 到全部 $h$ 的实色路 $\mu_{uh,h}$。由[正交钉扎的保护 (4)](field.md#完整格块的保护)及 (1)，
$$
       \mu_{uh,h}\{\gamma\cap J\ne\varnothing\}
          \lesssim \Lambda_L(r)\,\Gamma_r^{-1}
                                   \int T_{10J}\,d\mu_{uh,h}.        \tag{4}
$$
确实，保护整个 $L'J$ 后，场路删去所留的每份零场图都满足 (1) 的要求。两端弱化是允许的，在所求的 $J$ 上未作任何削弱。在 (1) 中按各个 $h$ 标签相加，以单色单位读两边，并用所引保护公式的另一侧放开保护，得到本页 (4)。由[全场端的一访 (7)](field.md#任意弱腿到实际全场)，
$$
 \begin{aligned}
    \Gamma_r^{-1}\int T_{10J}\,d\mu_{uh,h}
       &\lesssim m_h(f_J)\,K_h(u,f_J)/g_r\\
       &\lesssim_\eta G(u,F)/a_s .
 \end{aligned}                                                      \tag{5}
$$
第一步用 $\Gamma_{20r+1}\asymp\Gamma_r$，所需完整邻域在 $L'J$ 中。第二步用[全正单臂](../crown.md)给 $m_h(f_J)\lesssim a_s$，逐路撤场给 $2K_h\le G$，再由 $f_J\lesssim_\eta F$ 和固定倍率比较。没有在左侧的命中量先撤场。

路径由 $u$ 到 $V$ 必过 $\partial Q_{2s}$，对 (4) 求和就得到 (2) 对 $m_h$ 成立。送硬极限得到所写的 (2)。有界半径时，删掉 $V$，在外邻点加由硬钉引起的纵场，每点至多 $6\beta_\chi$。Ward、逐路撤场和 Ginibre 补边直接给 (2)，因为外邻点全在 $Q_{3s}$ 且 $s$ 有界。

## 两个入口间的实际二点

设当前图只在 $Q_{4s}$ 内完整，外面允许原格任意弱化。用上标 $p$ 表当前半径及读数。对 $u,v\in\partial Q_{4s}$，
$$
             G^p(u,F)G^p(v,F)\lesssim g_s G^p(u,v).                \tag{6}
$$
要注意，$F$ 的大固定倍邻域未必完整。先在 $Q_{3s}$ 用边长为 $c_*s$ 的立方小窗覆盖，$c_*$ 固定充分小。各窗均有[完整窗单点下界 (2)](../arm/point.md#固定起点只增加一个三点项)所需的邻域。由一座小窗走到固定的中心小窗 $F_0$，可取有限多个两两相继重叠固定比例的同尺度小窗作链，全部留在完整内部。在每一窗上，每点到 $u$ 的二点至少为该窗到 $u$ 的平均的固定倍。故沿链传递平均值，如[完整管内 (2)](../arm/onepanel.md)，得到 $G^p(u,F)\lesssim G^p(u,F_0)$。$v$ 同理。在 $F_0$ 上用[任意两端的连接 (3)](../amplitude/point.md#通过一枚窗连接两端)，取零场，所有行由留盒保证可用，即得 (6)。有界 $s$ 时只需 $G^p\le1$ 和在 $Q_{4s}$ 内保留连通格边给 $G^p(u,v)$ 的固定下界。

## 读到两个首次入口，再拼成一条普通桥

仍取 $h$ 有限、支在 $V$。记 $C_h(x+y)=\langle z_x z_y\rangle_h$。由[同号复腿的实际配偶](../amplitude/source.md#把二荷窗的矩带入正场)，两枚正腿不能直配，故各自接到一枚实际场腿。沿 $x,y$ 出发的两条路各读到第一次进入 $D=Q_{4s}$ 时停下，均不读到达点的这次停留。两个入口记为 $u,v$，余半径为 $p$。仍有 $p=1$ 在整个 $D$ 上，此时的尾段总质量是 $C_h^p(u+v)$，原场标签全部保留。

具体地，先吸收原有点振幅进键、场和读数，令 $J$ 表吸收后的普通边强。以 $d\alpha_h$ 表对两段已读部分的权，外端常数振幅直接乘在外面。按[绝对时间密度 (3)](../../os/vector/suffix.md#时间密度)，每一步付 $J_e/2$，每次已读的停留付 Lebesgue 量，所有停留的和逐点小于一，再乘两段读完后的配分比 $Z_p(h)/Z_1(h)$。这里没有星形边。两段可先后读或同时读，各点时间按总量相减，条件配分比相乘时中间图消去。开路尚未终止，未使用任何一个接场因子。直接在两段的末尾续读带原两枚同号腿的全图展开就得
$$
     C_h(x+y)=\int C_h^p(u+v)\,d\alpha_h,\qquad
                             d\alpha_h\le d\alpha_0 .                \tag{7}
$$
后式因 $Z_p(h)/Z_p(0)\le Z_1(h)/Z_1(0)$，由正场指数中的磁矩及 Ginibre 得到。

在当前余图上由[同号次乘性](../../switch/visit/bridge.md#软二矩)、(2)、(6) 依次得到
$$
 \begin{aligned}
 C_h^p(u+v)&\le m_V^p(u)m_V^p(v)
      \lesssim \Lambda_{\le\theta s}^2\,G^p(u,F)G^p(v,F)/g_s\\
      &\lesssim \Lambda_{\le\theta s}^2\,G^p(u,v).
 \end{aligned}
$$
此处只在两端已经到达完整内部以后才按两枚磁化的乘积计价。两次 (2) 都保留外面已经用过时间的同一张余图。

在零场下，
$$
                \int G^p(u,v)\,d\alpha_0
                             =\mu_{xy}\{\gamma\cap D\ne\varnothing\}. \tag{8}
$$
给定两段前缀，在余图中接上一条由 $u$ 至 $v$ 的普通桥，再反读 $y$ 前缀，按绝对时间密度得到原桥的原权。逆向切口恰是第一次到达 $D$ 和最后一次离开 $D$ 的两枚跨界边。中段允许离开又返回，也允许 $u=v$、中段只用一枚停留。两段前缀的停留顺序可由整路恢复，因此没有重数损失。$x=y$ 时两枚外标签区分方向，处理相同。代入 (7)，再令 $h$ 在 $V$ 上趋于硬钉，即得 (3) 第一式。

最后，不对整个 $D$ 直接用 (1)。用 $O_\eta(1)$ 座半径 $r$ 的格盒、中心在 $\partial D$ 覆盖这张面。原桥进入 $D$ 必过其中一座，每盒的 $L$ 倍仍在完整邻域，其十倍盒均在 $Q_{6s}$。按盒使用 (1) 及 $\Gamma_r\asymp_\eta\Gamma_s$ 即得 (3) 第二式。若 $r<1$，$s$ 有界，直接用访问点条件时间的常数下界。这一步使 (3) 使用的 $\Lambda_L$ 的尺度可以严格小于 $s$，不需把图的完整范围同步扩大到 $Q_{4Ls}$。

## 两臂共同命中时

采用[两臂同时命中 (1)](../kelvin/twin.md#结论)，半径 $r\le d$、小盒中心 $w$、标记 $z$ 距 $w$ 至少 $64d$。例如 $64d\le |z-w|_\infty\le128d$，并设 $\mathcal Q=Q_{256d}(w)$ 的充分大固定倍邻域内完整，$x,y$ 处在该邻域外。则有
$$
              D_G(x,y;Q_r(w))
                   \lesssim (r/d)^{4\gamma}
                          \Lambda_{\le\theta d}^{\,3} C_G(2z-x-y).
                                                                    \tag{9}
$$
确实对该文 $V=Q_{32d}(w)$ 用 (3)，以 $\theta/32$ 代参数，再以 $T_\mathcal Q$ 上盖时间。由[单点一访下界 (1)](root.md#结论)，$\Gamma_d^{-1}\int T_\mathcal Q\,d\mu_{xy}\lesssim C_G(2z-x-y)/b_d$。另一个因子 $C_{G,V}(2z)\lesssim b_d$ 由[全正二荷](../crown.md)取得。对一张半径与 $d$ 同阶的面上 $O((d/r)^2)$ 座这样的候选盒求和，得到因子 $(r/d)^{4\gamma-2}\Lambda_{\le\theta d}^{\,3}$，其中 $4\gamma-2>0$。若把各几何比例改成其它固定倍数，只需相应增大 $\mathcal Q$ 和原图完整邻域。
