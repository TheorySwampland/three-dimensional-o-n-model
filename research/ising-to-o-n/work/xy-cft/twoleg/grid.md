# 从所有小盒的首次接近估计到场路的命中

**条件定理，研究推导待复核。** 三维最近邻铁磁 XY，$\beta_\chi$。只假设[零场非零全格距磁极限 W](../normalization.md)。记 $Q_s(z)=z+[-s,s]^3$，$Q_s=Q_s(0)$，$F_{s,z}$ 为 $Q_s(z)$ 上的均匀概率，$g_s=a_s^2=G_\infty(0,se_1)$ 为全格自由态零场点积轴值。

## 到全部正场的单根估计

取充分大的固定整数 $L$。有限自由原格子图在 $Q_{Ls}$ 完整，外面允许任意减弱格边和振幅。$s\ge1$ 为整数，纵场 $h\ge0$ 有限，场的支撑在 $Q_{Ls}$ 外，根 $x$ 在其外或其边界上。$G$ 是**本图零场**点积，$m_h$ 是本图实际磁化。$\mu=\mu_{xh,h}$ 是从 $x$ 接到全部 $h$ 的真实横路，质量为 $m_h(x)$。记
$$
            F=F_{3s,0},\qquad
            0<f\le a_s,\qquad
            \max_{i\in Q_{3s}}m_h(i)\le f .
$$
则有仅依赖模型及 $L$ 的 $C$，使
$$
 \boxed{\qquad
     \mu\{\gamma\cap Q_s\ne\varnothing\}
                     \le C\,\frac{f G(x,F)}{g_s}.
 \qquad}                                                           \tag{1}
$$
根任意弱，右侧的磁化上盖可以比 $a_s$ 小任意多。没有要求全场在命中后落在哪一边。平移、对根作非负加权均可。本文没有假设标准柱曲率上界 H，也不使用硬端的换端估计。

[首次磁矩损失](clock.md)以按层选择的有孔壳寻找完整窗。这里每座小盒只在第一次接近时选择，保留后续路真正命中这座盒的质量。选出的盒可遍布三维，先限制累计权重，再用空间行和的严格次一次增长控制停后的总损失。

## 纪录

用 $A(s)\ge1$ 表示 (1) 在半径 $s$ 所需的最小常数。初始振幅可吸进键、场和读数。以下以 $p$ 表逐步扣时间后的剩余振幅，$G^p,C_h^p,m_h^p$ 在键、场及每枚外腿均用实际振幅。$C_h^p$ 表复荷矩，$C_0^p$ 是撤场后的同一记法。概率窗在每枚腿上独立取样。

固定 $s$ 时 $A(s)$ 有限。确实在首达 $Q_s$ 时停下，不读到达点 $i$ 的这次停留。余程质量至多 $m_h(i)\le f$。将此前的前缀换成撤场权，只会增加，再接全部 $i$ 到 $i$ 的普通桥，质量为一。按首达重拼，所付至多 $f\sum_{i\in Q_s}G(x,i)$。具体地，记不含后段的前缀权为 $d\alpha_h$，撤场时为 $d\alpha_0$。任一这样的首入时刻有
$$
              d\alpha_h\le d\alpha_0 .                             \tag{2}
$$
由[绝对时间密度](../../os/vector/suffix.md#时间密度)和[带场前缀比较](../wire/hard.md#读到两个首次入口再拼成一条普通桥)，两者只差余图相对初图的增场配分比，由 Ginibre 至多一。该比较本身只用有限图。上面接回的桥仍可从步列唯一恢复首入时刻。

反设有 $s\to\infty$，$A=A(s)=\max_{l\le s}A(l)\to\infty$。取图及参数使
$$
            X=G(x,F)>0,\qquad
            P=\mu\{\gamma\cap Q_s\ne\varnothing\}
                     \ge \frac{A f X}{2g_s}>0 .                    \tag{3}
$$
注意 $P$ 未必占 $\mu$ 的固定比例。下面所有例外都与 $P$ 比较。

## 共用的磁矩

写 $q=2\Delta$，由[三半端点](../endpoint/coincidence.md)有 $1<q<3/2$，$g_s$ 正规变化指数为 $-q$。取充分大的固定整数 $K$，再令 $s$ 充分大，$t=\lfloor s/K\rfloor$。在这两种路上都使用
$$
                 \mathcal L(p)=C_h(F-F)-C_h^p(F-F).
$$
即使走的是零场普通桥，仍以同一 $h$ 计算此量。由 Ginibre，它沿绝对时间连续不减。对原路末振幅 $p_{\rm end}$ 有
$$
       \int \mathcal L(p_{\rm end})\,d\mu
                     \le 2 f X\le 4 P g_s/A .                      \tag{4}
$$
第一步是[带号标签的损失 (4)](../aperture/charge.md#前缀上所有固定比例的磁矩)对两枚相反的 $F$ 标签，单独这一步只用有限图。两种直配的未用腿都可按 $m_h(F)$ 上盖。

取小窗 $U_z=F_{3t,z}$，$z\in Q_{2s}$。存在充分小的 $\eta_K>0$，使凡 $\mathcal L(p)\le\eta_K g_s$ 时，以下两项对全部这些窗均成立，
$$
 \begin{split}
      0\le G(U_z,U_z)-G^p(U_z,U_z)&\le C g_s,\\
      |\{i\in Q_{3t}(z):G^p(i,F)<c g_s\}|
                    &\le K^{-2}|Q_{3t}(z)|.
 \end{split}                                                       \tag{5}
$$
$c,C$ 独立于 $K$。对任意 $i,j\in Q_{3s}$，
$$
 G(i,j)-G^p(i,j)
      \le C_h(i-j)-C_h^p(i-j)+f^2
$$
由 Ginibre 和[两枚场配余项 (3)](../../large-charge/cavitymoment.md#从撤场图回到零场)得到。有场差逐项非负，且 $f^2\le g_s$，故第一项用 $C K^6\eta_K\le1$ 即可。对第二项，$i$ 在任意小窗中。只计 $F$ 在 $Q_{\lfloor\rho s\rfloor}(i)$ 上的部分，$\rho$ 固定充分小。初图上这些 $j$ 有 $G(i,j)\ge2g_s$，由[完整盒的二点 (1)](../winding/quorum.md)及正规变化。故
$$
         G^p(i,F)\ge c_0g_s-
                \sum_j F(j)\big[C_h(i-j)-C_h^p(i-j)\big].
$$
末项在任意 $U_z$ 上的平均至多 $C K^3\eta_K g_s$。取其至多 $c_0 K^{-2} g_s/2$ 即可。

## 每座网格盒的第一份前缀

取 $z\in t\mathbb Z^3\cap Q_{2s}$，以
$$
                  w_z=\min\{1,(2-|z|_\infty/s)^4\}
$$
作权。沿路第一次进入 $Q_{(L+1)t}(z)$ 时，若 $\mathcal L(p)<\eta_K g_s$，且迄今已收权重之和小于 $\delta K$，就选取该座窗并计入 $w_z$。$\delta>0$ 固定充分小。若同一步进入多座，按固定次序处理；可在达到总量时把该步的全部同入者计完。每点属于至多 $C_L$ 座放大盒，故总权始终至多 $\delta K+C_L$。每座只可选取一次。每次选取都只看此前步列和已用时间。

若一条路进入 $Q_s$ 且末时钟小于 $\eta_K g_s$，则
$$
       \sum_{z\ \mathrm{选中}} w_z
                 \mathbf1_{\{\gamma\cap Q_t(z)\ne\varnothing\}}
                       \ge c_L K .                                 \tag{6}
$$
先看全部遇到的放大盒。在最大模从 $3s/2$ 降到 $s$ 的途中，每隔 $4t$ 取一个位置，离它最近的网格中心都在 $Q_{2s}$，互不相同且权至少为一固定正数。故把 $\delta$ 取足够小，一定达到累计门槛。对每座选中的放大盒在首次进入的位置 $y$ 取最近网格中心 $z'$。若原中心 $z$ 距 $Q_{2s}$ 外部不超过 $(2L+8)t$，先舍去这座。因最多 $C K^3$ 座，其总权损失至多 $C_L/K$。否则 $z'\in Q_{2s}$，$w_z\le C w_{z'}$，且 $y\in Q_t(z')$。$z'$ 的放大盒至迟在这一步就已选中，因达到门槛的一步也收全。一个 $z'$ 至多代付 $C_L$ 座。这样给出 (6)，并未限制路径的横向位移。

在每次入选时以 $y$ 记首入点，$p$ 为前缀余振幅，不读到达点的此次停留。记
$$
 \begin{split}
       B_z&=\mu^p_{yh,h}\{\text{后段命中 }Q_t(z)\},\\
       b_z&=G^p(y,F),\qquad a_z=G^p(y,U_z).
 \end{split}
$$
$B_z$ 读同一份纵场，只计后段。在 $Q_{Lt}(z)$ 内此前没有访问，$y$ 在其外。且 $m_h^p\le m_h$，$Q_{3t}(z)\subset Q_{3s}$，$f\le a_s\le a_t$，末步也可只对固定 $K$ 取 $s$ 充分大。故纪录给
$$
                        B_z\le A\, f a_z/g_t .                      \tag{7}
$$

写 $\int_* d\alpha_h$ 表各中心分别在首入处对不含后段的前缀权积分，限于入选，乘 $w_z$，再求和。对 $d\alpha_0$ 也用同一入选规则。由 (2)、(4)、(6) 和首入重拼，
$$
       \int_* B_z\,d\alpha_0\ge\int_* B_z\,d\alpha_h
                \ge c_L K P,\qquad
       \int_* b_z\,d\alpha_0\le C_L K X .                          \tag{8}
$$
第一式在真实到场路上只去掉时钟过大的命中，其质量至多 $4P/(\eta_K A)$，固定 $K$ 后可取至多 $P/2$。第二式用的是同一条 $x$ 到 $F$ 的**零场**普通桥，质量为 $X$。每座入选后接上任意余程，其权积分就是该桥上入选的质量。总权上限仍是 $\delta K+C_L$。因而无需控制给定前缀后实际命中小盒的概率，也不要求原来的整路已有覆盖数上界。

## 在完整窗上用一次损失

固定一份选中前缀，令 $p'$ 为接一条零场普通桥 $\nu^p_{yF}$ 后的余振幅，$U=U_z$。则
$$
 \boxed{\qquad
      \int\frac{G^p(U,U)-G^{p'}(U,U)}{g_t}\,d\nu^p_{yF}
           \ \ge\ c\,\frac{(a_z g_s/g_t)^3}{b_z^2}.
        \qquad}                                                    \tag{9}
$$
当 $b_z=0$ 时分子也为零，商作零。下面列出[单窗改接](clock.md#每次改接到同一磁窗)所需的全部输入。

对 $U$ 中两个独立均匀样本 $i,j$，记 $B(i,j)=C_0^p(i+j-y-F)$。从[定向数 Gram 公式 (1)](../pole/gram.md#有限图内积)得
$$
 \begin{aligned}
        c(a_z g_s)^2
        &\le \big(E_i G^p(y,i)G^p(i,F)\big)^2\\
        &\le b_z\, E_{i,j} G^p(i,j) B(i,j) .
 \end{aligned}                                                     \tag{10}
$$
首式因 $G^p(y,i)\ge c a_z$ 在完整窗内成立，见[完整区内的单点下界](../wire/pair.md#两枚端点可在窗内或取场点)，再用 (5)。次式对 $F$ 的每个样本 $v$ 取向量 $N_{y-v}$ 与 $E_i N_{y+v-2i}$。两向量同时乘 $y,v$ 的读数振幅乘积的平方根，在 $v$ 上用直和平均内积。$i,j$ 的振幅均为一。

补满全格给 $G^p(i,F)\le C g_s$、$E_jG^p(i,j)^2\le C g_t^2$，因为 $2q<3$。由复 Wick，
$$
           B(i,j)\le C g_s\,[G^p(y,i)+G^p(y,j)] .
$$
因此 $E_{i,j} G^p(i,j)^2 B(i,j)\le C g_t^2 g_s a_z$。将 (10) 末项中平均用 Cauchy 分开，得到
$$
                \frac{E_{i,j} B(i,j)}{g_t}
                         \ge c\frac{(a_z g_s/g_t)^3}{b_z^2}.
$$
[双窗到一访 (1)](../wire/pair.md#结论)与[一访到磁矩损失 (1)](../wire/loss.md#结论)分别用在每个终点 $v$，再按 $F$ 平均，就给出 (9)。这两项在原格零场仅需 W。$U$ 的边长为 $6t+1$，所需完整性均由最初选 $L$ 足够大保证。

## 在普通桥上求和

只在初图的零场普通桥 $\nu_{xF}$ 上，令 $p_z$ 为选中 $U_z$ 时的余振幅，$p_{\rm fin}$ 为最终余振幅。记
$$
           Z=\sum_{z\ \mathrm{选中}} w_z
             \frac{G^{p_z}(U_z,U_z)-G^{p_{\rm fin}}(U_z,U_z)}{g_t}.
$$
对每座窗在其自己的首入时刻用 (9)，再用 (7)、Hölder、(8) 及 (3)，得
$$
 \begin{aligned}
        \int Z\,d\nu_{xF}
          &\ge c\left(\frac{g_s}{Af}\right)^3
                      \int_* \frac{B_z^3}{b_z^2}\,d\alpha_0\\
          &\ge c\left(\frac{g_s}{Af}\right)^3
                \frac{\big(\int_* B_z\,d\alpha_0\big)^3}
                     {\big(\int_* b_z\,d\alpha_0\big)^2}
           \ge c_L K X .
 \end{aligned}                                                     \tag{11}
$$
商为零的约定与 (7)、(10) 相容。这里的两次积分都保留了同一份依路径决定的权重，未把 $\int_*1$ 当作有限个位置的等权平均。

在这条普通桥上以 $\mathcal L$ 第一次达到 $\eta_K g_s$ 为停止时刻，若一直达不到，读到终止。记停止时余振幅为 $p_*$，当前核为 $G_*=G^{p_*}$。全部选中的窗此时都已知，以后不再入选。由 (5)，停前对 $Z$ 的贡献至多 $C K g_s/g_t\le C'K^{1-q}$。若还有余程，给定这份前缀后，以 $w$ 表当前位置，后段为 $\nu^{p_*}_{wF}$ 除以质量 $G_*(w,F)$。确实从每次停留的开始到首次达到时钟门槛所需的时长只看此前读数。若在这次停留中达到，把已用时间减去，余下的时间积分变量仍有 Jacobian 一。由[绝对时间密度](../../os/vector/suffix.md#时间密度)，配分比在此处分段相消，给出上述条件律。在停留恰好结束时首次达到的事件为零测，按有限步列分别积分即可。没有余程时以下的损失为零。

对选中的各窗，令 $E_z=\{i\in Q_{3t}(z):G_*(i,F)\ge c g_s\}$，用 (5) 的常数。各窗平均中有一点不在 $E_z$ 的部分至多再给 $C K^{-1}$，因每一被删点的另一端平均至多 $C g_t$，删去的比例至多 $K^{-2}$。对 $i,j\in E_z$ 由[删路损失 (3)](../wire/anchor.md#弱端只出现一次)及复 Wick，
$$
 \begin{aligned}
   \int [G_*(i,j)-G^{p_{\rm fin}}(i,j)]\,d\nu^{p_*}_{wF}
      &\le\tfrac12 C_0^{p_*}(i+j-w-F)\\
      &\le C g_s [G_*(w,i)+G_*(w,j)] .
 \end{aligned}                                                     \tag{12}
$$
第一式只需有限图上的实际配偶与 Ginibre，停止时的小窗内可以任意缺点。

## 已知窗的加权行和

置 $d_i=\sum_{z\ \mathrm{选中}}w_z\mathbf1_{\{i\in E_z\}}$。网格重叠有界，故 $0\le d_i\le C$ 且 $\sum_i d_i\le C K t^3$。因此
$$
           \sup_i\sum_j d_j G_*(i,j)
                       \le C t^3 g_t K^{1-q/3}.                    \tag{13}
$$
确实距离 $r=\lceil t K^{1/3}\rceil$ 以内用全格行和 $C r^3 g_r$，以外用 $C g_r$ 乘全部点权。固定 $K$ 后送 $s$ 用正规变化，$g_r/g_t\le 2K^{-q/3}$ 于充分大的 $s$。这里不需要窗在直线上排列。

用[双副本开迹 (1)](../../switch/background.md#定理)的零背景，令 $\mathcal M$ 为从 $w$ 到 $F$ 的该种开迹测度，总质量为 $G_*(w,F)$。把实际振幅吸入键，在测度外按起终点乘读数振幅，对终点再按 $F$ 求和。给访问过的 $i$ 计一次 $d_i p_{*,i}^2$，和记为 $N$。一访、二访给
$$
 \begin{aligned}
      \int N\,d\mathcal M
         &=\sum_i d_i G_*(w,i)G_*(i,F)
                      \ge c g_s\sum_i d_i G_*(w,i),\\
      \int N^2\,d\mathcal M
         &\le 4\sum_{i,j}d_i d_j G_*(w,i)G_*(i,j)G_*(j,F)\\
         &\le C g_s\, t^3 g_t K^{1-q/3}
                               \sum_i d_i G_*(w,i).
 \end{aligned}
$$
对角项也包括在内，$G_*(i,i)=p_{*,i}^2$。末步用 (13) 及 $G_*(j,F)\le C g_s$。由 Cauchy，
$$
              \frac{g_s}{t^3g_t}\sum_i d_i G_*(w,i)
                         \le C K^{1-q/3} G_*(w,F).                 \tag{14}
$$
这份开迹只用来估计核的和，没有改变真实普通桥的后段律。

把 (12) 在各窗保留的两点上按原窗权平均，除以 $g_t$，再乘 $w_z$ 相加，至多为 (14) 左侧的固定倍数。除以当前余程的质量，便有停后损失的条件上界 $C K^{1-q/3}$。零质量前缀无须计入。合并停前和删去部分，
$$
             \int Z\,d\nu_{xF}
                  \le C_L\big(K^{1-q}+K^{-1}+K^{1-q/3}\big)X .
$$
与 (11) 比较，取 $K$ 充分大即矛盾，得到 (1)。

## 使用次序

先固定 $L$，再固定 $K$ 和 $\eta_K$，最后取同一列上充分大的 $s$。原图带场只需有限图的配偶损失和 $Q_{3s}$ 内的磁化上盖。所有完整窗的传递及双窗比较都在撤场后使用。停后的上盖允许任意余振幅。因而这里没有使用有场路径在任何小盒内的预删保护概率，也不依赖[首次损失](clock.md)中要求 H 的首入估计。

## 加柱曲率后返回硬端

若另有[标准柱曲率上界 H](../../os/vector/twist.md)，则
$$
       \boxed{\qquad \sup_s M_1(s)<\infty,\qquad
                     \mathrm U,\qquad \sup_s\Lambda_{L'}(s)<\infty .
             \qquad}                                               \tag{15}
$$
这里使用[普通图单根条件 (1)–(3)](../screening/single.md#单根条件)及其充分大的固定 $L'$。给出从本页 (1) 到第一项的直接证明。

在 $Q_{4s}$ 完整的原格删弱图上取 $x\notin Q_{3s}$，只在 $Q_s$ 上加有限正场 $h$。以半径 $r=\lfloor\epsilon s\rfloor$ 的盒 $Q_r(z)$ 覆盖 $\partial Q_{2s}$，中心在该面，盒数至多 $C_\epsilon$。先让 $\epsilon L<1/4$。每个 $Q_{Lr}(z)$ 完整且与 $x,h$ 分离。由[全正一臂](../crown.md)，所有 $Q_{3r}(z)$ 上都有 $m_h(i)\le C a_s$，常数独立于小的 $\epsilon$，因为可在每个 $i$ 周围半径 $\lfloor s/2\rfloor$ 处加全正壳并补满内部。再令 $\epsilon$ 足够小，由正规变化，充分大的 $s$ 满足 $C a_s\le a_r$。

$x$ 到全部 $h$ 的每条路必穿过这张面。对各盒用 (1)，以 $f=C a_s$ 作共同上盖，得
$$
     m_h(x)\le C'\sum_z\frac{a_s G(x,F_{3r,z})}{g_r}
                    \le C_\epsilon' \frac{G(x,F_{3s,0})}{a_s}.
$$
末步用 $Q_{3r}(z)\subset Q_{3s}$、概率密度比较及固定倍率下 $g_r\asymp_\epsilon g_s$。送 $h$ 至全硬，有界半径用[单根条件的有限尺度估计](../screening/single.md#单根条件)。故 $M_1$ 一致有界，按所引等价判据即得 (15)。此推论不经过[按层选窗的证明](clock.md)。
