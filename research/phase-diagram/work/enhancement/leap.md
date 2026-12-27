# 零场真实表的单根命中常数在两个近纪录处下降

研究推导，待复核。用[真损失](sprout.md#结论)的好表。给定 $L\ge 20$，在一张真实半径表上，有限角图在 $Q_{L s}(z)$ 完整，外面可任意删弱。$x,y$ 都在完整区外，$G$ 为当前含半径普通二点，$\nu_{xy}$ 为总质量 $G(x,y)$ 的实际普通链。记 $F_s$ 为 $z+Q_{3s}$ 上的均匀概率，$u_s=X_s/s^3$。定义局部常数 $A(s)$ 使
$$
        \nu_{xy}\{\text{命中 }z+Q_s\}
            \le \frac{A(s)}{u_s}\ G(x,F_s)\,
                     \max_{i\in z+Q_{3s}} G(y,i) .                 \tag{1}
$$
取所有允许图、两端及一组选定中心上的最小 $A(s)\ge1$。以下对不同尺度的中心域只要求由 $s$ 降到 $t\le s/2$ 时允许向周围 $3s$ 任意移动中心。同一局部表也可同时在一批好表上取上确界。这里没有非零场，分母也无最大值低于某个固定量的附加条件。任一外端自带的倍数同乘两侧。

## 结论

恒有 $A(s)\lesssim X_s$，以及 $s\ge 2t$ 时
$$
                 A(s)\lesssim\max\{1,(X_s/X_t)(t/s) A(t)\}.
                                                                    \tag{2}
$$
若 $t,r$ 有统一的[普通历史 (H)](history.md#结论)，$r\le t/1000$，存在 $\xi>0$ 与 $\gamma>0$，使
$$
 d_t\le\xi d_r
   \quad\Longrightarrow\quad
     A(s)\le C\max\{K^8,K^{-\gamma} A(t)\},\qquad K=s/t\ge K_0 .
                                                                    \tag{3}
$$
这里 $L$ 充分大，$C,K_0$ 可依赖 $L,t/r$ 及历史常数，$\xi,\gamma$ 不读 $K,t/r$。$K$ 可以预先任取大的固定数，$K,t/r$ 固定后再取 $t$ 充分大，单张好表的例外概率可为任意幂小。**没有**在本页要求 $K$ 和格距同时趋于无穷。需要提高 $L$ 时可先用 (2) 下降固定倍数，下一档采用较大 $L'$，最后以 $A_{L'}(t)\le A_L(t)$ 结束。

固定尺度的上界只需普通链首到 $i$ 时停下。把后段改成 $i$ 至 $i$ 的全部链，质量为 $r_i^2$。若仍至 $y$，质量至多 $G(i,y)\lesssim r_i^2\sum_{j\sim i}G(j,y)$，按一次首步或[首越改成一枚终点](ridge.md#首越改成一枚终点)的单步界。故分母消去，再求和得到 $A(s)\lesssim X_s$。覆盖网格中从外到 $Q_s$ 必命中 $c s/t$ 座 $Q_t$，每座的三倍邻域在 $Q_{3s}$，重叠有界，直接得 (2)。若倍率有界，只需覆盖，允许靠边格点中心限制在 $Q_{3s/2}$。

## 选窗与共同磁矩

写 $z=0$。$X_s\le K^{1/2}X_t$ 时 (2) 已足。设相反，且 $A(s)>C_L K^8$，取逼近见证
$$
       X_0=G(x,F_s),\quad f=\max_{Q_{3s}}G(y,\cdot),\quad
       P=\nu_{xy}\{\text{命中 }Q_s\}
                                 \ge A(s) f X_0/(2u_s)>0 .
$$
给前缀后余图振幅 $p$，令
$$
                \mathcal L(p)=G(F_s,F_s)-G^p(F_s,F_s).
$$
沿实际时间连续不减，按[角图配对 (2)](../../../ising-to-o-n/work/non-gaussianity/interior/adaptive.md#一个有限图不等式)，
$$
              \int \mathcal L(p_{\rm end})\,d\nu_{xy}
                           \le f X_0\le 2P u_s/A(s).
$$
取门槛 $K^{-8}u_s$，故命中质量中至少一半在走完时尚低于门槛。选窗、权 $w_z$ 及累计权门槛 $\epsilon K$ 取[每座网格盒的第一份前缀](../../../ising-to-o-n/work/xy-cft/twoleg/grid.md#每座网格盒的第一份前缀)的确定规则，使用本页门槛。每座中心 $z$ 在 $t\mathbb Z^3\cap Q_{2s}$，$V_z$ 为 $z+Q_{3t}$ 的均匀概率，首次进入 $z+Q_{(L+1)t}$ 时读到 $w$ 不读到达处时间。按所引文的计数，若
$$
    a_z=G^p(w,V_z),\qquad b_z=G^p(w,F_s),\quad
      B_z=\nu^p_{wy}\{\text{命中 }z+Q_t\},
$$
则 $B_z\le A(t) f a_z/u_t$。用 $\int_*$ 表对各窗取不含后段的实际前缀积分，加所选权后求和。有
$$
                \int_* B_z\gtrsim_L KP,\qquad
                    \int_* b_z\lesssim_L K X_0 .                   \tag{4}
$$
第二项换端即为同一条 $x$ 至 $F_s$ 链上所有已选权的和。没有归一化每份前缀。

## 确定的远处窗

对每个 $z$ 取
$$
                  Y_z=F_s\mathbf1_{\{|v-z|\ge C_0t\}},
$$
$C_0$ 预定大，$v$ 代表窗中位置。对所有尚未超过门槛的时刻，在每座 $V_z$ 上有
$$
 \begin{aligned}
     G^p(i,F_s)&\le C l_i u_s \quad (i\ {\rm 核心}),\\
     \operatorname{av}_{i\in V_z}^{\rm 核心}
             l_i \mathbf1_{\{G^p(i,Y_z)<c l_i u_s\}}
                                   &\lesssim K^{-5}.
 \end{aligned}                                                       \tag{5}
$$
核心条件可预先在这些固定几何中统一选取。说明如何保持常数不读 $K$。上界只用原真表普通行和。$t$ 有 (H)，$K$ 固定后全尺度 $s$ 亦有 (H)，但不以其依赖 $K$ 的常数作主项。按普通端分解，在全格 $A^a_{ij}\le l_i l_j G_0(i-j)$ 加一个行绝对平均为负幂乘 $u_s$ 的误差，见[两端行估计](carrier.md#用同一个局部普通端单位)。按二进壳用 $l_j$ 小盒均值，得到 $C X_s$，因 $X_{C s}\lesssim_C X_s$。$s^{1/2}$ 以下先用原格正矩，$X_{\sqrt s}/X_s$ 有负幂。由此得上界。

未删时对 $F_s$ 的行下界由 $i+Q_{s/4}\subset Q_{3s}$、$X_{s/4}\gtrsim X_s$ 及[自由盒双端比较](terminal.md#随机根闭迹与两种损失)的普通分离部分。只计距 $i$ 至少 $2C_0' t$ 的点，$C_0'$ 预定大使全部在 $Y_z$ 内，这只损 $C_{C_0'}X_t/s^3\lesssim K^{-1/2}u_s$。所有相关位置距至少固定小倍 $s$（常数可依赖 $K$），可先在核心行除去多项式稀疏坏伙伴，$l$ 的小盒均值给上述盒和下界。余下 $G^p(i,Y_z)$ 的损失在 $V_z$ 及 $Y_z$ 的平均至多 $C K^3\mathcal L(p)$，即得 (5)。固定 $K$ 后所有负幂误差可吸收。

若此时正选中 $z$，其内部大盒还全未动，故还可得[远窗假设 (A)](sprout.md#一枚任意弱端与远处体积窗的真损失)。确实在 $V_z$ 内取固定数个互离小胞，对每个核心 $i$ 有一胞 $D$ 与它相隔固定正比例的 $t$。在 $D$ 中只保留与 $i$ 的普通对好且具有 (5) 的下界者。对这些 $j$，$G^p([j],[i])\gtrsim g_t$，$l_j$ 的平均仍有正下界。按[反平均值 (3)](collapse.md#核心行与局部二荷)用零背景、起端 $Y_z$、目标 $[i]$、中间权 $l_j$，就有 $G^p(Y_z,[i])\gtrsim u_s$。这给全部核心点的下界，故不必把 (5) 的 $K^{-5}$ 当成对二荷权有效的体积。所需近格及其辅助窗均可放在 $V_z$ 内。


## 同一条普通链上的上、下两读数

在 $x$ 至 $F_s$ 的链上，记 $p_z$ 为选中 $z$ 时的余振幅，$p'$ 为最终余振幅。取
$$
        Z=\sum_{z\ {\rm 选中}}w_z
               \frac{G^{p_z}(V_z,V_z)-G^{p'}(V_z,V_z)}{g_t} .
$$
每份前缀后段的积分可只保留至 $Y_z$ 的部分，故[真损失 (1)](sprout.md#结论)列 $X=w,\ Y=Y_z$，$\beta'\le b_z$，及 (4) 给
$$
 \begin{aligned}
     \int Z\,d\nu_{xF_s}
       &\gtrsim_{t/r,\eta} K^{-\eta}
          \left(\frac{u_s}{f A(t)}\right)^3
            \frac{(\int_* B_z)^3}{(\int_* b_z)^2}\\
       &\gtrsim_{t/r,\eta} K^{1-\eta} X_0
                                    \left(\frac{A(s)}{A(t)}\right)^3 .
 \end{aligned}                                                       \tag{6}
$$
这里 $u_t\asymp g_t$，$b_z=0$ 时同一 Gram 式已使 $a_z=0$。只有每个自己的前缀之后直接使用真损失，不以删到整个选择完毕时的图作其初图。

在此链上首次达到 $\mathcal L=K^{-8}u_s$ 时停，若达不到就停在终结。停时 $p_*$，写 $G_*=G^{p_*}$。按[普通桥的停时切段](../../../ising-to-o-n/work/xy-cft/twoleg/grid.md#在普通桥上求和)，若有后段，在已给前缀下其律是起自现位置 $w$、终于 $F_s$ 的相应普通链，按总量 $G_*(w,F_s)$ 归一。在每座 $V_z$，停前的损失至多 $C K^{6-8} u_s$，由 $V_z\le C K^3 F_s$。总选权至多 $C K$，$u_s/g_t\lesssim1$，故停前对 $Z$ 总贡献有界。

选中的窗都已知。令 $E_z$ 为 $V_z$ 中达成 (5) 下界的核心点。对每座 $V_z$，在端点对中有一处不在 $E_z$ 者，停后至多再付 $C K^{-5}g_t$ 的平均损失。对删去的核心点，未动普通行和在 $V_z$ 的平均至多 $C l_i g_t$，用 (5) 即可。非核心点由普通正矩的同时上盖，仅损 $t^{o(1)}$，体积负幂足够。对 $i,j\in E_z$，用[删路损失及复 Wick](../../../ising-to-o-n/work/xy-cft/twoleg/grid.md#在普通桥上求和)，
$$
      \int (G_*(i,j)-G^{p'}(i,j))d\nu^*_{wF_s}
                 \lesssim u_s(l_i h'_j+l_j h'_i),\qquad
                         h'_j=G_*(w,j) .                            \tag{7}
$$
保留停时振幅，$l$ 仍用最初表上的值。这里 (5) 第一行只用于 $G_*(i,F_s)$ 上界。

## 适应权的行和

令 $d_i=\sum_{z\ {\rm 选中}}w_z\mathbf1_{\{i\in E_z\}}$。由网格重叠及 $l$ 各局部均值，有 $d_i\le C,\ \sum_i d_i l_i\lesssim Kt^3$。对所有 $d_i>0$ 的位置，
$$
           \sum_j d_j l_j G_*([i],[j])\lesssim t^3g_t K^{2/3}.
                                                                    \tag{8}
$$
用[带权行和](carrier.md#保留带权行和)中的普通行分解，先在 $O(s)$ 区域取误差，允许其常数依赖固定 $K$。可用全格确定行 $G_0(i-j)$ 代替 $G_*([i],[j])$ 作上界，另付 $o_K(t^3g_t)$。在 $m=t K^{1/3}$ 以内按小格均值和二进壳，付 $C X_m$，大于 $m$ 逐点用轴值 $g_{\lfloor m\rfloor}$。由[轴向预测](mirror.md#放大固定倍数)，$g_{\lfloor m\rfloor}\lesssim(t/m)g_t$，$X_m\lesssim X_t+t m^2 g_t$，从而得 (8)。各常数不读 $K$。

应用[开迹二访 (7)](port.md#把一次和二次访问同时归一)于 $w,F_s$，中间标签 $[i]$，速率取 $d_i l_i$。记 $H=\sum d_i h'_i$，则一次积分在 $c u_s H$ 和 $C u_s H$ 之间，由 (5) 及 $Y_z\le F_s$。两访积分至多 $C u_s H t^3g_tK^{2/3}$，由 (8)。Cauchy 给
$$
                \frac{u_s}{t^3 g_t} H
                     \lesssim K^{2/3}G_*(w,F_s).
$$
(7) 对两端按原窗平均、除 $g_t$，乘 $w_z$ 再和，至多为左边的固定倍数。合并停前及删点段，$\int Z\,d\nu_{xF_s}\lesssim K^{2/3} X_0$。在 (6) 取 $\eta=1/12$，即得 (3) 的 $\gamma=1/12$。全过程只需 $t,r$ 的统一历史及所有固定倍率先定再取格距极限。
