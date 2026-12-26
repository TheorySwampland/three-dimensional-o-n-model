# 一次近档比较给二荷响应

**研究推导，待复核。** 在[二荷纪录上的正场磁矩](envelope.md)的三维临界自由 XY 中，沿用该文的 (1)、$a_l,g_l,b_l,d_l,\rho_0,\rho,B_l,D(l),\Gamma_l$。给齐次场 $h>0$，写
$$
 \begin{gathered}
      m=M(h),\quad U=\langle\cos2\theta_0\rangle_h,\qquad
      \lambda=hm,\quad q=\lambda s^3,\quad T_*=U/\lambda,\quad
      \chi=m/h,\\
      Y_i=\sin\theta_i,\qquad S_i=\sin2\theta_i,\qquad
      K(i,j)=\langle Y_iY_j\rangle_h,\quad
      P_i(j)=\langle S_iY_j\rangle_h,\quad
      L_{ij}=\langle S_i S_j\rangle_h .
 \end{gathered}
$$
考虑 $s\to\infty$。只要求如下两项。

* $c_* a_s\le m\le\epsilon_0 a_s$ 且 $q\le1$，其中 $c_*>0$ 固定，$\epsilon_0$ 如前文。
* 存在 $c_1s\le r\le s$，$c_1>0$ 固定，满足
  $$
           H(i,j):=\langle z_i z_j\rangle_h\le m^2/256
                  \qquad(r\le |i-j|_\infty\le2r).                   \tag{1}
  $$

则
$$
  \boxed{\quad
       \Theta_h:=\frac{\lambda}{U^2}\sum_j L_{0j}\lesssim1,
       \qquad
       q\to0\quad\Longrightarrow\quad
               h\,\partial_h\log U(h)\longrightarrow0 .
   \quad}                                                          \tag{2}
$$
常数可依赖上述各固定常数。特别，若 $r$ 也满足前文的 (1)，$d_s/d_r$ 充分小即可用前文 (2)、(8) 得到这里的 (1)。取 $m\le\epsilon_0 a_s\le\epsilon_0 a_r$，则所需的比值门槛与 $s/r$ 无关。只在实际应用 (2) 时才需要 $s/r$ 有界。不假设 W、柱曲率、指数质量或任何齐次场总时间分数阶矩。

## 可用的辅助半径

下面给出对[单端交换至横向二荷行和 P5–P10](../pulse/README.md#横向二荷的行和)的替换细节。始终先取充分大的等边周期盒，固定 $s,h$ 后所有常数在该穷竭中一致。记 $p$ 为余振幅，场、普通边和端点都含各自的振幅。$G_p,H_p$ 分别为余图异号、同号二点。$m_V,U_V$ 是未削弱的有限图读数，$V$ 是点数。用 $B_y^p(f,v)$ 表[指定双桥](../arm/pairing.md#一枚访问点)，与单下标 $B_l$ 区分。$T_y$ 仍是绝对时间，$D=\sum_y T_y$。

只在以下集合中选 $t$，
$$
       \mathcal T=\{ t=2^j\le s:g_{\lfloor t/64\rfloor}
                                               \le C_* g_t\}.
$$
$C_*$ 取充分大固定常数，含 $1$。若 $t\in\mathcal T$，对数凸性给 $g_{6t}\gtrsim g_t$。故半径 $t$ 至 $2t$ 的环带均匀概率 $f_{y,t}$ 满足
$$
       G(y,f_{y,t})\gtrsim g_t,\qquad
       G_p(y,v)\lesssim g_t\quad(v\in\operatorname{supp}f_{y,t}).
                                                                    \tag{3}
$$
第一式用零场同侧反射下界 $g_{|v-y|_1}$。第二式用补满及 $m^2\lesssim g_t$。若 $1\le t\le s$，$[t,s]$ 中漏掉的二进档数不超过
$$
                  C+\tfrac14\log_2(s/t).
$$
事实上每个漏档付 $\log C_*$，每个相邻轴值的对数增量最多被计六次，故总额至多 $6\log(g_{\lfloor t/64\rfloor}/g_s)\le C+6\rho_0\log(s/t)$。取 $C_*$ 足够大。由此得到下面两种用法。

* 在不超过 $cR$ 的可用档中按降序从 $n=0$ 编号。若 $t$ 的编号为 $n$，则 $t\le cR2^{-n}$ 且 $s/t\le C_c[(s/R)2^n]^2$。
* 若 $t'$ 为 $t$ 的前一个较大可用档，则 $t'/s\le C(t/s)^{3/4}$。

## 两种交换所需的费用

对任意 $1\le l\le s$，只取 $t\in\mathcal T$ 且 $t/l$ 小于充分小的固定常数。取 $E$ 中各点满足 $G_p(y,f_{y,t})\ge c_2 g_t$，$c_2>0$ 固定充分小；若 $t=1$ 则不用此条件。记 $d=t/s$，$L=\lambda|E|$。在[一枚弱端 (1)](../pulse/exchange.md#结论)及[两枚弱端 (2)](../pulse/pair.md#需要保留的量)中，把 $b_l,b_t$ 各用 $B_l,B_t$ 代替，$d^{-16},d^{-32}$ 均可放宽成 $d^{-64}$。这个幂与标记数 $M$ 无关。具体可用的右侧分别是
$$
 \begin{split}
        &C_M d^{-64}(B_l/U)^M(L^{M-2}+L^{M+1})(1+A+J),\\
        &C_M d^{-64}(B_l/U)^M(L^{M-4}+L^{M+1})R_p(t).
 \end{split}                                                       \tag{4}
$$
这里 $A=\mathbb E_u^p T_E/T_*$，$J=\mathbb E_u^p T_{Q_{2t}(z)}/\Gamma_t$，$\mathbb E_u^p$ 是从 $u$ 至全场的实路除以 $m_u^p$ 的期望，$z$ 为场端。$R_p(t)$ 保留原文 (1) 中直接桥、两场臂和相邻终点三项，局部时间单位改用 $\Gamma_t$。

为说明替换，取 $M$ 个相距至少 $l$ 的标记，奇数 $M\ge5$。写 $A_0=2\sum \sigma_i y_i$，$\sum\sigma_i=1$。正中心各选辅助点 $v_i$。由 (3) 可取每点至多 $C t^{-3}$ 的概率，单偶极值至少 $c_2g_t/2$。跨中心值至多 $C(g_{\lfloor l/2\rfloor}+m^2)\lesssim (t/l)g_t$，用[轴值下降](../../continuity/prediction.md#逐点的尺度比较)。故辅助分母仍至少为 $c_M g_t^k$，$k$ 是正中心数。两种交换都是原图恒等式。只须检查其中的物理读数。

* 一端交换的 $C_p(A_0-y_i-\star)$ 按[前文 (4)](envelope.md#结论)至多为 $C_M m B_l^{M-1}$。$C_p(A_0-v_i-\star)$ 至多为 $C_M m B_t B_l^{M-1} D(t)/D(\lfloor l/2\rfloor)$，多出比值至多 $C d^{-1}$。若 $v_i$ 到本中心的距离只有 $t$，仅这一对距离缩短。第二表中的 $C(2y_i-v_j-v_k)$、$C(2y_i-v_j-\star)$ 分别至多为 $C B_t g_t,C B_t m$，用 (3) 的倍增和前文 (2)、(3)。其它普通对各付 $C g_t$。因此[实际端点求和 (5)–(7)](../pulse/exchange.md#交换当前一端)全部保留，所需 $B_t/U\lesssim d^{-2}$、$m^2\lesssim g_t$ 均成立。
* 两端交换的 $C_p(A_0-\xi-\zeta)$ 有两枚普通端，费用至多 $C g_t$，至多两枚未消二荷按 $B_t$ 取代 $B_{\lfloor l/2\rfloor}$，其余均按 $C B_l$，用前文 (3)。第二表中保留两弱臂以外的 $j-p_0\le2$ 枚双荷和普通腿，按前文 (3) 取截断 $t$，各付 $C B_t$、$C\sqrt{g_t}$。故[两端转移 (3)](../pulse/pair.md#两端转移)中除 $(B_t/B_l)^4$ 外的幂不变。后续求和用的是真正场端及每处辅助点的密度上界，与倍增无关。
* $t=1$ 直接用无辅助交换。$m^2/U\lesssim s^{\rho_0}$，足够支付两枚弱端的固定次损失。
* 一端版本中若 $m_y^p\ge m_V/4$ 于 $E$，仍可删去 $J$。按[高磁点换端](../pulse/sparse.md#高磁点上的一个弱端)以 $h$ 为中间腿，所需 $U/g_s\lesssim B_t/g_t$ 由 $g_t/g_s\lesssim(s/t)^{\rho_0}$ 及 $\rho>\rho_0$。

所有用于未保留部分的表都先用 Ginibre 补回原图。没有把整条实桥的质量按增边放大。

## 先在有限图吸收全场路二阶矩

沿用[场路在一个标记切开 (2)–(3)](../pulse/path.md#在一个标记切开)。$\mu_{hh}$ 为两端均接全场的有序实路，$\pi$ 为 $D\,d\mu_{hh}/(2VU_V)$ 再均匀切开一处，$\nu$ 为该处位置 $x$ 与前臂的边缘，余图上的后臂律为 $\mathbb E_x^p$。取
$$
         R=1+\mathbb E_\pi D/T_*
           =1+2\mathbb E_\nu\mathbb E_x^p D^+/T_* .
$$
上标 $+$ 表后臂。$R$ 在每个有限图有限。用按条数的概率 $\mu_{hh}/(Vhm_V)$，$D/T_*$ 的二阶矩至多 $C R$。因此对任意 $1\le l\le s$、固定 $k\ge1$，有
$$
 \begin{aligned}
    \mathbb E_\pi (T_{Q_{2l}(z)}/\Gamma_l)^k
          &\lesssim_k \sqrt R,\\
    \mathbb E_\pi\sup_w T_{Q_{2l}(w)}/T_*
          &\lesssim \sqrt R\, (l/s)^{(3-2\rho)/2}.
 \end{aligned}                                                     \tag{5}
$$
$z$ 是后臂的场端。首式由按条数时从该端反读、[单端矩 (7)](envelope.md#中性二荷与一枚场腿)和 Cauchy 得到。次式只须中性二次标记。任一边长可比于 $l$ 的小盒 $F$，有 $\int T_F^2 d\mu_{hh}\lesssim \Gamma_l^2$，由[前文 (6)](envelope.md#中性二荷与一枚场腿)及一阶插值。取同阶分盒，有
$$
         \mathbb E_\pi \sum_F T_F^2/D\lesssim
                \Gamma_l^2/(l^3 U).
$$
乘回 $D$ 用 Cauchy，任一所需盒由固定个数的分盒覆盖。归一后用 $\Gamma_l^2/(l^3UT_*)\lesssim q(l/s)^{3-2\rho}$ 即得。

取 $E(p)=\{y:K_p(y,f_{y,r})<c_3 m^2\}$，用 (1) 的半径 $r$，$c_3$ 足够小。在 $E(p)^c$ 按[一次换端 (5)](../pulse/path.md#一次换端)用中间腿 $f_{y,r}$。这里只需 $B_y^p(f_{y,r},h)\lesssim m B_r\lesssim m U$，由前文 (2) 和 $r\ge c_1s$。代入 (5) 首式给后臂在 $E(p)^c$ 的平均归一时间至多 $C\sqrt R$。

对 $E(p)$，用 $H_p\le H$，(1) 及 $G_p(y,v)\ge m_y^p m_v^p$。若 $y$ 及环带内至少一半的点都有余图磁化大于 $m_V/4$，则 $2K_p=G_p-H_p$ 给出 $y\notin E(p)$。充分大体积下 (1) 可以放宽到 $m_V^2/128$。故坏点数至多为低磁点数的三倍。用[磁化损失的指数矩 (2)–(3)](../conductance/duration.md#磁化损失的指数矩)知 $\lambda|E(p)|$ 在 $\nu$ 下有所有固定阶矩。

从 $\mathcal T$ 中最大的不超过 $c_4s$ 的档起往下扫。每点按首次满足 (3) 中 $G_p(y,f_{y,t})\ge c_2 g_t$ 的档归入 $E_t$，在一格处全收。以 $L_t=\lambda |E_t|$，则
$$
             \mathbb E_\nu L_t\lesssim d^{3/4},\qquad
                    \mathbb E_\nu L_t^k\lesssim_k1 .
$$
确实首档与 $s$ 可比。其它档按[二点损失 (9)](../conductance/duration.md#一对普通位置的损失)在前一档 $t'$ 付 $C m^2/g_{t'}\lesssim t'/s$，再用可用档的间隔界。这条二点损失是有限图计算。

取 $l=\lfloor s d^{1/8}\rfloor$，$M$ 充分大，$c_4$ 充分小。将后臂按[稀疏时间 (9)](../pulse/path.md#稀疏时间的求和)分为集中于一个半径 $2l$ 的小盒及有 $M$ 枚分离标记两类。记 $a_t=\mathbb E_\nu\mathbb E_x^p T^+_{E_t}/T_*$，用 (4)、(5) 和 Hölder 得
$$
      a_t\lesssim_M \sqrt R\,d^{(3-2\rho)/16}
                  +d^{1/4}(1+a_t+\sqrt R)^{1/M}.
$$
具体地，$L_t^{1-2/M}+L_t^{1+1/M}$ 的 $M/(M-1)$ 范数由一次和二次矩插值至多 $C_M d^{(3/4)(1-4/M)}$，再乘 $d^{-64/M}B_l/U\lesssim d^{-64/M-1/4}$。吸收含 $a_t$ 的小幂并对所有档求和，得到 $R\lesssim1+\sqrt R$。这证明 $R$ 一致有界，补回了[场路的两项时间控制 (4)](../pulse/path.md#两项已知的时间控制)。

因已得 $\mathbb E_\pi D/T_*\lesssim1$，对任意固定 $p_0$，(5) 次式的 $p_0$ 范数版本用充分大的偶数 $k>2p_0$ 即可。此时
$$
     \mathbb E_\pi\sum_F T_F^k/D\lesssim
                (B_l/U)\Gamma_l^{k-1},
$$
仍由中性偶次标记得到。以 $\sup_F T_F\le D^{1/k}(\sum_F T_F^k/D)^{1/k}$ 用 Hölder，在 $T_*$ 单位下费用至多 $C_k (l/s)^{3-\rho-3/k}$。对每个 $p_0$，在 (4) 取 $l=\lfloor s d^\eta\rfloor$，$0<\eta<1/(64p_0)$。一次与充分高阶矩插值使上面两项 $L_t$ 的 $2p_0$ 范数至多为 $C d^{1/(8p_0)}$，可吸收 $d^{-64/M-2\eta}$。其余按[切口以前的时间积分 (10)](../pulse/path.md#任意固定阶矩)，先在给定前臂后用 Young 吸收一半条件均值，再积分得
$$
             \mathbb E_\pi (D/T_*)^{p_0}\lesssim_{p_0}1 .          \tag{6}
$$
也给按条数的所有固定阶矩。这一步不需 $d_s/d_l$ 在全部历史有幂降。

## 任意余图及两次停下

在[余图时间](../pulse/sparse.md)的 $W_0,\mathcal R$ 中只对 $t\in\mathcal T$ 求和，$Z_0$ 保持不变。沿用该文 $K,H$ 表两枚指定端的余图核。则同一结论成立，
$$
 \int(D/T_*)\,d\mu^p_{u b}
    \lesssim_\epsilon (1+W_0)^\epsilon
       [K+H+(1+Z_0)^2 K^{1-1/M}\mathcal R^{1/M}].                  \tag{7}
$$
列出几何求和的参数，避免假设好档间距一致有界。

* 在[选取集中的盒 (2)–(4)](../pulse/sparse.md#选取集中的盒)保留全部二进分盒。设入选盒尺度为 $R'$，$v=R'/s$。盒内只从不超过 $c_3' R'$ 的可用档开始，以其降序编号 $n$。因 $t\le c_3'R'2^{-n}$，前一档的失败仍付 $C(1+W_0)2^{-n/2}$。分离半径仍取 $l=\lfloor c_4'R' 2^{-2\eta n/\gamma}\rfloor$。若 $R'$ 充分大，$\eta<\gamma/4$ 且 $c_3'$ 充分小，则 $l\ge1$，$t/l$ 足够小。时间分散给分离标记的并界不变。
* 选 $\rho_0/3<\sigma<\alpha<1-\rho/3$。在高磁点的一端估计用 (4) 的无 $J$ 版本，$L_{Q,n}$ 为原文的分盒点数乘 $\lambda$。该文 (6) 中 $(s/t)^{16/M}$ 现至多改为 $C_M(v^{-1}2^n)^{128/M}$，低磁点两端估计连同 $\mathcal R$ 的费用改为 $C_M(v^{-1}2^n)^{136/M}$。仍从 $L_{Q,n}$ 的次数中给全局点数留 $\alpha$，给盒体积留 $\beta>\rho/3$，给前档失败留极小正幂 $\omega<\epsilon/2$，三者和小于一。取 $0<\gamma<3\beta-\rho$ 足够小，再取 $\eta(1+2\rho/\gamma)<\omega/4$，最后 $M$ 充分大。两次几何求和均收敛。有界盒的 $s^\gamma/T_*\lesssim\lambda^\alpha$ 由 $U\gtrsim s^{-\rho}$、$\lambda\le s^{-3}$ 得到。小盒内若没有可用档直接并入这一情形。
* 由 $G_p\le G\le G_0+m^2$，$g_l\lesssim(s/l)^{\rho_0}g_s$，高磁点上的横核极大值估计仍以 $\sigma$ 成立。故[从一个弱端到两个 (7)–(8)](../pulse/sparse.md#从一个弱端到两个)按序号分组，再加低磁点结论即为 (7)。

对普通两端，取分母 $B=g_{1\vee(|a-b|_\infty\wedge s)}$；对同点根圈，取 $B=U$ 并在距根 $s$ 时停下。按[停止损失 (1)–(4)](../pulse/damage.md)对停止前缀作两种接回。其证明中第一种 $B$ 只用 $G(a,b)\lesssim B$ 和 $m^2\lesssim B$。根圈触面用 $k_{2s}\lesssim b_s^2$。同步平移的平方和用
$$
             \sum_y K(0,y)^2\lesssim s^3 g_s^2 +m^2\chi
                                      \lesssim m^2\chi
$$
由 $2\rho_0<3$，$q\le1$。每个可用档有 (3)，故 $\lambda/g_t$ 对应损失仍只付 $C t/s$ 和根圈时的额外因子 $1+\sqrt{\Theta_V}$。因此该文 (1) 在修改的 $W_0$ 下成立。

应用[横向二荷行和 (2)–(7)](../pulse/bound.md)时，再核对四处求和。

* 普通端总时间一次矩所需的 $\sum_y P_y(b)^2\lesssim U^2\chi$ 在近区由 $P_y(b)\lesssim m B_{1\vee |y-b|}$、$2\rho<3$ 得到。远区用 $C m b_s$ 和 $h\sum_y P_y(b)=2U$。
* 两臂的实际场端附近时间矩用[前文 (7)](envelope.md#中性二荷与一枚场腿)，全程用 (6)。在余图上局部矩仍可先用带交替标记的物理表再补满。相邻终点项中 $t^{-3}\sum_{|i-j|\le2t}G(b,j)\lesssim g_s(s/t)^{\rho_0}$ 已足以乘 $(t/s)^4$ 求和。根圈时要用的普通桥二次矩的同一平均分母也有此上界。
* 根圈留在 $s$ 以内的时间上界用 $4B_y(x,x)\le L_{xy}$ 于不同点，以及 $L_{xy}\lesssim B_{1\vee|x-y|}^2$ 于近区，故至多 $C s^3 b_s^2\lesssim U T_*$。同点项以常数支付。
* 原文用 (7) 的小幂以及上述停止损失，得到普通桥归一时间尾的 $t^{-37/16}$；根圈的一阶矩比 $R_0$ 则满足
  $$
       R_0\lesssim(1+\sqrt{\Theta_V})^\epsilon (1+R_0)^{1/M},
                         \qquad \Theta_V\lesssim1+R_0 .
  $$
  这里第二式的直配项正为根圈计时，另一直配配两根场腿的项由 (6) 支付。取 $\epsilon/2+1/M<1$ 即得所需一致界。全部回代中的条件概率与时间积分仍在有限盒进行。按正场周期极限送体积得 (2) 首项。

## 斜率

应用[任意一组场端的方差 (1)](../surplus/local.md)，取 $f=1,w_i=1$，近对距离至多 $s$。近对的 $Q$ 项用[格盒内的相遇质量 (4)–(5)](../conductance/square.md#小盒内的相遇质量)。格盒边长 $l$ 的单位换成 $l^3 B_l^2$。其递推只需 $p(3-2\rho)>3$，分离的真实磁矩由前文 (3) 上盖，包含净荷未平衡的表。故近对费用至多 $C V s^3 b_s^4$；$D$ 的近对由 $L_{ij}$ 上界得同一费用。远端由[六面反射预测 (1)](../antibubble/remote.md#两个远端)给 $0\le L_{ij}\lesssim b_s^2 s/|i-j|$，只需 $s$ 的固定倍率上的 $k$ 上界。在 $s$ 至固定 $A s$ 之间付 $C_A V s^3 b_s^4$；之外压低一份 $L$，另一份用已得 $\Theta_h$ 或 $h\sum_j P_i(j)=2U$。先对固定场送体积，最后让 $A\to\infty$，即有
$$
                \limsup_V \lambda(Q+D)/(V U^4)=o(1)
                                      \qquad(q\to0).
$$
由该方差估计得 (2) 末项。这里只对正场的物理斜率用[右半平面的正规族](../../lee/slit.md)传递，没有假定零场有可微极限。
