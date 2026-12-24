# 时间标记的强度与未标二荷盒和

研究推导，待复核。把[单枚标记](mark.md)中的平均亏损改用全格的半径截断。上界用根闭迹触面，下界在最初的完整图上同时修改一条带根闭迹的所有停留时间。下界允许先按任意规律给出一张已受损的半径表，最后才用表的来源。

## 结论

三维最近邻零场铁磁 XY，固定 $\beta_\chi\le\beta\le\beta_c$。用全格自由态的二荷点积 $K(x)$，记 $k(R)=K(R e_1)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，定义
$$
  Y_R=\sum_{x\in Q_R} K(x),\qquad
  F_R^*=\max_{1\le r\le R,\ r\text{ 为二进}} r^3\sqrt{k(r)} .
$$
下面的 $R$ 取二进值。对自由立方盒 $V$ 取各处相同的标记参数 $z\in(0,1]$，记配分为 $F_z$，剩余平方半径为 $s_i$。写
$$
   d_V(z)=z-|V|^{-1}\log (F_z(\mathbf 1)/Z(\mathbf1)),\qquad
   \delta_V(z)=d_V'(z)=|V|^{-1}\sum_i(1-\mathbb E_z s_i).
$$
在下式中 $u_V$ 可取 $\delta_V$ 或 $d_V/z$。存在 $0<c<C<\infty$ 使
$$
 \boxed{\quad
   c\sup_R \frac{zY_R}{1+z Y_R F_R^*}
     \ \le\ \liminf_V u_V(z)
     \ \le\ \limsup_V u_V(z)
     \ \le\ C\inf_R\left[zY_R+\sqrt{k(R)}\right].
 \quad}                                                              \tag{1}
$$
特别是用[严格幂次](../xy/endpoint.md#结论)中的 $1<p<3/2$，有
$$
       \limsup_V u_V(z)\lesssim z^{p/(3-p)}=o(\sqrt z),\qquad
       \lim_{z\downarrow0}\liminf_V u_V(z)/z=\infty .                 \tag{2}
$$
第一项取 $R\asymp z^{-1/(3-p)}$，用 $K\le G^2$。第二项先固定 $R$，再用[二荷盒和发散](../../../ising-to-o-n/work/xy-threshold/dormant/residence.md#结论)。若 $Y_R\asymp\log R$，两侧还给出同阶的 $z\log(1/z)$。确实上界仍取前述尺度，下界可取 $R\asymp z^{-1/4}$，此时 $zY_R F_R^*\to0$。

## 从近处和远处作上界

在未加标记的体积 $V$ 中取普通配对与全一 Dirichlet 份额。沿用[根闭迹公式 (5)](mark.md#原来的根闭迹和二荷)，以 $T_{\gamma i}$ 和 $T_\gamma$ 记闭迹在点 $i$ 及全体顶点的总份额。若 $i+Q_R\subset V$，则
$$
 \mathbb E\sum_\gamma T_{\gamma i}\min(1,zT_\gamma)
      \le zY_R + W^V_{ii}\{\text{离开 }i+Q_R\}.
$$
第一项计盒内闭迹，第二项在 $i$ 加两枚相反外腿得到未归一的普通开迹 $W^V_{ii}$，总质量恰为一。此方式在有限图和全格都保留零步链。

对固定 $R$，内点到边界的距离趋于无穷时，右侧最后一项趋于全格值。可先只读固定步数前缀，再用[固定距离的一致完成](../disorder/bend.md#固定距离的一致完成)或用全格有限链具有全部质量。由[触面界 (1)](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)，全格值至多 $6\sqrt{k(2R)}$。于是按顶点平均，对边缘层用一作界，代入[标记亏损的直接估计](mark.md#对角参数均匀时的亏损)，得 (1) 的上界。该估计中每点余量贡献的 $O(z)$ 已吸收到 $zY_R$。

## 取可以求和的一组半径

固定 $0<\eta<3/2$。称二进 $l$ 是纪录，若 $l^{3-\eta}\sqrt{k(l)}$ 不小于全部更小二进半径的值。记
$$
         B_l=\sqrt{k(l)},\qquad F_l=l^3 B_l .
$$
有
$$
              \sum_{l\le R:\ l\text{ 是纪录}}B_l F_l\asymp Y_R .   \tag{3}
$$
确实轴向单调及位置比较给 $Y_R\asymp1+\sum_{l\le R}l^3 k(l)$，可分别按最大范数和一范数分壳。若 $l$ 之后下一次纪录前取二进 $m$，则 $B_m F_m\le (l/m)^{3-2\eta}B_l F_l$，几何可和。初始有限项可吸收到足够大 $R$ 的左侧，因为 $Y_R$ 发散。

对充分大纪录 $l$ 取
$$
   E_l=Q_l\setminus Q_{l/2},\qquad L_C=\sum_{v\in C}T_v ,
$$
其中 $T_v$ 属于未标全格的普通开迹 $W_{oo}$。用[任意外部削弱下的内部二荷 (3)、(4)](../xy/inside.md#结论)证明中的时间矩及触面估计，有固定充分大 $M$ 使
$$
   W_{oo}\big(L_{E_l};\ \text{留在 }Q_{Ml}\big)\gtrsim B_l F_l ,
   \qquad W_{oo}\{\text{触及 }E_l\}\lesssim B_l .                    \tag{4}
$$
这里 $W_{oo}(L_{E_l})\asymp B_l F_l$。离开大盒的部分用二阶矩 $O(B_l F_l^2)$ 和离盒概率 $O(B_l/\sqrt M)$，至多为 $C M^{-1/4}B_l F_l$。

还需要把链的访问次数总和 $N$ 计进费用，含两端且计重。对同样的纪录有
$$
   W_{oo}\big(L_{E_l}(N+1);\ \text{留在 }Q_{Ml}\big)
                           \lesssim B_l F_l^2 .                     \tag{5}
$$
给出适用于含根整个盒的细节。对任一充分大的固定奇数 $q$，
$$
                   W_{oo}(L_{Q_{Ml}}^q)\lesssim_q B_l F_l^q .
$$
取边长 $C_M l$ 的立方格包围该盒，各维每次等分成 $A$ 份。按[分格递推与分开的标记 (6)](../xy/inside.md#带根闭迹与内部二荷)，记 $V(s)$ 为边长 $s$ 的各格内总时间的 $q$ 阶矩之和。每格按时间份额抽 $q$ 个点。若出现相距小于 $s/A$ 的两点，或有一点离根小于 $s/A$，其总概率至少一半，则有一个子格承载本格总时间的至少 $1/(108q^2)$。这是因为任一点的该距离邻域最多接触 $27$ 个子格。如果这个概率小于一半，只计完全分开的元组，乘二即可。每个元组的权由所引 (6) 控制，$k(\lfloor s/(64A)\rfloor)^{1/2}\lesssim_{M,A} B_l(l/s)^{3-\eta}$ 用纪录性并取 $A>2C_M$，小于一的整数距离归入底层。各格中这类元组总数至多 $C_{M,q} l^3 s^{3q-3}$，故
$$
 V(s)\le (108q^2)^q V(s/A)
          +C_{M,A,q} B_l F_l^q(s/l)^{\eta(q+1)-6}.
$$
先取 $\eta(q+1)>7$，再取 $\log_A(108q^2)^q<\eta(q+1)-6$。停在固定边长时 $V(s)=O(l^3)$，因为每点总时间至多一。由 $F_l\gtrsim l^\eta$，迭代即得盒的矩界。与 (4) 第二式合用，在触及 $E_l$ 的事件上，盒内时间的二阶矩至多 $C B_l F_l^2$。

最后，链有 $N$ 次访问而总时间小于 $aN$ 时总质量至多 $C e^{-N}$，其中 $a>0$ 固定充分小。确实舍去真空配分比和单点限制，单纯形体积至多为 $(aN)^N/N!$，步权之和至多为 $(3\beta)^{N-1}$。触及 $E_l$ 还要求 $N\ge l/2$，故这部分即使乘上 $N(N+1)$ 也可忽略。其余用刚证的二阶矩即得 (5)。

## 沿未标链计入全部受损半径

令 $r_i\in(0,1]$ 是 $V$ 中任意给定的平方半径表，$x+Q_{Ml}\subset V$。在全格普通链 $W_{xx}$ 中记 $n_v$ 为在 $v$ 处的访问次数。则
$$
 \frac12\sum_{y\in x+E_l}r_x r_y K^r_{xy}
  \ \ge\ W_{xx}\left(
           \sum_{y\in x+E_l}r_y T_y\prod_v r_v^{n_v};\
                       \text{留在 }x+Q_{Ml}\right).                 \tag{6}
$$
在[开迹的时间密度](../inequality/erase.md#完整路与擦圈)中，左边等于给定 $r$ 的开迹对当地实际时间之和的积分，链的总质量为 $r_x$。对规定的步列把每次停留乘所在点的 $r_v$，Jacobian 是所写乘积，支撑也相应缩放。余下真空比
$$
          Z_V\big(r(1-T)\big)/Z_V(r)
$$
至少是全格满半径在同一 $T$ 上的真空比。事实上在物理边强 $K_e$ 下，某组逐边缩放 $a_e\in[0,1]$ 给出的对数比为 $\log Z(aK)-\log Z(K)$，沿每个 $K_e$ 的导数非正，由 Ginibre 和一阶正性得到。先用大有限盒，再取自由极限。因此仅保留这些链就得到 (6)。

写 $\delta(r)=|V|^{-1}\sum_i(1-r_i)$。在 (6) 的右边把乘积下界放成
$$
             r_y\prod_v r_v^{n_v}
              \ge1-(1-r_y)-\sum_v n_v(1-r_v).
$$
对内点 $x$ 求和并除以 $|V|$。每个固定相对位置的平均损伤至多 $\delta(r)$，故由 (4)、(5) 有
$$
  \frac1{2|V|}\sum_{x\in V}\,
         \sum_{y\in(x+E_l)\cap V}r_x r_y K^r_{xy}
   \ge c\big(1-o_V(1)\big)B_l F_l-C\delta(r) B_l F_l^2 .
$$
对固定 $R$，在其以内充分大的纪录上求和，先舍去固定多项，再用 (3) 得
$$
 \frac1{2|V|}\sum_{x,y\in V}r_x r_y K^r_{xy}
       \ge c\big(1-o_V(1)\big)Y_R-C\delta(r)Y_R F_R^* .             \tag{7}
$$
此式先对充分大的 $R$ 成立。把 $r$ 取为标记后的 $s$，取期望并乘 $z$。左侧变为 $\delta_V(z)$，由[生成式 (2)](mark.md#生成式和剩余半径)。移项得到 (1) 对 $\delta_V$ 的下界。有限多个小 $R$ 可减小常数吸收。在 $[z/2,z]$ 积分给 $d_V(z)/z$ 的同一个下界。

(7) 中的 $Y_R F_R^*$ 仍然付出了整条链对全部受损点的访问费用。若 $Y_R$ 增长很快，(1) 上下两边可能选择不同的半径。还没有用这里的强度界排除中间温带。
