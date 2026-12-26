# 反射下界中浅层权的严格幂降

**研究推导，待复核。** 取[全方向相对估计](cone.md)的三维最近邻铁磁 XY、零场、自由态 $\beta_\chi$。写 $g(j)=G(je_1)$，$X_R=\sum_{Q_R}G$，$p_\pm$ 为 $\log_R X_R$ 的上下极限。设
$$
          Y_\kappa(R)=1+\sum_{j=1}^R j^{1-\kappa}g(j).
$$
存在常数 $0<\kappa<1/4$，使所有 $R\ge2$ 满足
$$
       \boxed{\qquad Rg(R)Y_\kappa(R)\gtrsim 1 .\qquad}             \tag{1}
$$
它加强了[一臂保留生存权的同号三角](../../large-charge/shallowtriangle.md)的 $Rg(R)Y_0(R)\to\infty$。特别地，
$$
 \boxed{\quad
   G(x)\gtrsim (1+|x|)^{-2+\kappa},\qquad
   X_R\gtrsim R^{4/(3-\kappa)},\qquad
   p_-\ge\frac{2p_+}{2p_+-1-\kappa}.
 \quad}                                                           \tag{2}
$$

## 经平滑荷比的另一推导

若只求 (1)，前文[完整浅层因子 (1)](../../large-charge/fulldepth.md)与[严格幂降 (1)](power.md)已经足够。确实，前者给
$$
 Rg(R)Y_0(R)\gtrsim q_\ell^{-1},\quad
 q_\ell=\frac{\max_{j\le\ell}2^{7j/4}\sqrt{K(2^j e_1)}}
                    {\max_{j\le\ell}2^{7j/4}a_{2^j}},\qquad
 \ell=\lfloor c\log_2 R\rfloor,
$$
其中 $c>0$ 固定，$a_l=X_l/l^3$。若分子最大值在 $j\ge\ell/18$ 处取得，就有 $q_\ell\lesssim 2^{-\delta\ell/18}$。若在更早处取得，分子由红外至多为 $C2^{\ell/24}$，分母由[反射 (5)](../../os/reflection.md#所有尺度的幂次)至少为 $c'2^{\ell/12}$。故 $Rg(R)Y_0(R)\gtrsim R^\kappa$ 对某个 $\kappa>0$ 成立，再用 $Y_\kappa(R)\ge R^{-\kappa}Y_0(R)$。下文给出在每个浅层组实际收费的另一证明。其中削弱图短边的平均不需在图内另作二点下比较。

## 两条带生存权的臂

采用[同号三角 (4)–(8)](../../large-charge/shallowtriangle.md#计一次普通访问)的有限自由盒与折叠试验。下面所写期望界均指先固定 $R$ 及所有位置，再令各自由盒穷竭时的上极限。取 $r=\lfloor R/4\rfloor$，镜面为 $x_1=r$，在内侧独立抽两份反射参数，乘积为 $T$，在面及背面取零。原耦合为 $J$，削弱图为 $L=\sqrt T J\sqrt T$。取 $u=0$，并取 $|v|\ge10R$ 足够远，使 $G(v-z)\le2G(v)$ 在 $Q_{2R}$ 成立。对 $1\le d\le R/80$ 写
$$
 D=\{y:d\le r-y_1<2d,\ |y_2|,|y_3|\le r\},\qquad
 B_d=g(\lfloor R/32\rfloor)d/R .
$$
由[反射差分 (8)](../../large-charge/shallowtriangle.md#浅层平均)，$\mathbb E G^L_{uz}\lesssim B_d$ 在 $D$ 增厚 $d/4+2$ 的区域内成立。这里对大的 $d$，增厚后深度仍与 $d$ 可比，法向距离仍与 $R$ 可比，故同一差分估计不变。只保留一份参数时也成立。

$N_T(u,v;y)$ 是普通链经过 $y$ 且在首次抵达 $y$ 之前按参数 $T$ 每步生存的质量。证明存在 $\kappa>0$ 满足
$$
    \sum_{y\in D}\mathbb E N_T(u,v;y)
              \lesssim d^{-\kappa}|D| B_d G(v).                      \tag{3}
$$
只须考虑充分大的 $d$，有界的 $d$ 在入边切开并应用反射差分即可。

令 $\alpha$ 为[短腿及回返估计 (4)–(5)](absorbed.md#隔开远边界的短腿)中的指数。固定
$$
       m=\lfloor d^{1/5}\rfloor,\qquad h=\lfloor m^{\alpha/4}\rfloor,
       \qquad s=\lfloor h^{\alpha/4}\rfloor.
$$
对每个 $y$，称两份参数在 $y+Q_m$ 内都为一的事件为好。任一份在该盒不恒一的概率至多 $C m^3 g(d)\lesssim d^{-2/5}$，由[触面单访 (5)](../../sector/residue/fold-moment.md)逐点相加。坏事件上丢掉坏的那份，保留另一份，在入边切开。用独立性和反射差分得其贡献至多 $C d^{-2/5}|D|B_dG(v)$。

在好事件上，用 [同号三角 (5)](../../large-charge/shallowtriangle.md#计一次普通访问)
$$
       N_T(u,v;y)\lesssim
           \left[M_T(u,v;y)G^L_{uy}G^J_{vy}\right]^{1/2},
$$
其中 $M_T$ 为同图从 $u,v$ 分别连到 $y$ 的两条普通链，指定各末端标签，第一臂每次访问乘生存权。只须证明好事件上的 $M_T$ 期望和至多 $C d^{-2\kappa}|D|B_dG(v)$，再对所有 $y$ 与折叠试验一起用 Cauchy。

限制两臂从首次进入 $y+Q_h$ 后都不离开 $y+Q_m$，记为 $M_T^{\rm in}$。由[单臂事件界 (4)](../../large-charge/shallowtriangle.md#计一次普通访问)，第一臂的例外用 $L$ 图的单链质量乘 $G^J_{vy}$，第二臂则用 $J$ 图的单链质量乘 $G^L_{uy}$。应用[回返界 (5)](absorbed.md#隔开远边界的短腿)并保留离开后再回来的一整个三点读数，故例外贡献总共至多
$$
       C h^2 m^{-\alpha}|D| B_d G(v)
                 \lesssim m^{-\alpha/2}|D| B_d G(v).
$$

## 在削弱图上平均辅助端

任取 $t\in y+Q_s$，有 $G^{y+Q_h}_{yt}\ge G(y-t)/2$，见[短腿界 (4)](absorbed.md#隔开远边界的短腿)。所以对好事件上的留盒贡献，应用[同号三角 (6)](../../large-charge/shallowtriangle.md#保留第一臂的生存权)得
$$
   G(y-t) M_T^{\rm in}(u,v;y)
       \lesssim H^L_{ut}(y)G^J_{vy}+G^L_{uy}H^J_{vt}(y).
$$
原式对辅助腿的要求正是上述短腿下界，常数与三重半径无关。$t=y$ 时用普通乘积界即可。

先对 $t\in y+Q_s$ 求和，再对 $y\in D$ 求和。右边求期望时可去掉好事件。所有可能的 $t$ 总共至多 $C|D|$ 个。对固定 $t$，左边第一因子所对应的短腿和在换序前恰为 $X_s$。右边第一项在换序后用[削弱图短壳 (1)](absorbed.md)，其中 $\max_{|z-t|\le s}\mathbb E G^L_{uz}\lesssim B_d$。第二项对确定的原图 $J$ 用同一个估计，$\max_{|z-t|\le s}G^J_{vz}\le2G(v)$，再对 $G^L_{uy}$ 用反射差分。合计得
$$
 X_s\sum_{y\in D}\mathbb E[\mathbf1_{\rm 好}M_T^{\rm in}(u,v;y)]
            \lesssim |D|s^{-\nu}X_s B_dG(v).
$$
由于 $m^{-\alpha/2}$ 与 $s^{-\nu}$ 均按 $d$ 的严格负幂衰减，取充分小的 $\kappa\le\alpha$ 即得 (3)。

## 首次停止与全部尺度

照[首次失败](../../large-charge/shallowtriangle.md#首次失败)取 $Q_r$ 的六面，每面三份独立参数。固定致停面及致停份，若 $y$ 至该面深度为 $j$，则该点的失败质量至多
$$
          2g(2j)\mathbb E N_T(u,v;y)
$$
其中 $T$ 取同面另两份的乘积。对 $j=0$ 用入边的差分，除以普通链总质量 $G(v)$ 后该面至多付 $C Rg(\lfloor R/32\rfloor)$。对 $d\le j<2d$、$d$ 二进且 $d\le R/80$，由 (3) 除以总质量后至多
$$
               C Rg(\lfloor R/32\rfloor)d^{2-\kappa}g(d).
$$
余下深层 $j\ge R/80$，去掉所有生存权，用[相对幂降 (1)](cone.md)得总贡献除以 $G(v)$ 后至多
$$
 Cg(\lfloor R/256\rfloor)\sum_{y\in Q_r}(1+|y|)^{-\alpha}G(y)
       \lesssim Rg(\lfloor R/256\rfloor) Y_\kappa(R).
$$
各浅层的和也受同一上界控制。因到达盒面至迟必失败，总贡献至少为一。换 $R$ 为 $256R$ 且用 $Y_\kappa(256R)\lesssim Y_\kappa(R)$ 即得 (1)。

最后，$Y_\kappa(R)\lesssim R^{1-\kappa}$ 给 (2) 的逐点下界，使用 $G(x)\ge g(|x|_1)$。若全部尺度有 $X_l\lesssim l^p$，其中 $p>1+\kappa$，则
$$
  Y_\kappa(R)
    \lesssim 1+\sum_{l\le R}^{\rm dyad}
              l^{-1-\kappa}\min(l^p,X_R)
       \lesssim X_R^{1-(1+\kappa)/p}.
$$
由 $g(R)\lesssim X_R/R^3$ 和 (1) 推出 $X_R\gtrsim R^{2p/(2p-1-\kappa)}$。先取 $p=2$，再令 $p\downarrow p_+$ 即得其余两式。这个下界仍容许早期的 $Y_\kappa$ 大壳影响当前尺度。
