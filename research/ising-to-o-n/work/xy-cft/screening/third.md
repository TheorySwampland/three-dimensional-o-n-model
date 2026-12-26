# 不给出第三片时的条件乘积

**条件推导，待复核。** 取[任意小漏片](tile.md)的几何和记号，允许 $X$ 是整个远坐标半面。以下结论沿三维最近邻自由 XY 在 $\beta_\chi$ 的任一方差单位磁场收敛列及其自由超滤成立。使用[逐聚点的面角输入](../armmotion/subsequence.md)、[全尺度带权压强](../cofinal/bound.md)和[细管对完整外部](../action/line.md)。不要求不同聚点相同。

## 第三片也不列入条件

在时间零整格面 $\Pi$ 上取两片 $X,Y$ 和第三片 $W_0$，彼此正离，余部为 $Z$。$Y$ 是有界方片，$W_0$ 是有界矩形，$X$ 是有界矩形或坐标半面。以 $Y$ 为中心，$Y\subset Q_{R/2}$，$X,W_0$ 在 $Q_{3R}$ 外，格距 $1/n$，$R\asymp n$。所有尺度与间隔均为固定物理量并留有余量。用小写记真角。取
$$
 \begin{aligned}
       p_n&=p_n(dx\,dy\,dz\,dw),\\
       r_n&=p_n(dz)\,p_n(dx\mid z)\,p_n(dy\mid z).
 \end{aligned}
$$
要求 $Z,\ X\cup Z,\ Y\cup Z,\ X\cup W_0\cup Z$ 的条件投影保持磁空间。还要求 $X,Y,W_0$ 向内同时缩进 $\delta\downarrow0$ 后，给定三片余部的条件投影在磁空间上强趋于给定 $Z$ 的投影。这些是[有界内孔](../hitting/support.md#无界外区与磁投影)及[半面内孔](../hitting/support.md#半面及其内孔)的正则条件。可在各孔和半面同时缩入的参数上去掉至多可数个位置。半面边沿的移动速度可取小于各孔的边沿速度，以便按所引证明整体平移到指定位置。

对 $x,y,z$ 上的任意事件列有
$$
 \boxed{\qquad
             p_n(E_n)\to_{\mathscr U}0
                \quad\Longleftrightarrow\quad r_n(E_n)\to_{\mathscr U}0 .
        \qquad}                                                     \tag{1}
$$
在[漏片检验](tile.md#任意小的开矩形)中，两端原先在给出 $z,w$ 后各自重抽。现在给出 $z$ 即可。第三片 $W_0$ 在全证明中有固定的非空内部。

一个推论是第三片不在任一边的读数中时，两侧只能共享 $Z$ 上的资料。具体地，设 $f_n(x,z),g_n(y,z)$ 一致有界，且 $\|f_n-g_n\|_{L^2(p_n)}\to_{\mathscr U}0$。那么
$$
             \|f_n-E_p[f_n\mid z]\|_2
                 +\|g_n-E_p[g_n\mid z]\|_2\to_{\mathscr U}0 .         \tag{2}
$$
因为可由 (1) 把平方差的小量传到 $r_n$，在那里按 $z$ 条件独立，两项条件方差之和由平方差的均值上盖。两边缘与原律相同。这里允许原格任意有界读数，不需假定它们本身已在磁空间。

## 一边联合重抽两片

置 $A=X\cup W_0$，给定 $Z$ 时将 $A$ 和 $Y$ 分别独立重抽，所得整面律记为 $r_n^*$，故 $r_n$ 就是它的 $x,y,z$ 边缘。写 $k_n=dp_n^{xyz}/dr_n$。由[原来的有限磁乘积逼近](omit.md#以磁函数逼近一个密度)，对每个充分大自变量上恒为零的连续 $\phi:[0,\infty)\to[0,1]$，读数 $\phi(k_n)$ 在 $L^1(r_n)$ 可沿超滤任意精确地逼近为
$$
                  H_n=\sum_{i=1}^l u_{i,n}(x,z)v_{i,n}(y,z),
                       \qquad 0\le H_n\le1 ,
                                                                    \tag{3}
$$
各因子为一致有界实磁函数。这里先对 $A,Y$ 用[两片的有限混合](../hitting/product.md#从正隙磁窗得到有限混合)，再把 $w$ 按 $p_n(dw\mid x,z)$ 积去。对半面 $X$，仍在大盒外合并整个远端，按[半面和方片](../armmotion/label.md#方片和半面)作穷尽即可。由[原格单段上界 (5)](../twoleg/ramp.md#辅助报告与一次分隔)，
$$
       D(p_n^{xyz}\|r_n)\le D(p_n\|r_n^*)=I_p(A:Y\mid Z)\le C ,
                                                                    \tag{4}
$$
已给出的 $Z$ 只用固定个长方体。这已给出 (1) 从右向左的方向。

对固定小 $\delta>0$，以 $a$ 表 $X_\delta$ 及 $(W_0)_\delta$ 的并，两片各内缩 $\delta$。若 $X$ 为半面，在 $X_\delta$ 上还截到足够大的固定物理方框 $Q_M$。记 $B=Y_\delta$。在 $B$ 内使用[方片内的网格](tile.md#方片内的网格)，各小片可单独平移入 $W_0$，网格缝宽为 $w_*$。记 $b'$ 为小片并，$D=\Pi\setminus(a\cup B)$，$d=\Pi\setminus(a\cup b')$。定义
$$
                  r'=p(dd)\,p(da\mid d)\,p(db'\mid d).
$$
暂略 $n,\delta,M,w_*$。同[共同熵界 (8)](omit.md#送回两只原片)一样，按给定 $Z$ 后的链式有
$$
 \begin{aligned}
   D(r'\|r_n^*)&=
       I_p(A_0:Y_0\mid Z)+I_p(a:Y_0\mid Z,A_0)
                         +I_p(b':A_0\mid Z,Y_0)\\
      &\le I_p(A:Y\mid Z)\le C,\qquad
          A_0=A\setminus a,\quad Y_0=Y\setminus b'.
 \end{aligned}                                                       \tag{5}
$$
特别 $D((r')^{xyz}\|r_n)\le C$，对 $\delta,M,w_*$ 一致。

## 用第三片分离真空

分别在 $a$ 的两只矩形以及 $b'$ 的各矩形外取紧邻缓冲圈。带缓冲的各片仍互离，严格留在相应原片内，$b'$ 的每个带缓冲小片仍可平移入 $W_0$ 内。按各片只给本圈时的密度平方根取秩一投影，记两组各自的积为 $T_a,T_{b'}$。注意 $T_a$ 现在也在 $W_0$ 内作用。按[重抽全部小片](tile.md#重抽全部小片)的熵计算，在每一组分别使用链式，得
$$
           D(r'\|\omega')\le C_{\delta,M,w_*},\qquad
           \omega'(H)=\langle T_a\Omega,H T_{b'}\Omega\rangle .
                                                                    \tag{6}
$$
$T_a$ 取积只涉及参考测度。$r'$ 按**真条件联合律**重抽 $a$，没有将 $X_\delta$ 的保留部分与 $(W_0)_\delta$ 在给定 $d$ 后独立化。

对 (3) 的每一项，
$$
 \lim_{\mathscr U}\omega'(uv)
      =\langle b(T_a)v\Omega,b(T_{b'})u\Omega\rangle
      =\langle b(T_a)\Omega,b(uv)b(T_{b'})\Omega\rangle .            \tag{7}
$$
前一等式依[原矩阵元 (6)](omit.md#两次局部重抽)。后一等式中 $v$ 同 $T_a$ 的支撑仍正离，因为 $v$ 不读 $W_0$。$u$ 同 $T_{b'}$ 的支撑也正离。由[各小片分别制备 (2)](tile.md#在开矩形内逐个制备)，$b(T_{b'})\Omega$ 在该处的空间 $\mathcal V$ 内，故 $b(v)b(u)=b(uv)$ 在这枚输入上成立。真空分离只用于不读 $W_0$ 的乘子，左端制备 $T_a$ 无须同 $W_0$ 正离。对 (3) 的任一序列 $H_n^{(m)}$，由 (6)、(7) 及[有界收缩的强收敛 (4)](omit.md#漏半面上的真空分离)得到
$$
       \lim_m\lim_{\mathscr U} p_n(H_n^{(m)})=0
              \quad\Longrightarrow\quad
       \lim_m\lim_{\mathscr U} r'(H_n^{(m)})=0
                       \qquad(\delta,M,w_*\text{ 固定}).            \tag{8}
$$

## 返回条件乘积

对固定乘积 $uv$ 在 $r'$ 下的期望是 $E_p[E_p[u\mid d]\,v]$。按[删去内部网格 (3)](tile.md#方片内的网格)，超滤后先取 $w_*\downarrow0$，可将 $d$ 换成 $D$。该估计只用到 $u$ 由 $D$ 和远处 $a$ 可读，以及这份 $a$ 同 $B$ 有固定正距。若 $X$ 是半面，写 $D_\infty$ 为不截方框时的 $D$，则
$$
             D_\infty\subset D\subset D_\infty\cup Q_M^c.
$$
对磁向量 $u$，由[补读远端 (7)](../hitting/support.md#半面及其内孔)，再送 $M\to\infty$ 时两个外侧投影作用相同。最后送 $\delta\downarrow0$，用正则性，得到 $E_p[E_p[u\mid z]v]$ 的超滤极限，即 $r_n(uv)$ 的相应极限。

取 $\phi_m(t)=(1-mt)_+$，在 (3) 取一阶误差至多 $1/m$ 的 $H_n^{(m)}$。按[共同熵界上的截断](omit.md#送回两只原片)，这些函数在 $r_n$ 下沿超滤一阶 Cauchy，由 (4)、(5) 在 $p_n$ 及各份 $r'$ 下也一致一阶 Cauchy。由 $p_n(\phi_m(k_n))\le1/m$ 得到 (8) 的前件。故对 (8) 的后件可先用固定乘积的上述迭代极限，再送 $m\to\infty$，得到 $\lim_m\lim_{\mathscr U}r_n(\phi_m(k_n))=0$。在 $k_n>1/(2m)$ 上有 $r_n(E_n)\le2m p_n(E_n)$ 的相应局部界，补集用 $2\phi_m$，即得 (1)。

全程中[逐聚点输入](../armmotion/subsequence.md#先分隔再投到磁表)给出穿带的固定几何信息与磁分箱。网格端点的幂在无全列极限时按[双白环增益](../armmotion/subsequence.md#双白环的远端增益)用 $d_->1/2$ 替换 $\Delta$ 即可。没有使用小开盒已生成全部物理量子压缩的结论。

若把 $w$ 交给任一边使两边合读整面，(7) 在最后使用的真空分离便不再适用。尤其 (2) 不含两边都读到 $w$ 的共同标签。

## 条件只给有界矩形环

设 $Y$ 为内方片，$C$ 是同心略大的外方片，$Z=C\setminus Y$ 为有正物理宽的环。取 $W_0$ 为 $\Pi\setminus C$ 内的一只正离小矩形，令 $X=\Pi\setminus(C\cup W_0)$。此时也有 (1)、(2)。特别有
$$
  p_n(dx\,dy\,dz)
    \quad\text{和}\quad
  p_n(dx\,dz)\,p_n(dy\mid z)
       \quad\text{沿超滤互相一致绝对连续}.                             \tag{9}
$$
左侧为已积去 $w$ 的边缘。可将 $C$ 的外沿向外、$Y,W_0$ 各向内移动，按几乎处处的参数选择上述投影正则性。这里 $Y\cup Z=C$，$X\cup Z=\Pi\setminus(Y\cup W_0)$，均为已知的正则区域。

确实在 (3) 的有限磁逼近中，取 $A=\Pi\setminus C$，用[任意宽度矩形环的振幅](../cofinal/reset.md#分离两侧条件密度的磁性)。该处只需内外方片有严格余量，按[原格辅助报告](../twoleg/ramp.md#辅助报告与一次分隔)可在固定正宽环内部选分隔。将 $w$ 按 $p_n(dw\mid x,z)$ 积去仍得 (3)。在 (4) 也只需这样的固定宽度比。若另需矩形外框，只须有一只同心方片严格夹在两层之间。

在 (5) 取 $a$ 为外框向外扩大 $\delta$ 后的整个补集，不截到 $Q_M$。令 $T_a$ 为仅给出其内侧一圈缓冲后的条件密度平方根投影，缓冲包含在 $A$ 内且同 $C$ 正离。按[外端无限时的秩一读数](../hitting/support.md#在未读区选一个量子投影)，可用 $a$ 的真边缘作参考测度，所有补部有限，条件密度严格正。所需熵界正是给缓冲后无限外端同有界内端之间的条件互信息。(7) 中 $v$ 支在 $C$ 内，可同 $T_a$ 作压缩对易。这里压缩在 $\mathcal K_{\rm f}$ 中，左端 $b(T_a)\Omega$ 无需来自有界窗。右端仍是 $b(T_{b'})\Omega\in\mathcal V$。在删去网格时，端点估计已允许整个远端，其余细管估计同样允许完整外部。最后 $D$ 就是放宽后的矩形环，无 $M$ 极限。按前述步骤得到 (9)。
