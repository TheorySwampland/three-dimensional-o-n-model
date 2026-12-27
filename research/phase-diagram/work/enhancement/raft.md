# 加权横向行和的截断

研究推导，待复核。沿[两种端的点集](panel.md)、[加权匹配及稀疏时间](quota.md)，使用[加权同根触面 (1)](bracket.md)。沿 $\lambda=hm,\ \tau=\lambda s^3\to0$，$V=|\Lambda|,\ T_*=U/\lambda$，其余符号同前。$E$ 表抽两张表的均值。给定充分小固定 $\varepsilon$，可选 $A'\subset A_0$ 使
$$
   \boxed{\qquad
       E\nu(A')\ge (1-2\varepsilon)V,\qquad
         \sup_{i\in A'}\frac{\lambda}{U^2}
                    \int_{A'}\widehat L_{ik}d\nu(k)\le C_\varepsilon .
     \qquad}                                                        \tag{1}
$$
第二个界逐次抽表成立。点集在当前固定场选取。以下把[横向核行和](../rowfield/weight.md)证明中的普通端和同根端分别换算，后者不能直接用普通两端同址代替。

## 两种停时权

先取 $A\subset A_0$ 并假设其行上盖为 $R\ge1$，见[行暂界 (1)](quota.md)。[原两类权 (1)](../rowfield/measure.md#两类起点权)中，普通起点对的积分测度取
$$
      \frac1{V m^2} E\!\!\int_{F^2}
              \phi_{ab}(K+H)d\alpha\,d\nu(a)d\nu(b).
$$
$\phi$ 的行列和按 $\nu$ 至多一，$V^{-1}E\int\phi\widehat G\,d\nu^2\le D_0m^2$。$(K+H)d\alpha$ 已含两普通端单位，即对应 $\widehat\mu_{ab}$ 和 $\widehat\Pi_{ab}$ 的共同前缀及续质量。

同根端取
$$
    \frac1{V U} E\!\!\int_A (K+H)d\alpha\,\frac{d\nu(x)}{j_x},
$$
此式的 $(K+H)d\alpha$ **用原来的两条物理腿**，两条腿合计只付 $j_x$。停止前必须已出 $x+Q_{s-1}$，若只计 $H$ 则不需。以下对两份测度仍有[损失 (1)](../rowfield/measure.md#两类起点权)，关于 $Z$ 的指数矩至多 $C D_0$，关于 $W$ 的一次矩分别至多 $C$ 和 $C(1+\sqrt R)$，同根取 $D_0=1$。

* 按给定表的磁化损失积分，$m_i-m_i^{p'}$ 等于 $l_i$ 乘两份带帽磁化之差，故在 $F$ 上低磁点的损失按 $\nu$ 质量计。沿路径减场至 $h/2$ 的费用对普通端不变。同根两臂总量为 $U_x/j_x\lesssim U$，直配触面的减场新增质量至多 $U_x/(2j_x)$。原场的触面总量则由[加权触面 (1)](bracket.md)给出。按 $\nu(A)\le C V$，这证明指数矩。
* 普通两端，按 $\nu$ 积分的 $D_{ik}$ 平方和 $\lesssim s^3$、$\widehat K_{ik}$ 平方和 $\lesssim m^4/\lambda$ 对 $i\in F$ 成立，后者在低值处用 Ward，其余用[逐行 (1)](panel.md#共同条件)。故[辅助核](quota.md#换算)可取 $D_0=C(s/t)^3$，平滑处用一侧平均，不平滑处用 $W_{ik}D_{ik}$ 行积分。

* 对任意非负 $\phi$ 行列和至多一，
$$
  E_a\left[
     \left(\int_{F^2}\phi_{ik}
            \frac{X_iY_k+Y_iX_k}{l_i l_k}\,d\nu(i)d\nu(k)\right)^2
                                           \right]\lesssim V m^4/\lambda .
$$
按[原两点损失 (4)](../rowfield/measure.md#磁化与二点损失)，右边只需估计 $\phi_{ab}\phi_{ik}\widehat K_{ai}\widehat G_{bk}$ 的四点 $\nu$ 积分。$\widehat G\le C m^2(1+D)$，常数项用 Ward，余项在 $\ell^2(\nu)$ 的 Hilbert–Schmidt 配对用上条两行平方和及 $\nu(F)\le C V$。对应的实部同号、异号核的方差同界，因比较允许任意非负系数。同根的测试则为 $\int_A\Im P_x^2\,d\nu(x)/j_x$，其二阶矩至多 $C V R U^2/\lambda$，由 (1) 的行暂界。$\int_A Y_x^2\,d\nu(x)/j_x$ 的方差同界。
* 每个测试偶极的权取 $\eta_{ik}/(l_i l_k)$，其中 $\eta$ 是 $F$ 内非负、关于 $\nu$ 的行列和至多一的核。对直配的末态两点损失，原协方差和交叉直配逐项同乘权，仍由上述两个平方界的 Cauchy 控制。普通两端的接场损失按[两点损失](../rowfield/measure.md#磁化与二点损失)上估为 $C m^2$ 乘四种 $\widehat K$。同根改用 $Cm(\widehat P_{xi}+\widehat P_{xk})$，其中 $P$ 在根本来就是一枚二荷。

  这些项用两种 Ward 行和即足。故普通端和同根的归一总损失分别至多 $C m^2/\lambda$ 和 $C(1+\sqrt R)m^2/\lambda$。每个二进环带取 $\eta$ 为其格点均匀密度并限两端在 $A,F$。按 $\nu$ 的行列和至多固定常数。失去辅助条件时按原[环带质量](panel.md#共同条件)至少在整行失去 $c g_t$。故按原证明对 $t$ 求和得到 $W$ 的两条一次矩界。

## 场路取样

全场路 $\mu_{hh}$ 不改两外端。沿路计 $\widehat D$。有[全场路矩 (5)、(6)](../rowfield/measure.md#按核心点时间取样的场路)
$$
 \begin{aligned}
    (V\lambda)^{-1} E\int (\widehat D/T_*)^k d\mu_{hh}&\lesssim_k R^k,\\
    (V\lambda)^{-1} E\int (\widehat D/T_*)^2 d\mu_{hh}&\lesssim R^{2/3},\\
    (V\lambda)^{-1} E\int
       (\widehat T_{Q_{2s}(z)}/\Gamma_s)^k d\mu_{hh}&\lesssim_k 1 ,
 \end{aligned}                                                      \tag{2}
$$
$z$ 为实际场端。先验二阶右端可取 $C R$，因为
$$
    \int\widehat T_i\widehat T_jd\mu_{hh}
                   \le 2\widehat L_{ij}\quad(i\ne j),\qquad
    \int\widehat T_i\,d\mu_{hh}=2\widehat U_i .
$$
对角处求和只多 $s^{o(1)} V U$，$T_*\gtrsim s^{3-p}$ 足以支付。

末行要处理 $z\notin F$。在[任意起点的局部矩](../rowfield/sparse.md#任意起点到一只局部盒)先对选定场端 $z$ 取**普通格点计数**，起点腿仍用物理单位。对 $k$ 个标记切口用 $\prod_{a=1}^k l_{i_a}/j_{i_a}$，分离子项接回后补全为一枚 $z$ 起点腿及 $k$ 枚二荷的有场角词。设标记和起点彼此至少相距 $c_k r$，$r$ 为该档盒长。若 $r\ge s^\alpha$，$\alpha>0$ 固定小，按[有场端点 (2)](loft.md#有场分离标签)及真场分离上盖，权后均值至多 $C_k a_r b_r^k$。确实各标记的二荷因子被抵消，只余各自的普通 $l_{i_a}$ 和起点的一枚 $l_z$，期望由[单次端点乘积](hoist.md#一个公共远端)控制。对 $r<s^\alpha$ 用 $s^{o(1)} a_r b_r^k$。此时若 $r\notin\mathcal R_1$，可直接在 $r=s^{o(1)}$ 读平凡单位上盖，或按子列在 $r\ge s^\delta$ 使用前一种界。分档时对全部 $r$ 改用
$$
     a_r b_r^k\lesssim m U^k (s/r)^{p/2+kp}
$$
由[相对幂](turn.md)。所以原文末项中 $k(3-p-3/P_*-\gamma)-3-p/2>0$ 的同一余量足以吸收。底层只需 $E m_z\le m$。对 $z$ 乘场求和即得 (2) 末行。


现在 $\widehat D\,d\mu_{hh}/(2VU)$ 上按加权时间均匀选切口，其后臂的起始积分是
$$
     \frac1{VU}E\int_A
              d\mu_{xh}(\alpha)\,m_x^p\,\frac{d\nu(x)}{j_x} .
$$
前臂与 $m_x^p$ 均为物理单位。对应的是同根 $H$ 的停时权，因此已有的 $Z,W$ 界及[稀疏余程 (2)](quota.md#稀疏余程)可直接用于被归一的后臂。按[场路 (7)、(8)](../rowfield/measure.md#按核心点时间取样的场路)，$J_s^+$ 的 $u$ 阶范数至多 $C_u R^{1/(2u)}$，因只用先验二阶及 (2) 末行。余程 $\widehat D^+/T_*$ 条件均值的 $u$ 阶范数于是至多 $C_u R^{2/3}$。固定实际路径后，加权时钟在保留点上仍连续，平坦段的切口权为零，故原文末项的前后时间积分恒等式不变，得到 (2) 前两行。

## 两类普通终点与同根

按[普通桥矩 (2)–(6)](../rowfield/trace.md#两个任意起点核的配对)，全部端点以 $\nu$ 积分，使用带帽普通核及加权时间后，所述各式原样成立。详细列出关键上盖。


* $B_{ai}=\int[1+(\widehat D/T_*)^2]d\widehat\mu_{ai}$ 的一次 $\nu$ 积分用 (2) 前两行。普通核 $K$ 在 $\widehat\mu$ 权下所需的高于一次的矩，由 $\widehat K$ 在 $\nu^2$ 下的 $P_0>2$ 次积分及 Ward 得出。因此 $E\int B_{ai}^2 d\nu^2\lesssim (Vm^4/\lambda)R^4$ 仍由 Cauchy 和 (2) 给出。在 $\ell^2(\nu)$ 中使用行列和界即得两端核的配对估计。
* 停前接回到一只辅助普通端 $i$ 时，$d\nu(i)$ 与其 $1/l_i$ 抵消，精确对应一只未归一化场端的 $1/h$ 倍。若在另一臂的场端旁计时，起点仍在 $F$，取[局部矩 (4)](quota.md#稀疏余程)即可。故原 (4) 在 $D_0$ 单位下仍为 $O(R^4)$，与本页首节的损失估计合用得到原 (6)。以 $\widehat D$ 达到门槛后的下一次到达为停时，单步时间最多 $s^{o(1)}=o(T_*)$，尾递推起点由[稀疏余程 (3)](quota.md#稀疏余程)提供。故
$$
   \frac1{V m^2 D_0}E\int\phi_{ab}
          \int[(\widehat D/T_*)+(\widehat D/T_*)^3]d\widehat\mu_{ab}
                   \,d\nu(a)d\nu(b)\lesssim R^{16}.
$$

在[同根 (7)](../rowfield/trace.md#同根桥)使用本页同根停时权。$K$ 项由[加权触面](bracket.md)，$R_{\rm dir}$ 项直接用
$$
      \int \widehat D\,d\mu_{xx}/j_x
           \lesssim\int_A\widehat L_{xy}d\nu(y)+s^{o(1)}
$$
及行暂界，额外 $s^{o(1)}$ 是同点项，可用 $U T_*=U^2/\lambda\gtrsim s^{3-2p}$ 吸收。$R_{\rm field}$ 项接回后正是 (2) 的加权时间切口。$R_\psi$ 项中两枚物理 $x$ 端接回成一枚普通桥上的时间标记，$\nu_x/j_x$ 正变为加权时间，故这一项至多
$$
       \frac{C\lambda}{V m^2 U}
          E\int\psi_{ab}\int\widehat D[1+(\widehat D/T_*)^2]
                  d\widehat\mu_{ab}\,d\nu(a)d\nu(b)
                     \lesssim (s/t)^3 R^{16}.
$$
从而原 (7) 仍为 $O(R^{16})$。由稀疏余程及损失矩作原来的 Hölder，选 $\epsilon$ 小及 $M$ 大，得同根桥离开 $s$ 盒后的归一时间上界 $C R^{2/3}$。前段及未出盒部分按 $\widehat L$ 的近对支付。后者的归一总和用[行 (1)](panel.md#共同条件)可先作粗界。直接按[端点分解的两点估计 (2)](panel.md#先选点和撤场行)及小距的 $s^{o(1)}$，更有

$$
       V^{-1} E\int_{A^2}\mathbf1_{|x-y|\le s}
                     \widehat L_{xy}d\nu(x)d\nu(y)
                           \lesssim s^3 U^2\le U T_* .
$$
这里小距取 $s^\delta$，$\delta>0$ 小到 $3\delta<3-2p$。最后对异点 $x,y$ 用
$$
       \widehat L_{xy}=\frac{4 B_y(x,x)}{j_x j_y}
                     +\frac12\int\widehat T_x\widehat T_y\,d\mu_{hh} .
$$
第一项是上述同根总计时，第二项用 (2) 的二阶改进。对角线单独收进 $s^{o(1)} V$，归一即为 $o(1)$。得到
$$
           \frac{\lambda}{V U^2}
              E\int_{A^2}\widehat L_{xy}d\nu(x)d\nu(y)\le C R^{2/3}.
$$

按[反复删点](../rowfield/weight.md#删点)以 $\nu$ 质量求和，由 $\nu(F)\le C V$ 及逐点端因子的次幂上下界，起始行暂界可取固定多项式。$R\mapsto R^\beta,\ 2/3<\beta<1$ 每步损失的期望 $\nu$ 质量至多 $C V R^{-(\beta-2/3)}$。预选充分大的固定终点 $C_\varepsilon$，总损失可控制在 $\varepsilon V$。证得 (1)。本页没有把普通起点对的 $\phi$ 行和界应用到同根核。该核所需的方差和触面均单独计算。
