# 磁场 Wick 反设下平方泡图的对数幂下界

**研究推导，待复核。** 三维零场最近邻铁磁 XY，取自由磁化率阈值 $\beta_\chi$ 的全格自由态。记
$$
 \begin{gathered}
      G(x)=\langle s_0\cdot s_x\rangle,\quad
      g_r=G(r e_1),\quad |x|=|x|_\infty,\quad Q_r=\{|x|\le r\},\\
      X_r=\sum_{Q_r}G,\quad A_r=X_r/r^3,\quad D_r=X_r A_r,\qquad
      \mathcal B_r=\sum_{Q_r}G^2 .
 \end{gathered}
$$
W 指方差定标的磁场每个标度子列极限的四点均满足 Wick 分解。

## 结论

在 W 下，对所有充分大的 $r$ 有
$$
        \boxed{\qquad
           \mathcal B_r\ \gtrsim\
                \frac{(\log r)^{6/5}}{(\log\log r)^{9/5}} .
        \qquad}                                                     \tag{1}
$$
特别地，若某列上 $\mathcal B_r=O((\log r)^{6/5-\delta})$，其中 $\delta>0$，则不能有 W。若假设 $D_r=O((\log r)^b)$ **在全部大半径成立**，则 W 要求 $b\ge1/5$。这里只得到泡图的下界，没有证明其与 $D_r$ 的全尺度比较。

方法使用[分档删圈](erase.md)与[改图短壳](shell.md)，直接估计普通桥与另一份真空的 $\alpha$ 触面集相交的总质量。这里使用 W 的位置是[根迹条件试验 (2)](../thin/trial.md#结论)。无需假定任一磁矩的收敛速度、普通二点和的统一下增长或[整体正源延拓 (15)](../../large-charge/positiveobstacle.md#与随机删点的关系)。

## 尺度和局部振幅

取大整数 $L$，置
$$
  P=1+\mathcal B_{2^L}/L,\qquad b=\lceil\log_2 L\rceil,\qquad
  \eta=1/b.
$$
$P>L$ 时所需结论显然，下设 $P\le L$，并取 $b\ge40$。有
$$
 \sum_{i=0}^L D_{2^i}\lesssim LP,\qquad
       c/L\le h_i:=2^{3i/2} g_{2^i}\le C L .                         \tag{2}
$$
第一式把 $X_{2^i}$ 分壳，对每壳用 Cauchy–Schwarz，得到 $\sqrt{D_{2^i}}$ 由各壳平方泡图增量的平方根与 $2^{-3j/2}\mathbf1_{j\ge0}$ 的卷积控制。再用序列 Young 不等式。第二式用[轴向比较](../../infrared/scale.md#自由态与两个方向的反射)与[折叠下界的局部用法 (3)](../thin/weight.md#两种纪录的缺口)。

采用[下降纪录](../thin/weight.md)集合
$$
   \mathcal R=\{i:\ 2^i h_i=\max_{u\le i}2^u h_u,\
                                    h_{i+1}\le 2^{1/5}h_i\}.
$$
下标 $u$ 从零起。取 $i\in\mathcal R$、$t=2^i$，则 $g_{C t}\gtrsim_C A_t$ 对每个固定正整数 $C$ 成立。确实轴纪录使 $g_{2^u}\le 2^{5(i-u)/2}g_t$，故 $A_t\lesssim g_t$。由 $g_{t/2}\lesssim g_t$ 和轴向对数凸性可向外推任意固定倍数。尤其
$$
           1-X_{8t}/X_{16t}\gtrsim 1 .                             \tag{3}
$$
只需用 $Q_{16t}\setminus Q_{8t}$ 上 $G\ge g_{48t}$ 及倍增。

取任意整数段 $[J,2J)$，$\sqrt L\le J$ 且 $2J\le L$。可选指标集 $I_J\subset \mathcal R\cap[J,2J)$ 满足
$$
 \begin{aligned}
     |I_J|&\gtrsim J/b,\qquad E_J=P b L/J,\\
   \sqrt{D_{2^u}}&\lesssim
       \sqrt{E_J}\,2^{\eta(i-u)}
                     \quad (i\in I_J,\ 0\le u\le i+8).              \tag{4}
 \end{aligned}
$$
具体地，切成长度 $64b$ 的整块，忽略末尾残段。每块中部必有下降纪录。在中部连续 $8b$ 个位置中必有一次 $2^i h_i$ 的历史纪录，否则由 (2) 首尾会矛盾。此后若连续 $16b$ 个位置都没有下降纪录，就在每步使 $h_i$ 乘以超过 $2^{1/5}$ 的因子并保持历史纪录，再与 (2) 矛盾。所取位置距块端点可保持至少 $8b$。对各块末位置 $v$ 计算
$$
               W_v=\sum_{u=0}^v 2^{-2\eta(v-u)}D_{2^u}.
$$
由末位置间距得 $\sum_v W_v\lesssim LP$。至少一半整块满足 $W_v\lesssim E_J$，每块取一个上述下降纪录。因 $2^{2\eta(v-i)}$ 有绝对上界，得到 (4)。

## 只查选中的行和

取宏观指标 $i_0$ 属于 $I_{\lfloor L/3\rfloor}$，令 $R=2^{i_0}$，$E=P b$。固定大常数 $K$，用[改图行和](shell.md)中支于 $Q_{KR}$ 的非负磁窗 $w$。以下 $J$ 只用 $\sqrt L\le J$ 且 $2J\le L/2048$ 的段。若 $i\in I_J$，令 $t=2^i$，$s=8t$。则在所有原始边至多为临界强度的有限图与任意半径 $p$ 上，均可在[短程行和 (1)](shell.md#从任意削弱行和到硬命中)取
$$
             \Lambda_s=C_K(1+\sqrt{D_s} E_J^{3/2}),
             \qquad \frac{(1-X_s/X_{2s}) A_s}{\Lambda_s^2}
                         \gtrsim_K \frac1{X_t E_J^3}.              \tag{5}
$$
第一项应用[局部振幅 (1)、(4)](row.md#对磁窗的读数)，其中 $l=2t$、$M=C\sqrt{E_J}$ 可由 (4) 和轴向比较得到。这里 $M^\eta$ 有统一上界，故振幅指数 $\tau=3+O(\eta)$ 可按三次计。

为证第二项，还要核对 $D_s\gtrsim E_J^{-1}$。由 (4) 得 $\sum_{u\le t}(1+u)g_u\lesssim \sqrt{tE_J}$，使用[临界折叠下界 (11)](../../sector/fold.md)得 $g_t\gtrsim t^{-3/2}/\sqrt{E_J}$。故 $D_t\gtrsim 1/E_J$，倍增及单调给 $D_s\asymp D_t$。代入 (3) 及 $A_s=D_s/X_s$ 即证 (5)。

## 一份真空的深部容量

镜面为 $\{x_1=0\}$，令 $F$ 为一份[折叠真空](../../sector/fold.md)的 $\alpha$ 触面迹访问点集。此处 $F$ 表点集，改图二点均在所引的确定性估计内使用。取
$$
     \delta=c_0 E^{-2},\quad
     S=F\cap Q_{KR}\cap\{x_1\ge\delta R\},\quad
     S^+=F\cap Q_{(K+1)R}\cap\{x_1\ge\delta R/2\},
$$
其中 $0<c_0<1/8$ 待定。先固定全部几何取自由盒上极限，以 $\overline{\mathbb E}$ 表示这一期望上极限。由 (4)，$1\le d\le 4KR$ 时
$$
        g_d\lesssim_K \sqrt E\,d^{-3/2}(R/d)^\eta.
$$
超过 $R$ 的部分由单调性即可。故
$$
       A_R\overline{\mathbb E}|S^+|
        \lesssim A_R\sum_{\substack{x\in Q_{(K+1)R}\\x_1\ge\delta R/2}}
                   g_{2x_1}
        \lesssim_K E/\sqrt\delta .                                 \tag{6}
$$
使用了[访问概率与份额的比较 (5)](../../sector/residue/fold-moment.md)及 $\delta^{-\eta}\lesssim 1$，后一常数在先固定 $c_0$ 再取充分大 $L$ 时可与 $c_0$ 无关。

令 $J_1=\lceil\sqrt L\rceil$，$J_{j+1}=B J_j$，$B=8192$。末段 $j=k$ 由 $2J_k\le L/2048<2B J_k$ 确定。取非负对称核
$$
       \mathcal J_{xy}=\mathbf1_{\{|x-y|\le1\}}+
           \sum_{j=1}^k\sum_{i\in I_{J_j}}
                \frac{\mathbf1_{\{|x-y|\le8\cdot 2^i\}}}
                            {X_{2^i} E_{J_j}^3}.
$$
用此核定义支于 $S$ 的正容量 $C_{\mathcal J}(S)$，即概率测度最小二次型的倒数，空集取零。由 (5) 和点 $s=1$ 的行和估计 $m_i\lesssim_K p_i^2\sqrt{A_R}$，此核逐项至多为[稀疏核](shell.md#只检查一部分尺度)的常数倍。我们证明
$$
       \boxed{\quad
            A_R\overline{\mathbb E} C_{\mathcal J}(S)
                     \lesssim_K
                \frac{P^3 b^4}{L}\frac{E}{\sqrt\delta}.
       \quad}                                                        \tag{7}
$$

对 $a=3,4$ 和 $x$ 置
$$
      U_j^a(x)=\sum_{i\in I_{J_j}}
              \frac{|F\cap(x+Q_{a 2^i})|}{X_{2^i} E_{J_j}^3},
          \qquad T_j=c\frac{J_j^4}{P^3 b^4 L^3}.
$$
取 $c$ 充分小。在 $x\in Q_{(K+1)R}$、$x_1\ge\delta R/2$ 时，以 $x$ 的触面份额偏置并选根，按[根迹条件试验 (2)](../thin/trial.md#结论)从两枚根腿读到首次距根 $2^{16J_j}$ 的共同截断。称 $i$ 成功若该前缀在 $x$ 周围相应环带的份额达到 $\theta X_{2^i}$。因每点总份额至多一，若 $U_j^3(x)<T_j$，则成功指标数不足 $|I_{J_j}|/(2m)$，其中 $m$ 是随后固定的充分大试验次数。确实 $|I_{J_j}|\gtrsim J_j/b$。将这个成功不足的事件记作 $B_j$。

核对跨段条件。最小半径大于 $\exp((\log x_1)^{1/4})$，最大半径小于 $x_1^{1/30}$，此前已读区半径至多 $2^{16J_{j-1}}+2\le 2^{J_j/64}$，相关读数对两根腿交换不变。旧事件用前缀的 $B_j$，不用整份点集的实测判别。段内从 $I_{J_j}$ 均匀无放回选 $m$ 个指标，若 $B_j$ 成立，所选全部失败的条件概率至少一半。还要求所选指标满足试验规定的固定间距，坏抽样比例至多 $O_m(1/|I_{J_j}|)$，故全部失败且间距合格的概率至少 $1/3$。在合格组上所用的共同截断只会放大已读份额。因此任意先前各段 $B_j$ 的交事件指示 $f$ 都可使用
$$
             \mathbb E_*[f\,;B_j]\le q\,\mathbb E_* f+C J_j^{-D},
              \qquad q<B^{-2D}.
$$
这里可取 $D=40$，再选充分大的固定 $m$。在连续末尾 $u$ 段上迭代，全部失败的根概率至多 $q^u+C L^{-D}$，因 $J_k\asymp L$。按[根处度数去偏及末尾计数 (2)–(3)](../hole/layer.md#可移动的两个门槛)，在原律中，$S^+$ 内末尾 $u$ 段都满足 $U_j^3(x)<T_j$ 的点数期望上极限至多
$$
               \frac{C_K E}{A_R\sqrt\delta}
                          \left(q^{u/2}+L^{-D/2}\right).             \tag{8}
$$
这里只需 (6) 中的轴值和。使用完整 $F$ 计邻点，故不需在 $S$ 的边界附近另付误差。

取总质量为 $C_{\mathcal J}(S)$ 的均衡测度 $\lambda$，正支撑上 $\mathcal J\lambda=1$，且 $\lambda_x\le1$。这些性质由概率单纯形的极小点沿正支撑变分得到，不要求 $\mathcal J$ 半正定。按 $x$ 满足 $U_j^4(x)\ge T_j$ 的最大 $j$ 对 $\lambda$ 分组。组质量乘 $T_j$ 至多为 $S^+$ 内所有更大段均未通过 $U_h^3$ 门槛的点数。确实被计邻点 $y$ 均在 $S^+$，每个更大段的小盒移回 $x$ 仍在相应大盒内。固定 $y$ 后取离它最近的 $\lambda$ 正支撑点 $z_y$，若 $|x-y|\le4\cdot2^i$，则 $|x-z_y|\le8\cdot2^i$，故此 $y$ 的总费用至多 $(\mathcal J\lambda)(z_y)=1$。无一段通过的组用 $\lambda_x\le1$。将 (8) 代入，除去 $C_K E/\sqrt\delta$ 后的费用至多
$$
          q^{k/2}+L^{-D/2}
             + C \frac{P^3 b^4}{L}
                    \sum_{u=0}^{k-1}B^{4u}(q^{u/2}+L^{-D/2})
              \lesssim \frac{P^3 b^4}{L}.
$$
这里 $B^k\asymp\sqrt L$。这证明 (7)。

## 将容量用于普通桥

取小的固定长方体 $W\subset\{1\le x_1\le2\}\cap Q_2$，令 $w_+=\mathbf1_{RW}/\sqrt{R^3X_R}$，$w_-$ 为镜像，$w=w_++w_-$。普通桥与折叠真空独立。记其未归一质量为 $\Pi_{w_+w_-}$，在任意充分大的自由盒上取极限，路径两端按所写窗求和。由宏观下降纪录的轴向比较，
$$
               \lim_{\rm box}\Pi_{w_+w_-}(1)\gtrsim 1 .
$$
而 $\Pi_{ww}(1)\lesssim 1$。有
$$
       \overline{\mathbb E}\,\Pi_{w_+w_-}(\gamma\cap S\ne\varnothing)
           \lesssim_K \frac{P^3 b^7}{L}\frac E{\sqrt\delta}+o(1).
                                                                     \tag{9}
$$
事实上可放大到 $\Pi_{ww}$。为用[稀疏核的总和版本 (8)](shell.md#不需要行的最大值)，只需证
$$
              N=A_R |S|,\qquad
              Z=A_R\sum_{x,y\in S} A_{1\vee|x-y|}
$$
的期望至多为 $L$ 的固定幂。$N$ 已由 (6) 控制。对 $x,y$ 处的原始访问，在给定接合及其所在迹时，每处若有触面迹，触面总份额的条件均值至少为该点总接合数加一的倒数。不同点的单纯形条件独立，同点用 Jensen。总接合数大于 $L^2$ 的概率至多 $C e^{-cL^2}$，由[边重数指数矩](../../large-charge/shellpower.md)用于无源图即可。故
$$
   \overline{\Pr}(x,y\in S)
      \lesssim L^4\left(g_{2x_1}g_{2y_1}
               +G(x-y)G(x-\vartheta y)\right)+C e^{-cL^2},
$$
对 $S$ 允许的位置成立，$\vartheta$ 是镜面反射。这用[触面份额二访 (8)](../../sector/residue/fold-moment.md#保留误差的双访上界)。跨面轴值和跨面二点均至多 $C_K A_R L^C$，因跨面距离至少 $\delta R$ 而 $A_{\lfloor\delta R\rfloor}\lesssim\delta^{-3} A_R$。另有
$$
       \sum_{|v|\le2KR} A_{1\vee|v|}\lesssim_K L X_R,\qquad
       \sum_{|v|\le2KR} A_{1\vee|v|}G(v)\lesssim_K LP ,
$$
逐壳用 (2) 和倍增即可。代入 $Z$，使用 $R^3 A_R^2=D_R\lesssim P b$，得到所称的固定幂。故可固定充分大的 $c_1$，使 $N+Z>L^{c_1}$ 的例外概率为 $o(1)$。例外上只用普通桥总质量上界，其余用所引的 (8) 与 (7) 即得 (9)。

## 首次失败

在相同镜面取两份独立的折叠真空，另取从 $w_+$ 到 $w_-$ 的普通桥。沿桥依[生存试验 (6)–(7)](../../sector/fold.md#带参数的-simon-判据)用两份参数的乘积，最迟到面时必首次失败。离开 $Q_{KR}$ 的路径在盒上极限中的总质量至多 $C/K$，见[六个远面 (5)](../mirror/window.md#穿过窗口与绕开窗口)。先固定 $K$ 充分大。首停点深度不小于 $\delta R$ 时，普通桥必命中两份中的某个 $S$，故受两倍 (9) 控制。

剩余为深度 $0\le d<\delta R$ 的浅停。首点落在 $RW$，故必有入边。按[浅层差分](../../large-charge/foldcharge.md#浅层用差分)在该边切开，保留同面另一份参数的首段生存。对两端按窗求和，首段核的均值至多 $C\sqrt{A_R}(d+1)/R$，另一段核至多 $C\sqrt{A_R}$，失败均值为 $g_{2d}$。每层 $O_K(R^2)$ 个点，故总质量至多
$$
           C_K R A_R\sum_{d<\delta R}(1+d)g_{2d}
                         \lesssim_K E\sqrt\delta .
$$
最后用 (4) 的宏观上界和 $\delta^{-\eta}\lesssim 1$。固定充分小 $c_0$ 使此量也小于总质量下界的四分之一。因 $\delta=c_0 E^{-2}$，(9) 必须给
$$
                 1\ \lesssim\ \frac{P^3 b^7}{L} E^2
                     =\frac{P^5 b^9}{L}.
$$
这对任意充分大的 $L$ 成立，故 $P\gtrsim L^{1/5} b^{-9/5}$。由定义及泡图单调性得到 (1)。
