# 任意删点图的浅层停止有同一张可求和上界

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$，记 $G,g,X_R,a_R=X_R/R^3$ 如[浅层幂降](../drift/shallow.md)。这里把第一入口和实际恢复的球分开，对任意删点、删边图事先给出一张与删法无关的上界表，层和仍有严格幂降。无需在有孔的图上假设短边下界。

## 统一的浅层表

令 $R$ 为充分大整数，$Q_R=[-R,R]^3\cap\mathbb Z^3$。取 $u\in Q_{\lfloor R/4\rfloor}$，$v\in4R e_1+Q_{\lfloor R/4\rfloor}$。固定 $Q_R$ 一面所在的整格平面 $P$。在含有所用图的大反射对称自由盒内，对该平面取两份独立的[折叠参数](../../sector/fold.md)，面及外侧取零，在内侧取乘积 $T$。辅助盒可随 $P$ 改变。令
$$
 E_d=\{y\in Q_R:d\le\operatorname{dist}(y,P)<2d\},
       \qquad B_d=a_R d/R,\qquad 1\le d\le R/16 .
$$
令 $0\le J\le\beta_\chi$ 为盒内任意逐边削弱，$N^J_T(u,v;y)$ 为 $u\to v$ 的普通桥经过 $y$，在首次到达以前每次访问都乘该点 $T$ 后的质量。对每个给定 $R$，辅助盒充分大时，有非负表 $b_{uvPd}(y)$，**对全部 $J$ 同时**满足
$$
 \boxed{\quad
 \mathbb E N^J_T(u,v;y)\le b_{uvPd}(y),\qquad
 \sum_{y\in E_d} b_{uvPd}(y)\lesssim
             |E_d| B_d a_R\,d^{-\kappa}
 \quad}                                                           \tag{1}
$$
其中 $\kappa>0$ 固定。表可依赖辅助盒，无须在热力学极限取到。特别地，若 $J$ 是某点集 $D$ 的诱导图且 $u,v\in D$，左边还受 $\mathbf1_D(y)b_{uvPd}(y)$ 控制。面上 $d=0$ 的逐点上界取 $C a_R^2/R$。

记 $J_*$ 为辅助盒原图，$J_T=\sqrt T J\sqrt T$。在 $E_d$ 增厚 $d/4+2$ 内，
$$
     \mathbb E G^{(J_*)_T}_{uz}\lesssim B_d,\qquad
     G^{J_*}_{vz}\lesssim a_R .                                    \tag{2}
$$
前式为[折叠差分 (8)](../../large-charge/shallowtriangle.md#浅层平均)，只用一份参数时也成立。这里 $u$ 与镜面相距介于 $3R/4$ 与 $5R/4$，差分中的 $g(\lfloor cR\rfloor)\lesssim a_R$。固定 $R$ 后全部位置有限，取辅助盒充分大即可。面上入边用同一差分的深度一界，最近邻每步不能跨过面。所有不带折叠的二点、三点可用全格同名的 $G,H$ 上界，$H_{ab}(z)=\langle z_z^2\bar z_a\bar z_b\rangle$。

## 在已知的两个外段以内补边

取[短腿与回返 (4)–(5)](../drift/absorbed.md#隔开远边界的短腿)的充分小固定指数 $\alpha\in(0,1)$。只须考虑充分大的 $d$，其余由在入边切开及 (2) 得到。用以 $y$ 为心的四个盒，半径依次为
$$
       m=\lfloor d^{1/5}\rfloor,\qquad
       k=\lfloor m^{\alpha/4}\rfloor,\qquad
       h=\lfloor k^{\alpha/4}\rfloor,\qquad
       s=\lfloor h^{\alpha/4}\rfloor .
$$
记 $M_T^J$ 为[同号三角的指定两臂](../../large-charge/shallowtriangle.md#计一次普通访问)，从 $u,v$ 分别到 $y$，同图同一份流，只在第一臂每次访问乘 $T$。$M_T^{J,\mathrm{in}}$ 要求两臂自首次进入 $y+Q_k$ 以后均不离开 $y+Q_m$。当 $T$ 在 $y+Q_m$ 内恒一时，对每个 $t\in y+Q_s$，
$$
    G(y-t) M_T^{J,\mathrm{in}}
       \lesssim H^{(J_*)_T}_{ut}(y)G_{vy}
                     +G^{(J_*)_T}_{uy}H_{vt}(y).                   \tag{3}
$$
与[原图短边式 (6)](../../large-charge/shallowtriangle.md#保留第一臂的生存权)相比，$J$ 在 $y+Q_m$ 内也可任意删边。

证明时将两臂都读到首次进入 $y+Q_k$，停在刚抵达的 $w,z$，尚未消耗入口的参数。记两个外段共同产生的点半径为 $r$，它在 $y+Q_k$ 内为一。令 $\widehat J$ 仅把 $y+Q_h$ 内部边恢复到原强度。相同的两外段步列与标记下，原 $J$ 的联合前缀系数至多为 $\widehat J$ 的常数倍。事实上所有直接步因子相同，按[首达分解](../../large-charge/shallowtriangle.md#保留第一臂的生存权)，只需比较 $Z(J^r)/Z(J)$ 和 $Z(\widehat J^r)/Z(\widehat J)$，其中 $J^r=rJr$。沿任一恢复边 $ab$ 插值，当前图为 $J'$，对数比的下降速度为
$$
    0\le G^{J'}_{ab}-G^{(J')^r}_{ab}
         \le \sum_{x\in y+\partial Q_{k-1}} H_{ab}(x)
         \lesssim k^{-\alpha}.
$$
中间一步是保留在内盒的步列权不降，其余步列按[普通单访](../../switch/visit/ordinary.md)和 Ginibre 作并界。末步用[两条远腿的幂降](../drift/cone.md)及红外。共付 $\exp(C h^3 k^{-\alpha})\lesssim1$。此比较不依赖外段长度和外图的孔洞。

固定这两个外段。两条内尾留在 $y+Q_m$，所以仍可先把 $J^r$ 换成 $J_T^r$ 作上界，步列上边强不变，外部削弱只会抬高真空配分比。去掉留盒要求后，余下两条指定臂之和至多为 $H^{J_T^r}_{wz}(y)$，再用 Ginibre 恢复到 $\widehat J_T^r$。这时
$$
        G^{\widehat J_T^r}_{yt}
             \ge G^{y+Q_h}_{yt}\ge G(y-t)/2 ,
$$
由上述短腿界。用[同号三角 (3)](../../large-charge/collisionlimit.md)，把两项分别按先读第一外段和先读第二外段拼回，正如[指定臂计算 (6)](../../large-charge/shallowtriangle.md#保留第一臂的生存权)。具体地，第一项保留 $H_{wt}(y)$，先撤去第二外段对它的削弱，用第二外段和余下的 $G_{zy}$ 拼回未乘 $T$ 的二点。另一项保留 $H_{zt}(y)$，先撤去第一外段对它的削弱，用第一外段和余下的 $G_{wy}$ 拼回乘 $T$ 的二点。第一外段的生存权可吸入边强，入口处 $T=1$。由辅助端 $t$ 在首次入盒处以内，外段对它无损。于是所得两项至多为
$$
 H^{\widehat J_T}_{ut}(y)G^{\widehat J}_{vy}
                +G^{\widehat J_T}_{uy}H^{\widehat J}_{vt}(y)
$$
的固定倍数。此时方把 $\widehat J$ 增到 $J_*$，即证 (3)。若 $t=y$，直接用单臂乘积界。

## 同时控制全部删法

称两份参数在 $y+Q_m$ 内都恒一为好。任一份不满足的概率至多为 $C m^3g(d)\lesssim d^{-2/5}$，由[触面单访](../../sector/residue/fold-moment.md)以及充分大的辅助盒给出。坏时去掉该份，另份仍独立，在入边切开并用 (2)，统一付 $C d^{-2/5} B_d a_R$。好时用[两臂式 (4)–(5)](../../large-charge/shallowtriangle.md#计一次普通访问)及 Cauchy，
$$
   \mathbb E[\mathbf1_{\rm 好} N^J_T]
          \lesssim (B_d a_R)^{1/2}
                         \big(\mathbb E[\mathbf1_{\rm 好} M_T^J]\big)^{1/2}.
$$
去掉离开大盒再回来的情况，按[单臂回返 (5)](../drift/absorbed.md#隔开远边界的短腿)和 (2)，在 $M$ 上统一付 $C k^2 m^{-\alpha} B_d a_R$。对余下部分在 (3) 中先求和 $t$ 再取期望。

因此可取以下不含 $J$ 的表，乘充分大常数，
$$
 \begin{aligned}
 b(y)={}&d^{-2/5} B_d a_R+(B_d a_R)^{1/2}
       \Bigg[k^2 m^{-\alpha}B_d a_R\\
     &\hspace{6mm}+\frac1{X_s}\sum_{t\in y+Q_s}
       \left(a_R\mathbb E H^{(J_*)_T}_{ut}(y)+B_d H_{vt}(y)\right)
                  \Bigg]^{1/2}.
 \end{aligned}
$$
对中括号求 $y\in E_d$ 的和，交换 $y,t$ 后，对每个 $t$ 用[削弱图短壳 (1)](../drift/absorbed.md)及 (2)，和项至多为 $C|E_d|s^{-\nu}B_d a_R$，$\nu>0$。这里 $t$ 的可取位置数至多 $C|E_d|$，且它附近的 $u$ 臂始终保留 $B_d$。再对外面的平方根用 Cauchy，$s$ 是 $d$ 的固定正幂量级，得到 (1)。
