# 单个二荷增长纪录处的远端损失

**原格推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 的零场自由态。沿用[无全列极限的单根估计](history.md)的轴值 $g_t,b_t$、$\Gamma_t=t^3b_t$ 和两种磁化率 $X_t,Y_t$。另记
$$
    u_t=X_t/t^3,\quad d_t=b_t/g_t,\qquad
    \mathcal R_\sigma=\{n\ge0:\ Y_{2^n}/2^{\sigma n}
            > Y_{2^i}/2^{\sigma i}\ \text{对全部 }0\le i<n\} .
$$
固定 $0<\sigma<1$。只在 $t=2^n$、$n\in\mathcal R_\sigma$ 工作。取充分小的 $\sigma$ 时，由[二荷正幂下界](../endpoint/power.md)与[前缀纪录](../winding/prefix.md#每段向内区间都可选层)，$\mathcal R_\sigma$ 有正下密度。

## 结论

有限原格删弱图在 $Q_{Lt}(z)$ 完整，$L$ 是充分大的固定数。写 $U$ 为 $Q_{3t}(z)$ 或其上的均匀概率，$G,C$ 为本图零场二点和整荷矩。$x\notin U$ 是任意弱端，另一端 $v$ 满足
$$
    D=|v-z|_\infty\ge C_0t,\qquad G(v,U)\ge c_0 g_{\lfloor D/16\rfloor},
$$
$C_0$ 充分大，$c_0>0$ 任意固定。若从 $x$ 到 $v$ 读一条总质量 $G(x,v)$ 的普通桥 $\nu_{xv}$，以 $G'$ 表余图二点，含实际振幅，则
$$
 \boxed{\quad
    \int [G(U,U)-G'(U,U)]\,d\nu_{xv}
              \gtrsim\operatorname{Av}_{i,j\in U} C(i+j-x-v).
 \quad}                                                             \tag{1}
$$
常数可依赖 $\sigma,c_0,C_0$，不依赖 $D/t$。若有预定端点读数振幅，两边同乘其积即可。以下只证充分大的 $t$。半径 $3t$ 可改为任意预定固定倍，完整邻域及 $C_0$ 相应放大。这里未要求普通磁化率在所有尺度超一次增长。

## 纪录末端的荷比下降

固定 $3/2<\rho<3$，如[两个历史最大值之比](../drift/ratio.md#任意前两尺度的单向界)，设
$$
   A_j=\max_{i\le j}2^{-\rho(j-i)}u_{2^i},\quad
   B_j=\max_{i\le j}2^{-\rho(j-i)}b_{2^i},\quad P_j=B_j/A_j ,
$$
只取 $i\ge0$。则有 $\epsilon>0$，
$$
   \boxed{\qquad
       P_n/P_j\lesssim_\sigma 2^{-\epsilon(n-j)}
              \qquad(0\le j\le n,\ n\in\mathcal R_\sigma).
   \qquad}                                                         \tag{2}
$$
此处及下文常数还可依赖固定 $\rho$。先有 $P_j\lesssim P_i$ 于所有 $i\le j$，由所引单向界 (2)。对任意 $\tau\in(0,1)$，$j\in\mathcal R_\tau$ 时置 $s=2^j$，则
$$
 \begin{aligned}
  P_j&\asymp d_s,\qquad u_s\asymp g_s,\qquad Y_s\asymp s^3 b_s^2,\\
  g_l/g_s+b_l/b_s&\lesssim_\tau (s/l)^{p_\tau}
                      \quad(1\le l\le s),\qquad p_\tau=(3-\tau)/2<3/2 .
 \end{aligned}                                                      \tag{3}
$$
由[二荷增长纪录 (3)–(4)](../winding/record.md#同一列的两个性质)。$g,b$ 在 $s$ 的每个固定倍数上亦上下可比，见[合格壳 (3)](../../embedding/association/residence-power.md#结论)。该尺度的方差归一磁四阶亏损有严格正下界。

先证对任意 $\tau$，若 $j\in\mathcal R_\tau$、$j-i\to\infty$，则 $P_j/P_i\to0$ 一致成立。否则有趋长的区间 $[i,j]$，其上所有 $P$ 两两可比，原因是单向界和 $P_j/P_i$ 的正下界。每段内 $\mathcal R_{\tau/2}$ 占固定正比例，正如[后缀纪录计数](../winding/prefix.md#每段向内区间都可选层)，取 $\log_2Y_{2^k}-(\tau/2) k$ 的历史最大值，末端比 $i$ 处至少高 $(\tau/2)(j-i)$，而单步增量有界。

在这些区间等权取根，对[磁场律平移表](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)加入 $\mathcal R_{\tau/2}$ 的指标函数，取平稳极限。原点带标记有正概率，且此时磁场律非高斯，由 (3) 后的四阶亏损及矩收敛。再固定 $m\ge2$，若 $0,-m$ 同时有标记，则在原格逼近时两端 $R,r=2^{-m}R$ 均满足 (3)，且 $b_r/u_r\lesssim b_R/u_R$，常数与 $m$ 无关。固定 $m$ 时可舍去区间开头 $m$ 个根。由[一次远标后的近访问 (2)](../drift/visits.md#同号两腿下界)，同一固定光滑概率窗缩至 $2^{-m}$，与关于 $x_1=2$ 的镜像所作的同号平方反射内积，在盒单位下至少为一个独立于 $m$ 的正常数。取固定 $m$ 先传至极限，再取可数交。由复返，几乎每个带标记的根在负方向有无穷多个带标记下标。故同号二次点裂反射态非零。这与[伸缩不变概率的非高斯样本](../kelvin/orbit.md)矛盾。这里仅在两端都有标记的情形用近访问估计，中间不要求可比。

取 $\tau=\sigma/2$，于是存在固定 $m_0$，对 $j\in\mathcal R_{\sigma/2}$ 及 $i\le j-m_0$ 有 $P_j\le P_i/2$。对任意 $[j,n]$，$n\in\mathcal R_\sigma$，按以上计数选出至少 $c(n-j)-C$ 个间隔至少 $m_0$ 的 $\mathcal R_{\sigma/2}$ 纪录，并舍去最靠近 $j$ 的 $m_0$ 个位置。顺次应用折半，末段用一次单向界，得到 (2)。

特别地，给定任意小的 $\xi>0$，对全部充分大的上述 $t$，可取
$$
    r=2^j,\quad j\in\mathcal R_{\sigma/2},\quad
                  c_\xi t\le r\le t/1000,\qquad d_t\le\xi d_r .
                                                                    \tag{4}
$$
只须在末尾固定长区间内选一枚距末端足够远的纪录，再用 (2)–(3)。$c_\xi>0$ 只在选好 $\xi$ 后固定。

## 单个纪录内的两弱端时间

证[前文 (3)–(5)](history.md#完整内区的单点)在 $t$ 及 $r$ 处仍成立，常数与 $r/t$ 无关。下文以 $s$ 表任一 $\mathcal R_{\sigma/2}$ 纪录的半径，$Q$ 为边长固定倍 $s$ 的立方格块，外端 $x,v$ 在 $Q$ 外。$n_Q=|Q|$，$Z_Q=\sum_{i\in Q}T_i/\Gamma_s$，且
$$
  A_Q=\operatorname{Av}_{i,j\in Q} C(i+j-x-v)/g_s,\qquad
  H_Q=(2\Gamma_s)^{-1}\sum_{i\in Q}C(2i-x-v).
$$
要证
$$
   G(y,i)\gtrsim G(y,Q)\quad(i\in Q,\ y\text{ 任意}),\qquad
   A_Q+\int Z_Q^2\,d\nu_{xv}\lesssim H_Q=\int Z_Q\,d\nu_{xv}.       \tag{5}
$$
完整邻域取充分大固定倍 $s$。

先由六面出盒和 $g_s\asymp u_s$ 得 $G(i,j)\asymp G_\infty(i-j)$ 于所需内区。确实出盒上界为 $C u_{Ls}\lesssim g_s/L$，而内区全格二点均至少为 $c g_s$。行平方和至多 $C n_Q g_s^2$，由 (3) 的 $2p_{\sigma/2}<3$。所以对[开迹二访](../../switch/background.md#定理)用
$\sum_{k\in Q}G(j,k)G(k,i)\lesssim n_Q g_s^2\lesssim n_Q g_sG(j,i)$，照前文即得 (5) 首项。这里未在任意小距离使用轴二点固定倍率可比。

下面将[两枚弱端的相对时间 (1)](../../non-gaussianity/fourarm/pair.md#结论)改成单个纪录的估计。目标先取右边为 $A_Q+H_Q$。说明如何处理子格中没有纪录的情况。仅在本段取 $\rho=5/3$，对边长 $d$ 的子格置
$$
       R=\max(1,s/d),\qquad G_*=g_s R^\rho,\qquad B_*=b_s R^\rho .
$$
用所引文的奇数标记 $m$、$k=(m+1)/2$、$e=0,1$、近对 $a,b$、两份路的总量 $Z$ 及分离距离 $l=d/L'$。$L'$ 最后按 $m$ 选充分大。对充分大的 $l$，该文 (3) 改为
$$
      \operatorname{av} C(P)
          \lesssim_{m,L'} R^{12+\rho(k+1)} Z B_*^m g_s^e .          \tag{6}
$$
以下给出额外幂的来源。

* 每个辅助偶极 $x_i-y_i$ 仍在距离 $[l/16,l/8]$ 上随机取点。令 $h_i=G(x_i,y_i)$，则 $h_i\gtrsim g_s$，且不同偶极间的普通配对二点至多 $C\min(h_i,h_j)$。因跨中心距离至少 $3l/4$，而同一偶极的一范距离至多 $3l/8$，只用全格位置比较和完整内区二点下界即可。所以对任意部分偶极、任意各自取向，矩的上界由普通 Wick 至多为 $C_m\prod h_i$。逐个用[双副本积](../../infrared/charged.md#证明)把相反取向的上界换为所需取向的下界，得保护分母至少 $c_m\prod h_i\gtrsim g_s^k$。
* 左输出已无弱端。用[分离字上界 (1)](../../non-gaussianity/twoplane/envelope.md#分离多点)，将最近距离截短至 $c l$，二荷付 $C_{L'} B_*$，普通点付 $C_{L'}\sqrt{G_*}$，由 (3) 和 $\rho>p_{\sigma/2}$。仅有 $a,b$ 彼此可能过近时，两者合付 $C_{L'}(G_*+g_{\lfloor |a-b|/4\rfloor})$，约定 $g_0=1$。若都留下，它们在右输出不出现，可先按原大格平均，轴值的行和至多 $C s^3 g_s$，由位置比较或 (3)。$a=b$ 且异号时可去掉这两枚标签。这里所引球面模型估计只使用全格反射、标签交换及轴向单点预测，在 XY 自由态 $\beta_\chi$ 均可用。也可用[保留一对近腿 (7)](../../non-gaussianity/branch/cumulant.md#去掉符号结论的几何限制)的格点证明。
* 右输出未保留的普通配对各付 $C_{L'}G_*$，一枚二荷去两枚辅助腿付 $C_{L'}B_*G_*$，仍是分离上界。记 $q$ 为所选正二荷位置数，$\varepsilon$ 为有无选中 $a$。若两弱链未去同一个二荷，保留它们所遇的 $j\le2$ 枚二荷，按[两条弱链 (5)](../../non-gaussianity/fourarm/pair.md#右输出的两条弱链)接回，所余平均至多 $C R^{12}g_s Z B_*^j$，只用了 $\Gamma_s/d^3\lesssim R^3 B_*$。其余两份的因子分别为
$$
   B_*^{m-q}G_*^{1+e-\varepsilon},\qquad
   B_*^{q-j}G_*^{k+\varepsilon-2}.
$$
  若两弱链同去一枚二荷，所余平均至多 $C R^3 B_* H_Q$，第一份因子不变，第二份改为 $B_*^{q-1}G_*^{k+\varepsilon-1}$。各除以 $c_m g_s^k$，即得 (6)。

按所引文[两种时间的分格](../../non-gaussianity/fourarm/pair.md#合并两种时间)递推，第 $d$ 档的分离费用除以 $Z\Gamma_s^m$ 并计入子格数后，至多为
$$
             C_{m,L'} R^{15+\rho(k+1)-m(3-\rho)} .
$$
选 $m$ 使指数严格为负，再选 $L'$ 使每层集中项的固定倍被吸收。有界 $d$ 的底层费用至多 $C_{m,L'}(\Gamma_s H_Q+n_Q A_Q)$，由 $\Gamma_s\gtrsim s^{3-\rho}$ 也被同一余量吸收。用两链的零次和高次矩回代 $Z$，得到 $\int Z_Q^2\,d\nu_{xv}\lesssim A_Q+H_Q$。

最后，[分离三点下界](../../embedding/association/harmonic-bridge.md#结论)在 $s$ 处可用，因 (3) 使它为合格壳。以刚证的二次矩扣掉出盒损失，再用[两次背景开迹](../fractal/diagonal.md#第一枚外腿的普通响应)，逐步同[前文两弱端的合并](history.md#两根外腿的一访与时间)，即有 $A_Q\lesssim H_Q$。这些步骤只在 $s$ 的固定倍率处取分离位置或求行和。这就证明 (5)。

## 保留远处轴值

设 $i,w$ 离 $z$ 均为 $O(t)$，且 $|i-w|\asymp t$，$D=|v-z|\ge C_0t$。在全格有
$$
                  C_\infty(2i-w-v)\lesssim b_t g_{\lfloor D/16\rfloor}.
                                                                    \tag{7}
$$
远端代价用实际轴值，避免在多个远壳求和时反复计入先前的磁化率。

平移 $i$ 至原点，记 $a=w-i,\ p=v-i,\ d=|p|$。照[三个独立方向移动远端 (4)](../../large-charge/nearleg.md#用三个独立的反射方向移动远端)连续使用三次单普通腿反射，直接将固定的 $a$ 代入其中的 $-y$。每一步的镜像误差有两枚普通腿离原点至少 $d/4$。由[逐腿反射 (1)](../../large-charge/pointmirror.md)，至多 $C b_t g_{\lfloor D/16\rfloor}$。三步主项的 $p'$ 有 $\gtrsim d^3$ 个互异位置，$d/2\le |p'|\le d$。对这些位置取平均，令 $D'=\lfloor 3d/4\rfloor$，放大到 $D'/2+|a|\le |p'|\le3D'-|a|$。取 $C_0$ 足够大保证 $D'\ge32|a|$。由[远壳平均 (1)](../../non-gaussianity/twoplane/average.md#结论)至多
$$
       C g_{\lfloor D'/4\rfloor}
           \max_{l\le|a|}(l/|a|)^\rho b_l
                       \lesssim g_{\lfloor D/16\rfloor} b_t .
$$
该平均的输入同分离字上界，普通链的分格在 XY 用两分量即可。这里 $d\ge D-O(t)$，$D'/4>D/16$，没有在 $D$ 处要求倍增。

## 小格内的真损失

取边长 $r$ 的子格块 $B\subset U$，另取 $V\subset U$，使其边长及到 $B$ 的距离均为 $t$ 量级。在 $i,u\in B$，$w\in V$ 上还有
$$
              C_\infty(i+u-v-w)
                     \lesssim b_t g_{\lfloor D/16\rfloor}/d_r .     \tag{8}
$$
用[二荷纪录处的一段 (4)](../pole/split.md#二荷纪录处的一段)，以 $w$ 为共同锚点，近端半径取 $r$，另一外端 $v$ 任意。$r$ 满足二荷纪录要求，$w$ 到近端各点距离为 $t$ 量级。它与近端的普通二点在 $8r$ 邻域可比，无限臂一访与普通二点之比至多 $C d_t$，由[合格壳 (3)](../../embedding/association/residence-power.md#结论)。因此取 (4) 的 $\xi$ 足够小，可用该单段式。两个同点项用 (7)，得到 (8)。常数不依赖 $r/t$。

由 (5)，$G(i,v)\gtrsim c_0 g_{\lfloor D/16\rfloor}$ 于 $U$。以 (7)–(8) 代入[一枚锚端的交换](../wire/anchor.md#弱端只出现一次)，以 (5) 分别用于 $B$ 及 $U$，即能按[保留响应充分的远端](history.md#留一枚响应充分的远端)的证明迫使损失。具体取有界重叠的 $B$ 覆盖，若所有 $G'(B,V)\ge c_1g_t$，这些桥合计的归一时间积分至多 $C(d_t/d_r)H_U$。常数独立于 $r/t$，故可先把 $\xi$ 固定得足够小。其余桥由 (5) 和 Cauchy 质量至少为 $c H_U$，且每条都有 $G(U,U)-G'(U,U)\gtrsim (r/t)^3g_t$。由 (4) 最后这个比例有统一正下界，故 (1) 成立。
