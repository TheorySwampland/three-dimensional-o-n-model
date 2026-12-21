# 超过所有对数幂时的一条条件容量界

**研究稿，待复核。** 取三维零场最近邻铁磁 XY 在自由磁化率阈值 $\beta_\chi$ 的全格自由态。假设 W，即按方差定标的磁场每个标度子列极限的四点都满足 Wick 分解。用 $z_x=e^{\mathrm i\theta_x}$、$G(x)=\langle z_x\bar z_0\rangle$，
$$
 \begin{gathered}
 X_R=\sum_{Q_R}G,\quad A_R=X_R/R^3,\quad
 D_R=X_R A_R,\quad \mathcal B_R=\sum_{Q_R}G^2,\quad
 Y_R=\sum_{x\in Q_R}\langle z_x^2\bar z_0^2\rangle,\\
 S_R=\sum_x G(x)\exp(-|x|_2^2/(2R^2)),\qquad Q_R=\{|x|_\infty\le R\}.
 \end{gathered}
$$
对镜面 $\{x_1=0\}$ 作[单份折叠](../../sector/fold.md)，$F$ 为 $\alpha$ 触面迹实际访问的点集。$K_0$ 是正半空间内任意固定紧长方体。正容量 $C_+$ 用全格 $G$ 定义为支于该集合的概率测度最小能量的倒数，空集取零。先在固定格点尺度取反射对称自由盒上极限。

## 结论

用[固定形状光滑磁窗](rate.md#参数与结论)的四阶亏损 $\Delta_s$。对整数 $l$ 置
$$
 \mathcal T_l=\min\left\{\log l,\
   -\log\max_{l^{1/5}\le j\le l}\Delta_{2^j},\
   \left(\max_{l^{1/5}\le j\le l}
                   \frac{\log(2+Y_{2^j})}{j}\right)^{-1}\right\}.
$$
两处最大值均取整数指标，只检查 $l$ 以前的一段，$-\log0=+\infty$。由 W 及[荷二增长判据](../../large-charge/chargecriterion.md)，$\mathcal T_l\to\infty$，不要求普通二点和有统一下增长。

存在固定 $\omega>0$，若
$$
 \boxed{\quad
    \liminf_{l\to\infty}
       \frac{\log(2+D_{2^l})}{(\log l)\mathcal T_l^\omega}
                               <\infty ,
 \quad}                                                             \tag{1}
$$
则有一列 $R=2^L\to\infty$，同时满足
$$
 \begin{gathered}
       \limsup S_{2R}/S_R\le\sqrt8,\qquad
       \liminf S_{4R}/S_{2R}\ge\sqrt8,\qquad
                   D_R/\mathcal B_R\le L^{-1+o(1)},\\
 \boxed{\qquad
          A_R\limsup_{\rm box}\mathbb E C_+(F\cap RK_0)
                                \le L^{-1+o(1)} .
 \qquad}                                                            \tag{2}
 \end{gathered}
$$
因此在同一列上得到[正源障碍 (14)](../../large-charge/positiveobstacle.md#与随机删点的关系)的孔集修正。这里不涉及该文 (15) 的延拓证明。

(1) 包含[固定对数幂条件](../thin/cost.md#结论)，在该条件下原有的 $O(1/L)$ 更强。举一组新的充分条件。若某个固定 $b>0$ 使 $\Delta_{2^j}\le C j^{-b}$，且对所有大 $j$ 有
$$
                D_{2^j}\le\exp(C(\log j)^{1+\omega}),
$$
则 (1) 成立。事实上 $Y_{2^j}\le\mathcal B_{2^j}\lesssim1+\sum_{i\le j}D_{2^i}$，故第三项远大于 $\log l$，第二项至少为 $c_b\log l$。这一情形允许 $D_R$ 超过每一个固定的对数幂。一般的 (1) 把可允许的增速直接写成磁矩实测量，不断言 W 已经给出上述任一种定量速度。

## 选择同一转折列

取[分隔试验](split.md)中的 $\nu>0$，令 $\omega=\nu/4$。若 $D_R$ 沿某列有界，直接用[原有转折列](../thin/cost.md#结论)。其余设 $D_R\ge1$ 对所有充分大半径成立。取满足 (1) 的一列 $l$，置
$$
        b_l=\mathcal T_l^{2\omega},\qquad
               d_i=S_{2^i}^2/2^{3i}.
$$
$d_i\asymp D_{2^i}$ 由滑动红外及倍增得到。在 $1\le i\le l$ 中取使 $d_i/i^{b_l}$ 最小的 $j$。必有 $j>\sqrt l$，因为 $d_i$ 有统一正下界而 $\log d_l=O(\mathcal T_l^\omega\log l)=o(b_l\log l)$。

若 $d_{j+1}/d_j<1-1/\log l$，就在这一条件保持时继续向右走。因 $d_l\le\exp(C(\log l)^{1+\omega})$ 且全部 $d_i$ 有正下界，至多再走 $O((\log l)^{2+\omega})$ 步就停下，故 $j\le 2l$。新位置仍为此前 $d_i/i^{b_l}$ 的历史最低，且 $d_j\le d_l$。取 $L=j-1$ 及 $R=2^L$。由
$$
          1-1/\log l\le d_{j+1}/d_j,\qquad
                  d_j/d_{j-1}\le(j/(j-1))^{b_l}=1+o(1)
$$
即得两条转折条件。再由倍增和历史比较，
$$
 \begin{aligned}
       D_R&\le C d_l,&
       D_{2^i}&\ge c D_R (i/L)^{b_l}\quad(1\le i\le L).              \tag{3}
 \end{aligned}
$$
常数与 $b_l$ 无关，因 $(1+1/L)^{b_l}=1+o(1)$。

取[剩余权](weight.md)的 $T=T(L)$，定义 $m=\lfloor T^{1/100}\rfloor$、$\ell=\lceil2\exp(m^{25})\rceil$。因 $\sqrt l/2\le L\le 2l$，有 $[\sqrt L/2,L/8]\subset[l^{1/5},l]$ 及 $\log L\gtrsim\log l$，故
$$
       T\gtrsim\mathcal T_l,\qquad b_l\lesssim T^{\nu/2},\qquad
                      \log D_R\lesssim T^{\nu/4}\log L .            \tag{4}
$$
在这一列有 $g(R)\gtrsim A_R$，因为 $S_{4R}-S_{2R}\gtrsim X_R$，小盒 $Q_{\delta R}$ 对该差只贡献 $O(\delta^2 X_R)$，余下可用 $C R^3g(\lfloor\delta R\rfloor)$ 上界。取固定 $\delta$ 后按轴向对数凸性外推，如[转折点比较](../thin/core.md#将给定指标移到转折点)。这也给出 $z\in RK_0$ 时 $g(2z_1)\gtrsim_{K_0} A_{z_1}$，正是根试验的外端条件。

## 各段的条件失败概率

以下写 $b=b_l$，保持 $C_m=C_*m$，$C_*$ 如[增长次数下的剩余权 (1)](weight.md)。为避免与 $B=g(2n)$ 混淆，令 $P_0=4096C_m$。取
$$
 J_1=\lceil\sqrt L\rceil,\quad J_{j+1}=P_0 J_j,\quad
                   C_m J_s\le L/128<C_m J_{s+1}.
$$
有
$$
       \log P_0=O(\log(2+T)),\qquad
       L/(128 C_m P_0)<J_s\le L/(128 C_m),\qquad
                  s\gtrsim\log L/\log(2+T).
$$
在第 $j$ 段取 $I_j=\mathcal R\cap[J_j,C_mJ_j]$。用 (3) 与剩余权，任去掉至多 $m-1$ 个指标半径 $\ell-1$ 的邻域后，剩余权至少为
$$
                 V_j=cD_R J_j(J_j/L)^b .                            \tag{5}
$$
所有隐常数在 $m$ 增长时一致。顺便，在 $j=s$ 时每个下降纪录的独立一范数壳给 $\mathcal B_R$ 贡献至少 $cD_{2^i}$，故
$$
       \mathcal B_R/D_R\ge c V_s/D_R
            \ge c L\exp[-C(b+1)\log(2+T)]=L^{1-o(1)}
$$
最后一步用 $T\le\log L$ 和 (4)。

对离 $RK_0$ 边界至少 $5R^{1/31}+2$ 的点 $z$ 按 $\Lambda_z$ 偏置选根，沿两臂读到首次距根 $2^{8 C_m J_j}$。称某 $i\in I_j$ 成功，若该前缀在相应环带的份额至少为 $\theta X_{2^i}$。取 $E_j$ 为成功指标所占的 $D_{2^i}$ 总权低于 $\xi V_j/2$ 的事件，$\theta,\xi$ 用[真实根试验 (2)](rate.md#参数与结论)。

每次在剩余指标内按 $D_{2^i}$ 正比选取一个指标，删除它的 $\ell-1$ 邻域，直至取出 $m$ 个。给定 $E_j$ 以及根迹几何，每次取到成功指标的条件概率至多 $\xi/2$。由 Markov，至少一半的抽取结果中成功不足 $\xi m$ 个。这些半径满足[任意大间隙的试验](split.md)条件，共同截断只增加份额。由此对任意此前各段的失败交事件的指示 $f$，
$$
         \mathbb E_*[f\,;E_j]\le q\mathbb E_*f+2e^{-(\log L)^2},
                        \qquad q=2e^{-cT^\nu}.                      \tag{6}
$$
实际上 $2^{8 C_m J_{j-1}}+2\le 2^{J_j/64}$。所读资料对根两腿交换不变。由 $C_m J_j\le L/128$，试验半径和截断半径均在允许范围内。对任意连续末尾 $k$ 段迭代 (6)，全部失败的概率至多 $q^k+4 e^{-(\log L)^2}$。

## 均衡测度的分组

记 $A=F\cap RK_0$，置
$$
 U_j^a(x)=\sum_{i\in I_j} g(32\cdot2^i)
                     |A\cap(x+Q_{a2^i})|\quad(a=3,4),\qquad
                          H_j=c_0 V_j .
$$
取常数 $c_0$ 充分小，由每点份额至多一及下降纪录处 $g(32\cdot2^i)\gtrsim A_{2^i}$，根处 $U_j^3<H_j$ 蕴含 $E_j$。由[度数去偏及均衡势分摊 (2)–(4)](../hole/layer.md#各处只付最大的成功段)，
$$
 \begin{aligned}
 A_R\limsup_{\rm box}\mathbb E C_+(A)
   &\le C D_R(q^{s/2}+e^{-(\log L)^2/2})\\
   &\quad+C\sum_{k=0}^{s-1}\frac{D_R}{H_{s-k}}
                         (q^{k/2}+e^{-(\log L)^2/2}).              \tag{7}
 \end{aligned}
$$
具体地，末尾 $k$ 段都未达小盒门槛的原始点数期望至多 $C X_R(q^{k/2}+e^{-(\log L)^2/2})$。边带的相对体积是负幂小阶，可并入该项。若以达到 $U_j^4\ge H_j$ 的最后一段 $j$ 给均衡测度分组，组质量乘 $H_j$ 至多为末尾 $s-j$ 段小盒均不足的点数的常数倍。因为组中每点的被计邻点在更大的段上仍不足小盒门槛，且在每个邻点求和时，由轴向下降和均衡势在正支撑等于一，支付的总费用有统一上界。这个常数只需要段间的距离下界。无一段达标的组用均衡测度逐点至多一，得第一行。

由 (4)，$T^\nu/\log(2+T)$ 比 $\log D_R/\log L$ 大无界倍，故第一行是 $L$ 的任意固定负幂小阶。对第二行用
$$
          \frac{D_R}{H_{s-k}}
          \le \frac C L (128 C_m P_0)^{b+1} P_0^{(b+1)k},
   \qquad
     (b+1)\log(128 C_m P_0)=o(T^\nu).
$$
于是含 $q^{k/2}$ 的几何级数有统一上界，前因子为 $L^{-1+o(1)}$。含 $e^{-(\log L)^2/2}$ 的各项因 $s\log P_0\lesssim\log L$ 及 $b\lesssim(\log L)^{\nu/2}$ 同样够小。这证明 (2)。

所付出的条件 (1) 仍把 $D_R$ 的增长与磁窗及荷二的收敛速度联系起来。若 W 及临界正源延拓界同时成立，上面的证明只排除了满足 (1) 的分支，尚未排除 $\log(2+D_{2^l})/[(\log l)\mathcal T_l^\omega]\to\infty$。

## 普通二点和有统一下增长时

另假定 $X_u/X_s\le C_0(u/s)^\rho$ 对某个 $\rho>0$ 和所有 $1\le u\le s$ 成立。这包括[没有纯接触子列的情形](../spectrum/rank.md)。可以完全删去荷二速度，且在试验指数处给出固定的门槛。置
$$
          Z_l=\min\left\{\log l,\
                   -\log\max_{l^{1/5}\le j\le l}\Delta_{2^j}\right\}.
$$
取[增长次数试验](rate.md)对应于当前 $\rho$ 和固定比较常数的 $\nu>0$。存在固定 $\epsilon_0>0$，若
$$
       \liminf_{l\to\infty}
           \frac{\log(2+D_{2^l})}{Z_l^\nu\log l}<\epsilon_0 ,        \tag{8}
$$
则同样有 (2)。

事实上这里由[远端传递 (2)](../../large-charge/outerleg.md)，有 $g(2^i)\asymp A_{2^i}$、$\log g(2^i)=(-3i/2+o(i))\log 2$，相邻轴值之比有固定双边界。因此任意 $[J,4J)$ 中，满足 $g(2^{i+1})\le2^{-13/10}g(2^i)$ 的指标至少占固定正比例。只用这些指标作试验，(1) 所用的轴纪录限制不再需要。

在 (8) 给出的列上取 $b_l=4\epsilon_0 Z_l^\nu$。若有小 $D$ 子列仍先按上文处理。由 (8) 可保证 $\log d_l\le (b_l/3)\log l$，故同一历史最小值的选择给出 $\sqrt l/2\le L\le 2l$ 及 (3)。取 $T=T_L$，则 $T\ge c_1 Z_l$，$c_1$ 是绝对常数。令 $m=\lfloor T^{1/100}\rfloor$，将 $C_m$ 直接换为 $4$，$P_0=4096\cdot4$ 固定。

在每个指标段 $[J,4J)$ 内，分成长度 $m^{24}$ 的整块和一个余段。每个整块内贪心抽取 $m$ 个下降指标组成一组，要求间距至少 $\lceil 2m^{20}\rceil$，每次组成一组后只删去组内这些指标。无法再组成一组时，剩下的下降指标至多 $O(m^{21})$ 个，否则按间距排除邻域即可取满。因而成组的下降指标至少 $cJ$ 个。这些组只须使用[限制倍率版本 (2)](rate.md#参数与结论)，无需中间分隔。均匀抽一组，若成功总数不足 $c\xi J/2$，则至少半数的组成功不足 $\xi m$。共同截断到该段的最大半径的八次方后，(6) 仍成立。相应地，取 $V_j=c D_R J_j(J_j/L)^b$，因为每个成功指标的占量已经至少按本段的最小 $D$ 付费。末段上足够多的下降指标也给出所需的泡图比较。

用 (7) 原样求和。现在 $s\ge c_2\log L$，$b_l\le 4\epsilon_0 c_1^{-\nu} T^\nu$，且 $\log D_R\le C\epsilon_0 T^\nu\log L$。取 $\epsilon_0$ 充分小，使第一行的衰减指数超过 $\log D_R+2\log L$，且 $(b_l+1)\log P_0\le c T^\nu/4$，其中 $c$ 来自 (6)。第二行的和仍为 $L^{-1+o(1)}$。这证明 (8) 的推论。

特别地，若 $D_{2^l}\le\exp(C(\log l)^{1+\tau})$ 对所有大 $l$ 成立，$0<\tau<\nu$，在这一统一增长分支若始终得不到 (2)，则必有
$$
             \max_{l^{1/5}\le j\le l}\Delta_{2^j}
                 \ge\exp\{-C'(\log l)^{\tau/\nu}\}
              \qquad\text{对所有充分大的 }l .
$$
这是 (8) 的逆否命题。它仍允许磁窗亏损趋于零，尚无直接矛盾。

## 每段只在稀疏的半径上检验

下面这个变体只在被选半径上要求磁窗精度，不要求 $Y$ 的速度，也不要求所有普通半径合格。对某些固定 $\kappa,\rho,C_0>0$，称二进指标 $i$ 合格，若 $r=2^i$ 满足
$$
     g(r)\ge\kappa A_r,\qquad
     X_s/X_r\le C_0(s/r)^\rho\quad(1\le s\le r),\qquad
                       g(2r)\le2^{-13/10}g(r).
$$
固定 $0<\delta\le1,\ c_0>0$。设沿一列 $l\to\infty$，有 $T(l)\to\infty$，$T(l)\le\log l$，且对每个整数 $l^{1/5}\le J\le l/4$ 有
$$
       \#\{i\in[J,4J):\ i\text{ 合格},\
                \Delta_{2^i}\le e^{-T(l)}\}\ge c_0 J^\delta .       \tag{9}
$$
若在这列上
$$
                   \log(2+D_{2^l})\le\epsilon_0 T(l)^\nu\log l
$$
且 $\epsilon_0>0$ 固定充分小，$\nu$ 取这些参数的试验指数，则可取得 (2) 的同一对转折条件，容量及平方泡图的两项上界改为 $L^{-\delta+o(1)}$。特别地仍给正源修正。

证明沿用 (8) 的选择法，以 $T(l)$ 代替 $Z_l$。取 $T=\min(\log L,T(l))\gtrsim T(l)$，$m=\lfloor T^{1/100}\rfloor$，$\ell=\lceil 2\exp(m^{25})\rceil$。直接在整个 $[J,4J)$ 上将 (9) 中的指标按间距 $\ell$ 贪心组成各有 $m$ 个半径的组。余下至多 $O(m\ell)=J^{o(1)}$ 个，因而成组者至少 $(c_0/2)J^\delta$ 个。每一组用[无上限的分隔试验](split.md)。查看该证明，只有一层时的 $E_1$ 使用磁窗亏损，且只在那一层的半径上使用。所有中间壳只用于一次和二次访问，不要求四点精度。[增长次数试验](rate.md)中的 (4) 用换根，后续计数及截断亦未再用磁窗速率。因此以这 $m$ 个半径上的精度定义 $T$ 即可。

同样在成组者中均匀抽一组，得到 (6)，此时 $V_j=cD_R J_j^\delta(J_j/L)^b$。末段的泡图比较只需在所选指标相应的一范数壳 $2^{i-1}<|x|_1\le 2^i$ 用 $G(x)\ge g(2^i)$。在 (7) 第二行将 $L^{-1}$ 换成 $L^{-\delta}$、$b+1$ 换成 $b+\delta$ 即得结论。

例如在普通二点和有统一下增长的分支，若 $D_{2^l}\le\exp(C(\log l)^{1+\tau})$，$0<\tau<\nu$，而同一转折列的小代价修正始终不成立，则对每个固定 $0<\delta<1$，每个充分大的 $l$ 都有一整段 $[J,4J)$，$l^{1/5}\le J\le l/4$，其中除少于 $J^\delta$ 个例外外，**所有下降指标**都有
$$
               \Delta_{2^i}>\exp[-C'(\log l)^{\tau/\nu}] .
$$
这是取 $T(l)=C'(\log l)^{\tau/\nu}$，$C'$ 足够大，应用 (9) 的逆否命题。这里下降只要求 $g(2r)\le2^{-13/10}g(r)$，在统一增长时它们在该段占固定正比例。这比只找到一个大亏损尺度的结论多了整段的信息。
