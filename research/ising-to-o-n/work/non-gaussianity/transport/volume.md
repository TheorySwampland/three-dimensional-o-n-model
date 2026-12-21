# 在环带停止后控制按前缀选择的体积

**研究稿，待复核。** 取[起点快离](../clock/exit.md)中的临界自由 XY。在本页先只要求二进半径 $R$、普通上纪录及二荷合格性
$$
   X_s/X_R\le C_0(s/R)^{3/2},\qquad
   b_s/b_R\le C_0(R/s)^{7/4}\qquad (1\le s\le R),
   \qquad b_s^2=\langle z_0^2\bar z_{se_1}^2\rangle .
$$
置 $a=X_R/R^3,\ m_R=R^3 b_R,\ A=2+\max_{s\le R}X_s/s^{3/2}$，$\ell=1+\log A$。起点 $v$ 在 $Q_{R/4}$，终点 $w$ 满足 $2R\le|w|_\infty\le C_1 R$。允许任意端点混合。记 $\mathbb P$ 为普通桥概率，$T$ 为含重复访问的实际时间。固定格距先作有限自由盒计算，以下上界取穷竭上极限，几何比例与模型参数固定。

## 一次停止

存在一项不读终点的随机停止规则 $\tau$，必在首次到达 $\partial Q_{R/2}$ 之后或同时、首次到达 $\partial Q_R$ 以前或同时停止。停在到达步，未读本次时间。对任意此时选取的随机格点集合 $E\subset Q_{R/3}$，有
$$
 \boxed{\quad
       \mathbb E[T_E^{>\tau}/m_R]
            \ \le\ C\ell^{C_2}
                        \left(\mathbb E |E|/R^3\right)^{5/12}.
 \quad}                                                             \tag{1}
$$
取上极限时右侧也取上极限。允许 $E$ 依赖全部已读前缀和试验随机性。这里 $C_2$ 是固定有限常数。将 $|E|/R^3$ 换成上界 $\eta$ 时，还有
$$
 \mathbb E[(T_E^{>\tau}/m_R)^p]\le (Cp)^{Cp} A^6\eta^{5p/12},
                     \qquad p\ge4\ \text{整数}.                      \tag{2}
$$
同样的不等式可逐项以 $E$ 的实际体积归一，见下文。任意固定正比例的同心内外盒也可用，只须保留启动位置与终点的相应间隙。

### 前缀的总质量

在 $Q_R$ 六个格面各取两份[独立折叠](../../sector/fold.md)，在 $Q_{R/2}$ 内部把生存参数改成一。在每次到达时独立按这些参数试验，首个失败即停。至迟到外盒面必停。按[时间切口](../competition/stop.md#连续时间与改换终点)，固定起点 $v$，存在不含终点的未归一化前缀测度 $\nu_v$，包含试验及选择概率。在已停处 $u$，后段的质量为 $p_u p_w G^p_{uw}$，其中 $p$ 是剩余半径。因而
$$
              \int p_u p_w G^p_{uw}\,d\nu_v=G_{vw},
                   \qquad \int d\nu_v\le C A^6 .                    \tag{3}
$$
第一式在有限盒取相应二点。第二式甚至不依赖后段有效传递到终点的大小。

为证第二式，在失败入边 $z\to u$ 切开。按致停的面和副本分项。保留同一面另一份的生存直到 $z$，其余生存因子去掉。致停点距此面深度为 $d$，第一份的平均费用至多 $g(2d)$，其中 $g(n)=G(0,ne_1)$。前段未归一质量包括入边的 $\beta_\chi/2$，其余正是 $v$ 到 $z$ 的普通链，带剩余生存试验。由[生存核比较 (7)](../../sector/fold.md)可将其余生存吸收到耦合后求和。在 $d\le R/8$ 时，$z$ 的固定小比例邻盒落在已激活区，故[局部吸收 (4)](../../large-charge/outerstop.md#一块平面附近的局部吸收)给出
$$
      C A^4 a \left((d+1)/R\right)^{3/4}.
$$
所引页中取 $h$ 为 $R$ 的充分小固定倍数，$|v-z|\ge 8h$，局部折叠在 $z+Q_{2h}$ 没有改动。对 $d>R/8$ 则直接用 $G_{vz}\lesssim a$。各层入边至多 $CR^2$ 条，$g(2d)\lesssim A(1+d)^{-3/2}$。浅层总和至多
$$
 C A^5 a R^{2-3/4}\sum_{0\le d\le R/8}(1+d)^{-3/4}
                          \le C A^6 ,
$$
其余至多 $C A^2$。固定 $R$ 仅有有限位置，辅助折叠的盒可任意取大，或取其有限参数边缘的极限。这就给出 (3)。

### 集合在切口确定

给定前缀后，在改图上对任意 $E$ 用[有限桥任意集合 (3)](../../large-charge/finitebridge.md)，因为相对时间改回绝对时间只会缩小，而每次停留不超过一。取 $s=\lceil |E|^{1/3}\rceil$，非空时该文的平滑二荷核满足
$$
       s^3 b(s)\lesssim s^3 (R/s)^{7/4} b_R
                    \lesssim m_R (|E|/R^3)^{5/12}.
$$
这里用 $E\subset Q_{R/3}$，因而 $s\le R$ 于充分大 $R$。又有 $g(\lfloor|u-w|/(Cp)\rfloor)\lesssim p^3 a$，因 $|u-w|\ge R$、$g(l)\lesssim X_l/l^3$ 及 $a\gtrsim R^{-3/2}$。$p$ 在这两式作矩次数，与半径向量分开读。故
$$
 \mathbb E\left[
      \left(\frac{T_E^{>\tau}}{m_R}
                 (|E|/R^3)^{-5/12}\right)^p\right]
            \le (Cp)^{Cp}A^6,                                       \tag{4}
$$
空集时读零。确实将后段未归一质量的矩上界对 $\nu_v$ 积分，再除以 $G_{vw}\gtrsim a$，即可由 (3) 得到。此处没有先除以可能很小的 $G^p_{uw}$。取 $p=\lceil 4+6\log A\rceil$，对 (4) 和集合体积作 Hölder，$5p/[12(p-1)]\le1$，即得 (1)。若使用任意 $3/2<\rho\le7/4$ 的二荷合格性及[有限桥](../../large-charge/finitebridge.md)中固定的平滑指数，以上 $5/12$ 亦可换成 $1-\rho/3$。

## 对起点快离的推论

在[起点快离](../clock/exit.md)的磁链假设下，再取满足本页两个上纪录条件的列，$f^\delta,g$ 及 $D,\ L,\ m$ 都按该文。记 $d_R$ 为[前缀损失](../speed/prefix.md#有限盒和统一窗口)中覆盖全部支撑的固定倍率大窗的四阶亏损。若
$$
                          \ell^{C_2}d_R^{5/12}\longrightarrow0,       \tag{5}
$$
则在该文允许的 $\delta\downarrow0$ 上有
$$
 \boxed{\quad
 \lim_{\epsilon\downarrow0}\limsup_{\delta\downarrow0}
          \limsup_R \Pi_{f^\delta,g}
       \left\{T_{D,\mathrm{lat}}^{<\sigma}\le\epsilon m\,m_R\right\}=0 .
 \quad}                                                             \tag{6}
$$
$\sigma$ 为该文首次出大盒的步，$T_{D,\mathrm{lat}}^{<\sigma}$ 为此前在 $RD$ 的未缩放时间。未假设任意内外穿越具有同一结论。

在[换终点证明](../clock/exit.md#切换成近终点)中用 $\tau$ 代替 $\sigma$。对近端至近端的六面估计，只须已走到 $\partial Q_{R/2}$，于是仍得该文 (3)，常数一致于小 $\delta$。$E=U_\tau(c)$ 的体积满足 $\mathbb E|E|/R^3\lesssim_\delta d_R$，因为未削弱的势至少为 $2c$，而接在任意前缀后的全窗二点损失至多为整条链的损失。按[前缀损失 (2)](../speed/prefix.md#同时覆盖全部前缀的损失)直接取期望。故对每个固定 $\delta$，(1)、(5) 给 $T_E^{>\tau}/m_R$ 的期望趋零。由于 $\tau\le\sigma$，在该文的 (3) 先固定 $t=c$，再依次送 $R\to\infty,\delta\downarrow0,\epsilon\downarrow0$ 即得 (6)。

(5) 是附加的收敛速率条件。仅由磁高斯反设已知 $d_R\to0$，而 $\ell$ 可能趋于无穷。
