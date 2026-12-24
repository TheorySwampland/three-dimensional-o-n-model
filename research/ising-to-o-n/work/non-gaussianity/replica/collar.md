# 跨盒桥的未闭端与任意内尺度的普通窗单位

**研究推导，待复核。** 在三维最近邻零场铁磁单位球面上固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。先送热力学极限。记 $z=s^1+\mathrm i s^2$，$C$ 为[有号平面标签矩](../../large-charge/labelexchange.md)，$V(x,y)=C(x-y)$，$g_d=V(0,de_1)$，$b_d^2=C(2\cdot0-2\cdot de_1)$。记
$$
     X_d=\sum_{y\in Q_d}V(0,y),\quad a_d=X_d/d^3,\quad
     B_d=\max_{1\le l\le d}(l/d)^\rho b_l,\quad
     \beta_d=B_d/a_d,\qquad 3/2<\rho<3 .
$$
本页 $\beta_d$ 只是比值。取 $d\le r\ll L\le R$，只要求外端 $R$ 是宽二荷纪录 $B_R\lesssim b_R$。特别地，$a_R\asymp g_R$。所有估计不要求 W。

## 未闭端

取[跨盒桥](../slow/entry.md#结论)的两枚非负光滑体积窗 $w,v$，支撑分别在 $x_1<-2R$ 和 $x_1>2R$ 的固定倍数 $R$ 盒内，高度至多 $C/(R^3\sqrt{a_R})$，各阶格差分另付相应的 $R$ 负幂，$V(w,v)\gtrsim1$。固定母窗时只需固定的有限阶。记 $\mathbb P$ 为 $w\to v$ 的普通桥概率，保留实际停留时间。$\tau$ 是首次入 $x_1\ge-L$ 以前的任意停止规则，允许取该次入步和此前各次停留内部，不读真实终点。记 $q$ 为当前平方半径，$u$ 为活动点，$U=V_q(u,v)$。对净荷 $-1$ 的磁多项式 $P$ 记
$$
          \Lambda_\tau(P)=\frac{\langle z_u P\rangle_q}{U},
                   \qquad
          \widetilde C_\tau(A)=\Lambda_\tau(A\bar z_v)
                         \quad(A\text{ 中性}).
$$
零分母没有桥质量，期望含停止发生的指示。$P,A$ 中每枚腿在余图都用实际半径。$P$ 的支撑在 $x_1=-\lfloor L/2\rfloor$ 右侧，令 $\Theta$ 表该面反射共轭，则
$$
           \boxed{\qquad \mathbb E_{\mathbb P}|\Lambda_\tau(P)|
                                           \lesssim\|P\|_\Theta .\qquad}       \tag{1}
$$
确实以左侧读数的相位作已知历史权。按[每个未闭端留一枚磁腿](../driven/prefix.md#未闭合端的反射范数)，旧桥概率中的 $U$ 消去，活动腿和已读前缀都在左侧，其反射范数平方至多一条 $w$ 到镜像 $w$ 的普通桥质量。原证明对停止截断的拼接只使用还没闭合的这枚腿，未动侧另放任意多项式的等式由两侧给定镜面自旋独立即得。$w$ 本身的方差有界，除以 $V(w,v)$ 即得 (1)。在有限周期图可用双镜面，先截断步数及停留时间网格，再按[首入带的末图预测](../slow/entry.md#末图的条件期望)取限。

## 不在内尺度要求纪录

记 $I_x=\delta_x/\sqrt{a_d}$。内体积窗为在某个边长 $C d$ 盒上的非负实窗，高度至多 $C/(d^3\sqrt{a_d})$。外体积窗用 $R$ 替代 $d$。允许在一个固定次数的表上放任意固定个数的此类窗，普通真腿 $I_x$，以及二次标记 $z_x^2/B_d$ 或其共轭。这里 $z_x$ 是原始点腿。要求普通真腿与二次标记的所有位置互距至少 $\delta d$，外窗支撑与内窗、内真点的距离在 $[\delta R, C R]$ 内，$\delta>0$ 固定。允许内窗经过任何真点。则
$$
                    0\le C(P)\lesssim_{\delta,\deg P}1.             \tag{2}
$$
相同绝对值上界适用于对所有窗取绝对值后满足高度要求的有号输入。还允许若干对 $z_x^2\bar z_y^2/(B_da_d)$，其中 $x,y$ 与其余真点仍相隔 $\delta d$。若 $B_d\le a_d$，直接给两处各付 $B_d$。若 $B_d>a_d$，把全部二次标记也按普通腿抽取。异号真点配对的距离至少 $\delta d$，所以同样成立。

证明用**体积窗作辅助偶极**，在应用到余图时也将使用同样的递推。先给出需要的普通配对和单个双荷上界。写 $x=0$ 为双荷中心，$H(p,q)=C(2\cdot0-p-q)$。由[普通轴值与盒和](../../large-charge/tensorhardy.md#轴值和与盒内和)
$$
      a_l\lesssim (d/l)a_d\quad (l\ge d),\qquad
      g(\lfloor d/C\rfloor)\lesssim_C a_d .
$$
各普通配对的上界由行和及 Cauchy 给出。对任意内窗 $F$ 有 $V(0,F)\lesssim\sqrt{a_d}$。设 $P,Q$ 各为内窗、外窗或离中心至少 $\delta d$ 的普通真腿，真腿已用 $I$ 定标。则
$$
                           H(P,Q)\lesssim B_d .                     \tag{3}
$$
若二者都是同一点真腿，用 $C(2\cdot0-2y)\lesssim \min(B_d^2,a_d^2)$。两个不同真点按 (2) 的距离条件使用[分离多点 (1)](../twoplane/envelope.md#分离多点)。两枚内窗离中心都在固定倍数 $d$ 内时，用[盒一访 (2)](../twoplane/average.md#结论)。若都是远处内窗，或都是外窗，可用分离多点，一旦两枚普通腿更近，对相距 $l$ 的两位置按 $g(\lfloor l/4\rfloor)$ 付费，分别用 $X_d$ 或 $X_R$ 求和。真腿与远内窗也同样处理。一枚外窗和一枚远内窗或真腿直接按分离多点各付普通权。

若一枚内窗 $F$ 在距中心 $C d$ 内，有更细的单腿界，$y$ 此处为原始点腿，
$$
            H(y,F)\lesssim\sqrt{a_d}\,B_{\min(d,1\vee |y|_\infty)} .
                                                                    \tag{4}
$$
先设 $|y|\le C' d$。这是[单窗 (3)](../offdiagonal/window.md#把窗当作单腿)的证明，其中未定标的求和界为 $C X_d B_{1\vee|y|_\infty}$，只用[远腿平均 (1)](../twoplane/average.md#结论)和轴值和比较，取 $a_d$ 定标便无需纪录。若 $y$ 更远，按[首次倍增 (5)](../twoplane/envelope.md#分离多点)在尺度 $d$ 取 $t\ll d$，记 $A=g_t,\ g_*=g(\lfloor d/4\rfloor)$，有 $B_t\sqrt{g_*/A}\lesssim B_d$。经轴点 $p=te_1$ 的三角式及[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)
$$
       H(y,F)\lesssim \frac{g_*}A H(p,F)
             +\frac{\sqrt{a_d}}A H(p,y)
           \lesssim\sqrt{a_d} B_t\left(\frac{g_*}A+\sqrt{\frac{g_*}A}\right).
$$
有界小 $d$ 直接按普通腿计。对 $y$ 在远内窗内求和即处理一近一远两个内窗。若 $v$ 是外窗，用[外端纪录的远点式 (3)](../twoplane/regular.md#结论)得到
$$
 \begin{aligned}
        H(y,v)&\lesssim\sqrt{a_R}\,B_{1\vee|y|}
                                          && (|y|\le C d),\\
        H(F,v)&\lesssim B_d\sqrt{a_R/a_d}.
 \end{aligned}                                                       \tag{5}
$$
第二式用 $B_l\lesssim (d/l)^\rho B_d$ 和 $\rho<3$ 求和。这也完成 (3)。

## 一枚双荷与本地普通窗的反射

设 $\vartheta$ 为离原点 $d$ 的任一坐标整面反射，$F$ 是支在 $Q_{d/16}$ 的内窗。证明
$$
           \|z_0^2\bar z_F\|_\vartheta^2\lesssim B_d^2 .            \tag{6}
$$
把窗的符号反过来比较容易。写 $y=\vartheta0,\ F'=\vartheta F$，$G=V(0,y)$，$K=C(2\cdot0-2y)$，$A_0=V(F,F')$。反射 Cauchy 给 $V(0,F')^2\le G A_0$ 及
$$
    H(y,F')^2
       \le K\, C(0+F-y-F')\lesssim K G A_0 .
$$
第二步为普通配对，镜侧同理。由[六腿式 (2)](../../large-charge/labelexchange.md#三角不等式)，
$$
    G C(2\cdot0-2y+F-F')
                \lesssim K G A_0,\qquad
                     \|z_0^2 z_F\|_\vartheta^2\lesssim B_d^2.
                                                                    \tag{7}
$$
这里 $A_0\lesssim1$。只在同一面上用 $G$ 作分母，故未比较 $g_{2d}$ 与 $a_d$。(7) 也允许窗半径放大到 $d/2$。

对 (6) 先取正大窗 $F_d=\mathbf1_{Q_{\lfloor d/16\rfloor}}/(d^3\sqrt{a_d})$，其它窗按正性控制。写 $P=z_0^2\bar z_{F_d}$，令
$$
             A_d=\|P\|_\vartheta^2/B_d^2 .
$$
由立方对称可固定向前的第一轴镜面。把 $P$ 整体平移 $h$，$|h|_\infty\le\lambda d$，$\lambda<1/20$。与原镜词相乘取期望，和未移时之差至多
$$
           C\lambda \|P\|_{\vartheta_{\lfloor d/2\rfloor}}^2
               \lesssim\lambda B_d^2(1+A_{\lfloor d/2\rfloor}) .   \tag{8}
$$
第一步是[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，在两端都留出约 $d/2$ 的反射距离后还有正比 $d$ 的传播。第二步将窗按半径 $\lfloor d/2\rfloor/16$ 内外拆开。内部受相应小尺度的大窗控制，因 $X_{\lfloor d/2\rfloor}\le X_d$，外部与原点相隔固定比例 $d$，其反射平方直接用分离多点。另有 $B_{\lfloor d/2\rfloor}\lesssim B_d$。

现看平均后的读数。可等价地让两组各自在半径 $\lambda d/2$ 的小盒内独立平移，再用平移不变性及 (8)。将两侧的窗交换符号后，读数由 (7) 在两组之间的中间整面作反射 Cauchy 控制，至多 $C B_d^2$。交换前后的差按[有序二访 (3)](../../large-charge/orderhit.md#单链的次序恒等式)及[实际时间切口](../traceaxis/active.md#普通链的绝对时间)，绝对值至多
$$
           C\int T_x T_{y'}\,d\mu_{G_1,G_2},
$$
其中 $x,y'$ 是移动后的两个中心，$G_1,G_2$ 为罩住所有移动窗的正体积大窗。两外端直接相配的部分相消。对两中心平均后，上界为
$$
           C_\lambda d^{-6}\int T_{Q_{4d}}^2\,d\mu_{G_1,G_2}
                          \lesssim_\lambda B_d^2 .
$$
最后用[原图弱腿时间矩 (1)](../twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)，该式使用 $d^3B_d$，无需纪录。窗口所在盒放大固定倍数时 $B_{4d}\lesssim B_d$。合并 (8) 得 $A_d\le C_\lambda+C\lambda A_{\lfloor d/2\rfloor}$。取 $C\lambda<1/2$，有界小 $d$ 直接估计，即得 (6)。

## 用小体积窗替换点偶极

回到 (2)，设真点互距至少 $\delta d$。每个双荷中心 $x_i$ 取半径 $\kappa d$ 的小窗 $Y_i$，按内窗单位，窗在其中一个固定比例内盒有正底，内盒可取指向任一给定八分体的半盒，含 $x_i$。先令 $\kappa\ll\delta$，$d$ 足够大。则
$$
   V(I_{x_i},Y_i)\gtrsim X_{\lfloor\kappa d\rfloor}/X_d\gtrsim\kappa^2 .
$$
第二步用[滑动红外的盒和比较](../../large-charge/tensorhardy.md#轴值和与盒内和)。不同中心时，按真腿、窗腿分类，三种二点分别至多为 $C_\delta,\ C_\delta\kappa^3,\ C_\delta\kappa^6$。将每个小窗先除以自己的偶极值，给 $I_{x_i}$ 和新窗分别赋权 $\kappa^{-1/2},\kappa^{1/2}$。每个跨中心配对至多为 $C_\delta\kappa$ 乘权的积。因此按[多个辅助偶极的分母 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)，取 $\kappa$ 依标签数和 $\delta$ 充分小，任一子表的辅助偶极期望都有固定正下界，两种朝向均可。

其余用[逐腿权递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)中**无孤腿改进**的版本。原始双荷付 $B_d$，普通真腿或普通窗付一。只有一个双荷时按组抽取，正是 (3)。当两个相反双荷各带本中心辅助窗时，需要的特殊表为
$$
               C(2x_i-2x_j+Y_j-Y_i)\lesssim_\delta B_d^2.
$$
沿分离坐标各在距离 $c_\delta d$ 的近面取反射范数，(6) 及中间平移收缩给出此项。故两个已有辅助窗的双荷可按原证明冻结各一对再换一枚腿。一般情形在第二张表中给选定正双荷和每个负双荷各配一组本地偶极，冻结所有共同中心的一枚真腿，从第一份表中选定正双荷的另一枚腿交换。第一份的双荷数严格减少，第二份至多两个双荷且各有本地辅助窗，新增普通腿已经各自有界。这里的普通真腿若来自拆开一枚双荷，改用原始点单位时付 $\sqrt{a_d}$，第二表中各未拆偶极也带同样因子，由分母消去。等价地全程以 $I_{x_i}$ 为真腿，双荷付 $\beta_d$，每次交换后两份的指定双荷总数保持不变。窗可以作为单腿交换，见[窗也可作一枚标签](../offdiagonal/window.md#把窗当作单腿)。这证明 (2)。
