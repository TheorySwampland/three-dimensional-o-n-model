# 混合三荷在任意小二荷比上的反射上界

**研究推导，待复核。** 取[两头小窗](window.md)的三维最近邻球面、偶周期磁化率端点、W 及二进可积牛顿纪录 $r\ll t$，$t g_t/(r g_r)\to1$。先送热力学极限，固定有限 $N\ge3$。记
$$
     c_a=\frac{b_a}{\sqrt2 g_a},\qquad
     x_a=\frac{c_a}{c_r},\qquad g=g_t,\quad x=x_t .
$$
下文 $x$ 始终指格上值，允许趋零。内窗 $p_r$ 为非负光滑紧支概率母窗在 $r$ 级的格点概率，$U=z_0/\sqrt g,\ P=z_{p_r}/\sqrt g$。取
$$
        D=U^2,\qquad M=\frac{U^2 P}{c_r x^2}.
$$
这里 $M$ 是一枚真二荷和同号小窗，未用同点三荷的单位或纪录。

## 结论

在任何离原点正比 $t$ 的坐标反射面 $\Sigma$，
$$
          \boxed{\qquad
            \|UP\|_\Sigma\lesssim x,\qquad
            \|M\|_\Sigma\lesssim1 .
          \qquad}                                                   \tag{1}
$$
取 $A,B,C$ 为普通正磁腿 $z_j/\sqrt g$，位置均距原点正比 $t$。可取固定个数母窗下的非负混合。则
$$
   \boxed{\quad
        0\le\langle M\bar A\bar B\bar C\rangle\lesssim1,\qquad
        \|M\bar A\|_\Sigma+\|M\bar A\bar B\|_\Sigma\lesssim1 .
       \quad}                                                       \tag{2}
$$
后一式只要求 $A,B$ 同原点在镜面一侧且各离镜面正比 $t$。两式均允许重复同一枚腿。

因此有共同常数界的非负系数 $q_t$，使任意固定三枚这样的普通反腿在互相分离时满足
$$
     \boxed{\quad
      \langle M\bar A\bar B\bar C\rangle
           =6q_t G(a)G(b)G(c)+o(1),\qquad G(a)=|a|^{-1}.
     \quad}                                                         \tag{3}
$$
其中 $a,b,c$ 是按 $t$ 定标的三个位置。也允许离原点正距的光滑母窗，包括同窗三次，此时把相应的 $G$ 换成各自的中心势。可以固定紧支在 $(2,3)^3$ 的光滑非负母窗 $\phi$，$(G*\phi)(0)=1$，取
$$
       h_t(j)=\frac{\phi(j/t)}{t^3g_t},
       \qquad q_t=\frac{\langle z_0^2 z_{p_r}\bar z_{h_t}^{\,3}\rangle}
                              {6c_r x_t^2}.
$$
若另有 $s\gg t$ 为可积牛顿纪录，$s g_s/(t g_t)\to1$，则
$$
    \boxed{\qquad
         \frac{\langle z_0^2 z_{p_r}\bar z_{h_t}^{\,2}\bar z_{h_s}\rangle}
                              {6c_r x_t^2} = q_t+o(1) .
          \qquad}                                                   \tag{4}
$$
这里的 $o(1)$ 无须除以 $q_t$。这几式尚未证明在 $x_t\to0$ 时 $q_t\to0$。

## 一枚同号近腿

撇号表示镜像位置，不含复共轭。由普通 Wick 上界，
$\|U\|_\Sigma\asymp1,\ \|P\|_\Sigma\lesssim1,\ \|D\|_\Sigma\asymp c_t$，末式使用二荷牛顿核。
对双腿 $UP$ 用刚性平移，先把两枚腿同时平移至多 $r$，再对 $U'P'$ 独立作同样的平移。由于双腿同号，其任意同侧近镜反射范数有普通 Wick 常数上界。[空带微分](../../continuity/prediction.md#跨空带的微分)给
$$
 \left|\langle UP\overline{U'P'}\rangle
     -\langle (UP)_{\ell}\overline{(U'P')_{m}}\rangle\right|
                     \lesssim r/t,\qquad |\ell|,|m|\le r .
$$
将两份平移各自在格球内均匀平均。每份的联合权由 $C r^{-6}$ 上控且两枚腿都在同一座固定倍 $r$ 盒内。故平均后的矩至多为两端固定光滑正包络各自平方的相关，乘固定常数。用[两头小窗 (1)](window.md#结论)给出 $O(x^2)$。又 $x\gtrsim (r/t)^{\rho-1}$，$1<\rho<3/2$，由[同页 (4)](window.md#真实外标签的替换)的同一比较可知 $r/t=o(x^2)$。得 (1) 首式。

在 $U\bar U'$ 背景上对 $U,P,\bar U',\bar P'$ 用[四标签三角](../../large-charge/labelexchange.md#三角不等式)，再用反射 Cauchy，
$$
    \|U\|_\Sigma\|U^2 P\|_\Sigma
     \le\|D\|_\Sigma\|UP\|_\Sigma+
                   |\langle D,UP\rangle_\Sigma|
     \lesssim c_t x=c_r x^2 .
$$
这证明 (1) 后式。

## 三枚反腿

下文以 $C_0$ 表物理期望。对上述普通点有
$$
       C_0(D\bar A\bar B)\lesssim c_t,
$$
两点另有正间隙时也有相应的下界。分别由[远近腿上界](../twoplane/regular.md#结论)及[分离磁链](../tensor/apply.md)即可，后一式允许按光滑非负窗平均得到正底。

记 $Q(A,B,C)=C_0(M\bar A\bar B\bar C)$。若三枚点与原点可由一张坐标面在 $t$ 级正间隙隔开，直接用 (1) 及普通三腿的反射范数即可得常数上界，因为同号三腿在反射平方内每一配对都须跨面。对一般情形取一枚普通辅助窗 $H$，支在 $(2,3)^3$ 内的固定小球中，格上总权为一。用 $M\bar A\bar B\bar C$ 与 $D\bar H^2$ 作[保留背景的标签交换 (3)](charge.md#任意标号同时换表)，冻结 $D$，移动 $P$，得到
$$
             Q(A,B,C)\lesssim Q(A,H,H)+Q(B,H,H)+Q(C,H,H).
                                                                    \tag{5}
$$
确实每一项要乘的二荷比形如 $C_0(D\bar B\bar C)/C_0(D\bar H^2)$，均有上界，$M$ 的正常数分母保持在含 $P$ 的一表中。

对于 $Q(A,H,H)$，取 $A$ 的最大模坐标及符号，在该带号坐标和另一根正坐标同时有正底的小球中取辅助窗 $J$。同一 (5) 将它上控为 $C[Q(A,J,J)+Q(H,J,J)]$，都适用首个情形，且所用 $J$ 只有有限种。故 (2) 的矩界成立。

## 一枚或两枚反腿的范数

对 $J=U'$ 有
$$
                     Q(A,J,J)\lesssim c_t .                         \tag{6}
$$
若 $A$ 与 $J$ 同在隔开原点的远侧，按上节反射，改用 $\bar J^2$ 所代表的一枚真二荷与一枚同号磁腿的联合反射范数 $O(c_t)$。确实可直接用四标签三角，在 $J\bar J'$ 的背景上加两枚 $J$、$J'$ 的相应符号及一对普通腿，用反射 Cauchy 给出同一界，这里 $J'$ 指辅助镜面下的像。

一般情形取 $W$ 为与 $J$ 同在隔开原点的远侧的普通窗，与 $J$ 留正间隙。将 (6) 左边配 $D\bar J\bar W$，冻结 $D,\bar J$，移动 $P$。因 $C_0(D\bar J\bar W)\asymp c_t$，
$$
    Q(A,J,J)
       \lesssim c_t Q(A,J,W)+ Q(J,J,W)
       \lesssim c_t.
$$
第一步用了 $C_0(D\bar J^2)\asymp c_t^2$ 和前节的一枚真二荷界。

在 $D\bar J^2$ 的背景上加 $P,\bar A,\bar P',A'$，用四标签三角得
$$
    \|D\|_\Sigma\|M\bar A\|_\Sigma
       \le\|M\|_\Sigma\|D\bar A\|_\Sigma+Q(A,J,J).
$$
两侧的 $\|D\|_\Sigma,\|D\bar A\|_\Sigma$ 都与 $c_t$ 同阶，后者的上界用相离表，下界同 $\bar J$ 配对用分离磁链。这证明第一份反射界。

再添 $\bar B$。在 $D\bar A\bar J^2 A'$ 的背景上同样交换，得
$$
 \begin{aligned}
 \|D\bar A\|_\Sigma\|M\bar A\bar B\|_\Sigma
     &\le \|M\bar A\|_\Sigma\|D\bar A\bar B\|_\Sigma+E,\\
 E&=C_0(M\bar A\bar B\bar J^2 A').
 \end{aligned}
$$
这里 $\|D\bar A\bar B\|_\Sigma\lesssim c_t$，因为每个同侧普通点与真二荷之间保持间隙，同侧普通点彼此同号。两普通点允许很近时也可直接用[反射平方的同一腿幂次上界 (8)](../reconnect/tower.md#给反射词加一根中间尺度的磁腿)，取 $A+B$ 的二次并使用刚才的 $\|D\bar A\|,\|D\bar B\|$ 上界。

仍将 $E$ 配 $D\bar J\bar W$，可使 $W$ 另与 $A'$ 留正间隙。冻结 $D,\bar J$，移动 $A'$，伙伴只可能是 $\bar A,\bar B$ 或 $\bar J$。于是 $E$ 至多为以下三项之和的常数倍，
$$
     \frac1{c_t}
      \begin{aligned}[t]
       \big[&Q(B,J,J)C_0(D\bar J\bar W\bar A A')
                    +Q(A,J,J)C_0(D\bar J\bar W\bar B A')\\
             &+Q(A,B,J)C_0(D\bar J^2\bar W A')\big] .
      \end{aligned}
$$
普通点 $A'$ 与 $J$ 有间隙，且 $A,B$ 都与 $A'$ 有间隙。可使辅助窗 $W$ 也与表内各点有间隙。前三个 $Q$ 用 (6) 及 (2) 的矩界，三个 $C_0$ 依次为 $O(c_t),O(c_t),O(c_t^2)$，仍是相离表。故 $E\lesssim c_t$，完成 (2)。

## 远端单极

对 $Q(A,B,C)$ 在三个位置和原点互离的紧集上取极限。由 (1)–(2)，在任一坐标空带中分开诸位置时，两边在该面的反射范数都一致有界。特别是只把一枚普通点单独分出时，另一侧恰用两枚反腿的估计。普通点一侧的反射范数由同号的普通上界给出。移动 $M$ 时 $p_r$ 随原点同移。

按[任意点数的外露传播](ordinary.md#任意点数的外露传播)及[正调和函数的单极](../replica/pole.md#分离核及普通点的极)，可取局部一致的子列极限，且每个普通点变量在互离区域内调和。具体地，沿空带移动一组位置的等度连续性由两侧反射范数和[空带微分](../../continuity/prediction.md#跨空带的微分)得到。外露普通点在小球上用 Laplace 磁窗测试，因其反射范数趋零而有均值性；若受别的点阻挡，沿外露点位移的解析性传回均值性。趋于无穷远时，将这一点单独隔开，其反射范数是 $O(|a|^{-1/2})$，其余点的反射范数在近面有界，其后用转移收缩。因此极限在无穷远消失。

由 (2) 的第一式，普通点之间的对角线不构成奇性。所以每个变量只在原点可能有奇点。非负调和及无穷远消失给出原点牛顿势的常数倍。依次用于三个变量即得 (3)，同窗积分由 (2) 的常数上界直接得到。

对 $\bar z_{h_t}^{\,2}$ 加一枚更远腿，考虑
$$
                      M\,(\sqrt g\bar z_{h_t})^2 .
$$
它净荷为一，六张远出支撑固定正距的坐标面反射范数均由 (2) 控制。由 (3) 得在相应的固定大球外，近端极限核恰为 $6\lim q_t$ 倍牛顿势。按[一根腿放到更远壳](contract.md#一根腿放到更远壳)，有相同的外端单极系数，故 (4) 成立。
