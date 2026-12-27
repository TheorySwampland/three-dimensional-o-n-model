# 三臂实际质量下的真二荷上界

**研究推导，待复核。** 用[纯弱远幂](absolute.md#纯弱远幂)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点原温度周期热力学极限、W、$r\ll s$ 两宽纪录以及内核向外正则半径。取[标准光滑轴盒](../duplicate/farword.md#结论)的外窗 $w_s$。以下把[双臂的分格论证](../../xy-cft/endpoint/two.md#一端替换)推进到三条接入臂，允许真实三臂质量比二臂质量的平方还小。

## 结论

写 $g=g_r,\ b=b_r,\ d=b/g,\ S_i=z_i/\sqrt g$，令
$$
    Z=S(W)=\frac{\sqrt g\,z_{w_s}}{G(0,w_s)},\qquad
           \mu_j=\pi[Z^j\bar S(u_0)^j]/j!,\qquad
             t=\mu_2,\quad \lambda=\mu_3 ,
$$
$u_0$ 是内尺度 $Q_{r/4}$ 的均匀概率。记 $C$ 为用 $Z,S_i$ 的标签矩。$W$ 表一枚 $Z$，点名表示一枚 $S_i$，负号为复共轭，同址异号也不约去。$K(i,j)=C(i-j)=G(i,j)/g$。则在每个固定倍数的内盒中，
$$
            \boxed{\qquad
       C(3W-2y-h)\lesssim d\,\lambda
                       \qquad(y,h\text{ 任意，允许重合}).
             \qquad}                                               \tag{1}
$$
更一般地，令 $\Pi$ 为三条 $W$ 去往三枚内腿 $-u,-v,-h$ 的[非负磁桥表](../traceaxis/active.md#普通链的绝对时间)，端点包含上述全部实权，所有允许配法求和，故总质量是 $C(3W-u-v-h)$。设 $u,v,h$ 在内盒内两两分离，距离至少为 $c r$。取与它们均有 $c r$ 间隙的固定内盒 $E$， $T_E$ 为通往 $v$ 的那条臂在 $E$ 的实际时间。对任意固定 $p\ge0$，
$$
          \boxed{\qquad
       \limsup_{\rm vol}\int (T_E/(r^3 b))^p\,d\Pi
                                     \lesssim_p \lambda .
                        \qquad}                                    \tag{2}
$$
不需 $\lambda/t^2$ 有正底。关于路径的式子先在有限周期图读，再取体积上极限；不含路径的各个量均指先取后的 $\pi$。

## 保留一个可能很大的比值

在固定大内盒 $\Omega$ 取均匀概率窗 $w$。在比它大固定倍数的盒上可用
$$
 \begin{gathered}
        C(W-i)\sim1,\quad
        C(2W-i-j)\lesssim t,\quad C(2W-2i)\lesssim t d,\\
                  C(3W-i-j-k)\lesssim\lambda .
 \end{gathered}                                                     \tag{3}
$$
二阶用[两团上界](../onset/pin.md#结论)和 $t\asymp d_s/d_r$，互离 $r$ 级的 $i,j$ 还有 $C(2W-i-j)\gtrsim t$，取外窗中两点互离 $s$ 级的部分即可。三阶用[任意分量的弱远幂 (1)](absolute.md#纯弱远幂)所保证的相对点界。记
$$
                    M=\max\left(1,\max_{y\in\Omega}
                             \frac{C(3W-2y-w)}{\lambda d}\right).
$$
若 $y\in\Omega$ 且 $h$ 在任一指定扩大盒，先与 $3W-3w$ 冻结共同正腿，指定两枚 $-y$ 一起作[共同交换](../../xy-cft/endpoint/groups.md#共同交换)。由相对全普通表，
$$
       C(3W-2y-h)\lesssim M\lambda d .
                                                                    \tag{4}
$$
若 $M\to\infty$，还在 $\Omega$ 的全部 $y$ 及任意一份固定有界密度内概率窗 $H$ 上有
$$
                     C(3W-2y-H)\gtrsim_H M\lambda d.                \tag{5}
$$
事实上按[单处上界的共同平移 (5)](../duplicate/lineage.md#外窗平移使单处上界可按平均检验)，从最大点移动 $O(r)$，余下负窗支撑略扩大，误差为 $o(\lambda d)$。那里的尾界只用 (3) 的二荷上界和 $\lambda$ 的幂下界，故对全部分量成立。若余下窗为 $H'$，将此表和 $3W-3H$ 冻结共同正腿，指定两枚 $-y$ 交换到第二表。第二表原质量可与 $\lambda$ 比，第一表换回后受 $C\lambda$ 上控，得到 (5)。

## 双荷标记的逐腿费用

给定最小距离 $1\le l\le r$，写
$$
          R=(r/l)^\rho,\qquad V=dR,\qquad 3/2<\rho<2 .
$$
以下 $\lesssim_m$ 允许依赖标记数 $m$，但 $R$ 的附加幂数须独立于 $m$。内点均限制在固定扩大盒。令平衡表有 $m$ 个互距至少 $l$ 的双荷中心，负心集 $I$，正心集 $J$，并有 $p$ 枚普通点，互距及到各心的距离均至少 $l$，另有 $k=0,1,2$ 枚 $W$。则
$$
         C\left(kW-2I+2J+P-Q\right)
              \lesssim_{m,p} \mu_k V^m R^{p+8} ,
                   \qquad |P|+|Q|=p,                              \tag{6}
$$
$\mu_0=1,\ \mu_1\sim1$。$2I$ 表每个位置各两枚。$k=0,1$ 时可把 $p+8$ 换成 $p$。确实未定标的双荷付 $b(r/l)^\rho$，普通点付 $C\sqrt{gR}$，一枚远窗只付常数，用[分离逐腿界](../twoplane/envelope.md#分离多点)及[一根真实远腿](../arrival/remote.md#任意固定数目的同号远腿)的 (2)。此处只用逐点估计，与[双臂占时中的用法](../overlap/limb.md#双荷和内窗)相同，不使用二荷可积。

给出 $k=2$ 的证明及后续三臂所需的分母。对有界的 $l$，直接同真空抽出两枚 $W$，其伙伴用 (3)，余项普通配对每边至多 $C/g\lesssim V$，因为 $b r^\rho\gtrsim1$。$V\lesssim R$，故足够。以下取 $l$ 充分大。若 $I$ 为空，同真空抽出两枚 $W$，伙伴都是普通点，余表用 $k=0$ 的估计即可。否则取 $a\in I$，$n=|I|$。对每个 $i\in I\setminus\{a\}$ 取 $p_i=i+\lfloor l/L\rfloor e_1$，$L$ 是依赖 $m,p$ 的充分大常数。设
$$
     D=g_{\lfloor l/L\rfloor}/g,\qquad
               B=W-a+\sum_{i\in I\setminus\{a\}}(p_i-i).
$$
则 $1\lesssim D\lesssim_{m,p} R$，且
$$
      C(B)\gtrsim_{m,p}D^{n-1},\qquad
      C(B+W-h)\gtrsim_{m,p}t D^{n-1}                               \tag{7}
$$
在 $h$ 与 $I$ 各点均分离至少 $c r$ 时成立。首项还允许把 $a$ 换成 $h$。

首项正是[局部偶极分母](../../xy-cft/endpoint/two.md#保留两种读数的标记估计)的证明，$W$ 的行可比一。为证第二项，在已有 $q$ 枚短偶极的表 $E'$ 上冻结 $W-h+E'$，对 $W,-a,p_i,-i$ 作四标签三角。主项是
$$
        C(2W-h-a+E')\,C(W-h+E'+p_i-i)
                           \gtrsim t D^{2q+1}
$$
由归纳和第一项。交叉项是
$$
        C(2W-h-i+E')\,C(W-h-a+E'+p_i)
                           \lesssim t D^{2q+1}/L .
$$
前者抽两枚 $W$ 用 (3)，后者逐对抽取，因为 $p_i$ 必与其它中心的一枚普通负腿相接，付 $O(D/L)$。该比较用[向内的轴尺度下界](../../continuity/prediction.md#逐点的尺度比较)。取 $L$ 足够大，约去背景质量的上界 $C D^q$，完成 (7)。

在 (6) 左边及 $B$ 中冻结 $W$ 和 $I$ 中每处的一枚负腿，交换另一枚 $W$。若换回一枚 $p_i$ 或同时移走一枚普通负腿，第一表只余一枚 $W$，仍有 $m$ 个双荷，普通腿数至多 $p+1$，用已证 $k=1$ 界。第二表的全部负腿互异，抽两枚 $W$ 后至多 $C t D^{n-1}$。若移走某一处 $i\in I$ 的另一枚负腿，第一表少一个双荷，多一枚普通腿，第二表则为
$$
              C(2W-2i+E'')\lesssim_{m,p} t V D^{n-1} R .          \tag{8}
$$
$E''$ 有 $n-1$ 对普通腿，只有 $i$ 以外的各心作为负腿，正腿是原辅助点。确实和 $W-i$ 冻结共同背景，交换另一枚 $W$，若移走 $-i$，一项只须 (3) 的 $C(2W-2i)$，另一项普通配对。若移走某枚 $-j$，一项用 $C(2W-i-j)\lesssim t$，另一项先抽 $-2i$ 的两名伙伴。含 $W$ 时付 $C V$，不含时付 $C D V$，余下逐对抽取。这里伙伴到 $i$ 的距离可能只有 $\lfloor l/L\rfloor$，双荷直接用该处的[远近上界](../twoplane/regular.md#结论)和[逐腿上界](../twoplane/envelope.md#分离多点)，$L$ 的固定幂吸入常数。全部普通配对至多 $C D$。由此得 (8)。除去 (7) 首项即得 (6)。

## 三条远臂的奇数次标记

在 $\Omega$ 中取互距至少 $l$ 的奇数 $m=2n-1$ 个双荷，$|I|=n,\ |J|=n-1$。设 $u,v,h$ 与各双荷及彼此均隔开至少 $c r$。断言
$$
   C(3W-2I+2J-u+v-h)\lesssim_{m,c} M\lambda V^m R^{24}.
                                                                    \tag{9}
$$
有界 $l$ 由 (3) 抽三枚 $W$，如 (6) 的证明。其余情形用上节的 $B+W-h$，冻结共同的 $2W-h$ 和每个 $i\in I$ 的一枚负腿，交换第三枚 $W$。

* 换回辅助点 $p_i$ 或移走 $-u$，第一表只含两枚 $W$，由 (6) 至多 $C t V^m R^{12}$。第二表抽三枚 $W$ 后用 (3)，至多 $C\lambda D^{n-1}$。
* 移走 $i\in I$ 的另一枚负腿，第一表至多 $C t V^{m-1}R^{12}$。第二表是 $C(3W-h-2i+E'')$。以 $2W-h-i$ 为共同背景，质量有下界 $c' t$，交换多出的 $W$。若移走 $-i$，一项用 (4)，另一项抽两枚 $W$ 后普通配对，至多 $C t D^{n-1}$。若移走其它 $-j$，一项至多 $C\lambda$，另一项是 (8) 中另带 $-h$、去掉 $-j$ 的表。仍有一枚真二荷，且多出的 $h$ 到短偶极的距离有正底，故与 (8) 完全同估。具体地仍以 $W-i$ 为共同背景交换，除 $-i$ 以外的所有负端包括 $h$ 均只用 (3) 及抽 $-2i$ 的两名伙伴。因此第二表至多 $C M\lambda V D^{n-1} R$。

两项各除以 (7) 后式即得 (9)，所取 $24$ 只为统一宽松上界。

现在对 $\Pi$ 中通往 $v$ 的臂按时间次序切开 $m$ 处，首尾为负双荷，正负交替，$v$ 翻为正腿。按[实际时间切口](../tensor/cut.md#原格点恒等式)，分离位置的时间积由 (9) 的各次序之和乘 $C_m g^m$ 上控，因切出的每个双荷在 (9) 中多带 $1/g$。这既可在点位固定后积分，也可对 $u,v,h$ 作任意正平均。取 $m$ 充分大使 $\gamma=m(3-\rho)-3-24\rho>0$，按[双臂分格](../overlap/limb.md#分格)对通往 $v$ 的臂有
$$
      \limsup_{\rm vol}\int (T_E/(r^3 b))^m\,d\Pi
                                    \lesssim_{m,c} M\lambda .       \tag{10}
$$
具体地，对边长 $q$ 的分格，在每个父胞中取分离距 $q/L_1$ 后，(9) 对所有父胞共支付 $C_{m,L_1} M\lambda (r^3 b)^m (q/r)^\gamma$。不分离项至多为子胞同类矩之和乘 $(54m^2)^m$。底层由 $T_i\le1$、总质量 $O(\lambda)$ 支付，取 $L_1^\gamma>2(54m^2)^m$ 即可。这一步仅给带有 $M$ 的界。

## 付款给第三臂的终点

固定 $u,v,h$ 于三座互相远离的 $r$ 级小盒中。$v$ 在 $\Omega$ 内部，取 $y$ 在 $\Omega$ 中离 $v$ 约 $\eta r$ 的小盒，$\eta>0$ 充分小。则 $K(v,y)\gtrsim1/\eta$，其它各近端间的磁核均有一致上界，独立于 $\eta$。设
$$
   D_0=2W-h-y,\quad K_y=C(3W-2y-h),\quad
   F=C(D_0+v-u),\quad J=C(3W-2y-h+v-u)
$$
以及交换 $u,v$ 所得的 $F',J'$。有
$$
           C(D_0)\asymp t,\qquad
                \sqrt F-\sqrt{F'}\gtrsim\sqrt{t/\eta}.             \tag{11}
$$
在 $W-h$ 这个背景上用四标签三角。计算 $F$ 的主项为
$C(2W-h-u)C(W-h+v-y)\gtrsim t/\eta$，交叉项不超过 $C t$。计算 $F'$ 的两项均不超过 $C t$。单 $W$ 的各项在空背景上再用同一三角即可。这证明 (11)。

现在在 $D_0$ 上取 $W,v,-y,-u$ 及交换版的四标签三角，如[只含两臂的平方根差](../../xy-cft/endpoint/sphere.md#选取三条远近边)，得到
$$
         \eta^{-1} K_y\lesssim (J-J')_+ + C_\eta\lambda d .        \tag{12}
$$
确实乘 $\sqrt{C(D_0)}$ 的平方根差的主项至少 $c\sqrt{t K_y/\eta}$。误差平方是
$C(3W-h-y-u)C(2W-h-2y+v)$ 及交换项，前者的两因子分别至多 $C\lambda,C_\eta td$，交换项同样。第二因子用 (8) 的单对版本，近端按 $\eta r$ 比较。平方后除以 $t$ 即得，第一项的隐常数与 $\eta$ 无关。

在真实配对中，$v$ 接 $u$ 的部分在 $J,J'$ 中换号相消，接 $y$ 的部分在 $y$ 接回通往 $v$ 的臂。剩下 $v$ 接 $h$，把这两个标签同时翻号，仍是非负配对的一部分。因此
$$
       (J-J')_+\lesssim
             g^{-1}\limsup_{\rm vol}\int T_y\,d\Pi
                          +C(3W-2y-v-u+h).
$$
最后一项有界于 $C M\lambda d$，**常数与 $\eta$ 无关**。确实冻结 $2W-u-y$ 作共同背景，质量至少 $c t$，交换第三枚 $W$。若移走 $-y$，两项是 (4) 及 $C(2W-u-y-v+h)\lesssim t$，后者先抽两枚 $W$，余下 $h$ 离全部负端有固定正距。若移走 $-v$，两项是 $C(3W-u-y-v)\lesssim\lambda$ 及 $C(2W-2y-u+h)\lesssim t d$。$v,y$ 的近距离此时只出现在同号腿中。

若 $M\to\infty$，在 (12) 中令 $h$ 在所给小盒均匀，$y$ 在边长 $c'\eta r$ 的小盒 $E$ 均匀。由 (5)，左边平均至少为 $c M\lambda d/\eta$，$c$ 独立于 $\eta$。右边的时间项用 (10) 和总质量 $O(\lambda)$ 作 Hölder，至多 $C_\eta M^{1/m}\lambda d$。因此
$$
                 c M/\eta\ \le C M+C_\eta(1+M^{1/m}).
$$
先取 $\eta$ 充分小，再送 $M\to\infty$ 得到矛盾。所以 $M$ 有界，(4) 给出 (1)，由 (10) 与总质量插值得到 (2)。
