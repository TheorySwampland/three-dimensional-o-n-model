# 完整浅层因子与全尺度末项的定量下界

**研究稿，待复核。** 三维零场最近邻铁磁 XY，$z_x=e^{\mathrm i\theta_x}$，在 $\beta=\beta_\chi$ 先取全格自由极限。用最大范数，记
$$
 \begin{gathered}
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{ab}(x)=\langle z_x^2\bar z_a\bar z_b\rangle,\quad g(r)=G(re_1),\\
 X_R=\sum_{Q_R}G,\quad \mathcal B_R=\sum_{Q_R}G^2,\quad
 \mathcal K_R=\sum_{Q_R}K,\quad D_R=X_R^2/R^3,\quad
 Y_R=1+\sum_{j=1}^R jg(j),\qquad Q_R=\{x:|x|\le R\}.
 \end{gathered}
$$
此处 $Y_R$ 表示轴向和。取 $\eta=1/4$，写
$$
 A_j=2^{-3j/2}X_{2^j},\quad v_j=2^{3j/2}\sqrt{K(2^j e_1)},\quad
 L_i=\max_{0\le j\le i}2^{-\eta(i-j)}A_j,\quad
 V_i=\max_{0\le j\le i}2^{-\eta(i-j)}v_j,\quad q_i=V_i/L_i .
$$

## 结论

存在只依赖模型的 $\delta,c>0$，对每个整数 $R\ge1$，置 $\ell=\lfloor\delta\log_2 R\rfloor$，有
$$
 \boxed{\qquad
 Rg(R)Y_R\gtrsim q_\ell^{-1}
       \gtrsim \sqrt{\frac{\mathcal B_{2^\ell}}{\mathcal K_{2^\ell}}}.
 \qquad}                                                              \tag{1}
$$
特别地，令 $D_R^*=\max_{1\le s\le R}D_s$，则
$$
 \boxed{\qquad
 D_R\sqrt{D_R^*}\gtrsim q_\ell^{-3/2}
       \gtrsim\left(\frac{\mathcal B_{2^\ell}}{\mathcal K_{2^\ell}}\right)^{3/4}.
 \qquad}                                                              \tag{2}
$$
由 Cauchy–Schwarz 可用 $\mathcal B_R$ 代替左边的 $D_R^*$。右边由[零融合 (1)](../xy-threshold/zero.md)趋于无穷。若某列 $D_R^*\le C D_R$，则同列 $D_R\gtrsim_C q_\ell^{-1}$。与[严格反射下界](shallowtriangle.md)相比，(1) 给出荷比速率。与[三标记估计 (2)](kernelgain.md)相比，普通二点保留实际轴值，深度因子保留一次方。

证明有两个新输入。[荷二严格幂 (1)](chargedrop.md)使一条普通开链离开后返回的代价有幂次节省，即使普通二点本身只知红外上界。[局部质量 (2)](localmass.md)使浅层辅助桥的期望保留全部深度因子。全程无四点 Wick 反设。

## 留盒和辅助位移

由[平滑荷比 (1)](chargeratio.md)、红外上界及二进分壳，
$$
 c2^{-i}\le q_i\le C q_j\ (0\le j\le i),\qquad
 \mathcal K_{2^i}\asymp\sum_{j\le i} V_j^2
       \gtrsim q_i^2\sum_{j\le i}L_j^2\asymp q_i^2\mathcal B_{2^i}.
                                                                         \tag{3}
$$
第一项只用 $V_i\gtrsim 2^{-i/4}$ 和 $L_i\lesssim 2^{i/2}$。取 $0<\tau<1/4$ 如[荷二严格幂](chargedrop.md)，固定
$$
 \theta=\tau/128,\qquad \delta=\tau\theta/8,\qquad
 h=\lfloor R^\theta\rfloor,\qquad m=\lfloor R^{1/16}\rfloor .
$$
取 $j\le\ell$ 达到 $L_\ell$ 中的最大值，$r=2^j$。有 $A_j=L_j$、$V_j\le q_\ell A_j$，且对 $r\le |p|<2r$，
$$
                           G(p)\gtrsim A_j r^{-3/2}.                  \tag{4}
$$
这是[纪录处的固定倍率比较](kernelgain.md#选择辅助腿及两个截断距离)。以下取 $R$ 充分大，有界半径以正性补入。

用 $\mu^J_{ab}$ 记有限图普通桥的未归一化测度，单份有向流逐点均匀配对含外腿，只除以真空配分，质量 $G^J_{ab}$。$J$ 可为逐边削弱的任意自由子图。若 $|a-b|\le n/2$，则
$$
 \mu^J_{ab}\{\text{到过 }a+\partial Q_n\}
 \le\sum_{z\in a+\partial Q_n}H_{ab}(z)
 \lesssim n^2 g(\lfloor n/2\rfloor)\sqrt{K(\lfloor n/16\rfloor e_1)}
 \lesssim n^{-\tau}.                                                 \tag{5}
$$
用[普通单访等式](../switch/visit/ordinary.md)、Ginibre、[逐腿反射 (1)](pointmirror.md)及 $g(t)\lesssim1/t$。相同估计允许 $a=b$。

若 $E=t+Q_{2r}$，而 $t+Q_{2h}$ 内所有边未削弱，则
$$
                        G^J_{xy}\ge G(x-y)/2\quad(x,y\in E).         \tag{6}
$$
确实，$x+Q_h$ 在此内盒。由[自由子图首达分解 (4)](firstsurface.md)，全格与 $x+Q_h$ 自由二点之差至多为全格 $x\to y$ 普通链到过 $x+\partial Q_h$ 的未归一化质量。用 (5) 得上界 $C h^{-\tau}$。由[临界下界](../infrared/scale.md)和位置比较，$G(x-y)\gtrsim r^{-2}\ge R^{-2\delta}$。这给 (6)，也直接给 $G^{Q_h}_{0p}\ge G(p)/2$。

## 从折叠抽出的削弱桥

取整数 $64R\le S\le128R$，在 $Q_S$ 的每个面各取三份独立[折叠真空](../sector/fold.md)，与从零到 $v$ 的普通链独立。每次到一个点，对每份参数按该点生存率独立试验，面上及外侧生存率为零。先固定 $R,S,v$，在有限自由盒做路径运算，折叠盒足够大以覆盖普通盒，先取各盒穷竭，再令 $|v|\to\infty$，最后放大 $R$。可沿[轴向纪录](strictendpoint.md)取 $v$，于是 $X_{|v|}/|v|^3\lesssim G(v)$，对 $|x|\le 4S$ 有 $G(v-x)\le2G(v)$，后者也由[固定平移比](densityfree.md)得到。

看面 $x_1=S$。对二进 $d$ 令
$$
 D=\{y\in Q_S:d\le S-y_1<2d\},\qquad B_d=(d/S)g(R),\qquad
                    R^{1/4}\le d\le S/32 .
$$
该面三份中，另两份生存率的逐点乘积记 $T$，$J_T=\sqrt T J\sqrt T$，这里 $J$ 是普通自由盒原耦合。$N_T(0,v;y)$ 记开链访问 $y$、在首次到 $y$ 之前保留 $T$ 生存的未归一化质量。证明
$$
          \limsup_{\rm box}\sum_{y\in D}\mathbb E N_T(0,v;y)
                    \lesssim |D|\,B_d G(v)\,q_\ell .                 \tag{7}
$$
这里 $v$ 取充分远的上述端点。常数不依赖 $d,S$。这是本页的关键。深度因子 $d/S$ 与荷比直接相乘。

对 $D$ 的 $2m$ 加厚内所有 $x$，任一份或两份的乘积 $T'$ 都满足
$$
              \limsup_{\rm box}\mathbb E G^{J_{T'}}_{0x}\lesssim B_d .
                                                                         \tag{8}
$$
由[镜像差 (8)](shallowtriangle.md#浅层平均)，两端各读一步后，未削弱图上的二点与其镜像之差至多 $C(d/S) g(\lfloor S/8\rfloor)$。这里深度在 $[d/2,3d]$，差分只需最大坐标位移至少 $S/2$。因 $S/8\ge R$ 即得 (8)。

以下列出[一臂带生存三角](shallowtriangle.md#保留第一臂的生存权)和[首次切开 (6)、(12)](kernelgain.md)在这里的误差及使用条件。

**坏事件。** 若两份中任一份在 $y+Q_m$ 内有削弱，去掉这一份，对另一份在首次入边切开保留 (8)。出问题的概率至多 $Cm^3 g(\lfloor d/2\rfloor)$，故每点代价至多 $C R^{-1/16}B_d G(v)$。

**回返。** 其余事件上 $T_y=1$。在首次 $y$ 切开，用[指定第二臂的重数界](kernelgain.md#首次切开不损失平方根)控制切口代价。要求两臂从首次进入 $y+Q_h$ 以后留在 $y+Q_m$。一臂违例时，用[单臂事件上界 (4)](shallowtriangle.md)把两臂上界分开，第一臂在 $J_T$ 中，另一臂在 $J$ 中，事件只加在违例臂上。

具体地，该臂从外端 $b$ 走到 $y$ 时，在首次进入 $y+Q_h$ 的入边 $u\to a$ 上切开。余下 $a\to y$ 必到过 $y+\partial Q_m$。按[带后段事件的入边界 (4)](stopcluster.md)（在该臂所在图取额外生存率一），每条入边的代价至多
$$
 C G^{J'}_{bu}\,\mu^{J'}_{ay}\{\text{到过 }y+\partial Q_m\}
                \le C G^{J'}_{bu}\,m^{-\tau},
$$
其中 $J'=J_T$ 或 $J$，末步由反读及 (5)。这里舍掉首次要求后直接计每次入步。内盒边界入边数粗取 $O(h^3)$。含零端的二点用 (8)，含 $v$ 端的二点用 $C G(v)$，故每点两臂违例总损失至多
$$
              C h^3 m^{-\tau} B_d G(v)
                     \lesssim R^{-5\tau/128} B_d G(v).
$$
两类误差都由 $q_\ell B_dG(v)$ 吸收，因 (3)。

**留下的两臂。** 取 $t=y+p$，$r\le |p|<2r$。此时 $h>|p|+2,m>4h$，内盒的辅助二点由 (6) 后的说明从下控制。两臂分别读到首次入内盒，在未读部分作同号三角，两个输出按不同次序拼回，依[一臂生存三角 (6)](shallowtriangle.md)得到上界
$$
      \frac{C}{G(p)}
       \left[H^{J_T}_{0t}(y)G^J_{vy}
                    +G^{J_T}_{0y}H^J_{vt}(y)\right].                 \tag{9}
$$
第二项由[近腿 (1)](nearleg.md)有 $H^J_{vt}(y)\lesssim G(v)r^{-3/2} V_j$，与 (4)、(8) 合用，期望至多 $C B_dG(v)q_\ell$。

第一项保留好事件，对 $p$ 平均再交换 $y,t$ 的求和次序。给定 $t$，所有允许的 $y$ 的好事件均蕴含同一个事件 $\Omega_t$，即两份参数在 $t+Q_{2h}$ 内均恒一。取 $E=t+Q_{2r}$，在 $\mathbf1_{\Omega_t}$ 乘原概率的测度中，(6) 对 $E$ 内所有点对同时成立。以 $w=0$ 用[削弱桥局部质量 (2)](localmass.md)，再用 (8) 控制 $\max_{x\in E}\mathbb E[\mathbf1_{\Omega_t}G^{J_T}_{0x}]$，得到
$$
 \limsup_{\rm box}\sum_{y\in E}\mathbb E[\mathbf1_{\Omega_t} H^{J_T}_{0t}(y)]
                   \lesssim B_d r^{3/2}V_j .
$$
这个步骤先固定 $R$，有限个点可一同过盒极限。$t$ 至多有 $C|D|$ 种取值。除以辅助位移数及 (4) 的下界，第一项合计至多
$$
        C |D|G(v)B_d \frac{r^{3/2}V_j}{r^3 A_jr^{-3/2}}
                \le C |D|G(v)B_d q_\ell .
$$
这证明了 (7)。

## 按深度求和

第一份导致首停于 $y$ 时，该点必由这一份触面，且同面另外两份在首次到 $y$ 前均生存。触面概率至多 $2g(2d)$，且独立于其余试验。由 $|D|\lesssim S^2d$，(7) 给该组概率上界 $C q_\ell Rg(R)d^2 g(d)$。在所取深度求和至多为 $C q_\ell Rg(R)Y_R$，用到 $Y_{128R}\lesssim Y_R$。

在 $1\le d<R^{1/4}$ 直接于首次入边保留一份生存，[浅层入边界](stopcluster.md)给 $C Rg(R)d^2g(d)$，面上并入 $d=1$。由红外界合计至多 $C Rg(R)R^{1/4}$。而 $Y_R\gtrsim\sqrt R$，这是[临界反射下界](../os/reflection.md)和 $Y_R\gtrsim R^2g(R)$ 的推论。故这些层也被 $C q_\ell Rg(R)Y_R$ 控制。

余下深度至少 $S/32$，触面概率至多 $C g(R)$。去掉生存限制后，对零到 $v$ 的链用单访恒等式，送远端至无穷后得到[普通单端访问概率](ordinarybubble.md) $P(x)$。当 $|x|\ge 2^\ell$，由[全方向荷比 (1)](directionalratio.md)和 (3)，
$$
 P(x)\le C q_\ell g(\lfloor |x|/4\rfloor).
$$
于是 $\sum_{Q_S}P\lesssim 2^{3\ell}+q_\ell X_{128R}\lesssim q_\ell RY_R$。第二步用 $X_s\lesssim sY_s$ 和 $Y_R\gtrsim\sqrt R$。六面三份总计仍至多 $C q_\ell Rg(R)Y_R$。因链必到达某个面，总首停概率为一，得 (1)。

## 从轴向和回到末尺度

由位置比较，$g(j)\lesssim j^{-3/2}\sqrt{D_R^*}$ 对 $j\le R$ 成立。一范数壳给 $\sum_{j\le R}j^2g(j)\lesssim X_R$。在 $1\le l\le R$ 处分开，
$$
                  Y_R\lesssim\sqrt{lD_R^*}+X_R/l .
$$
取 $l$ 为 $(X_R^2/D_R^*)^{1/3}$ 向上取整。此数在 $[1,R]$，因为 $D_R\le D_R^*\le X_R^2$。因此
$$
  Rg(R)Y_R\lesssim (X_R/R^2)(D_R^* X_R)^{1/3}
                  =(D_R\sqrt{D_R^*})^{2/3}.
$$
结合 (1) 得 (2)。

以上使用 $\beta_\chi$ 处的自由态红外、临界反射、荷二严格幂、单端链和近腿等格点输入。结论限制单个尺度能够下跌的程度，仍未把 $\mathcal B_R$ 的全部历史和控制在 $C D_R$ 内。即使 $D_R$ 趋于无穷，历史和与末项之间也可能差一个发散因子。
