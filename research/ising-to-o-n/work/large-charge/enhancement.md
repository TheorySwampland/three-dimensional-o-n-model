# 贯穿前段只损失有限增压时的后缀响应

取三维最近邻铁磁 XY 的 $\beta_\chi$。设 $T=\mathcal T_R$ 是长 $2R+2$、横截面 $[-4R,4R]^2$、侧面自由、两端全固定的相对角曲率，且为纪录。下文用有限环带读出原柱的大曲率所迫使的行为。写 $G$ 为全格自由零场点积，$X_d$ 为半径 $d$ 的立方体点积和，$Y_d$ 为同一盒中央坐标平面上的和，
$$
 B_R'=1+\sum_{j=1}^R G(je_1),\quad
 r=\lfloor R/16\rfloor,\quad Q_d=[-d,d]^3\cap\mathbb Z^3,\quad
 W=\langle\cos\theta_0\rangle_{Q_{\lfloor r/32\rfloor}}^+ .
$$
上标 $+$ 表示盒外全固定零角。齐次纵场 $h>0$ 的全格自由极限记为 $M,\chi=M/h,\xi,\rho=hM\xi^2,Q=hM\xi^3$，$\xi$ 采用[横向二阶矩长度](volume.md)。

## 结论

在 $D=Q_{4r}\setminus Q_r$ 上，内、外固定面各自等效的场记为 $u,v$，每条出界键贡献 $\beta_\chi$。置
$$
 D_*=\{z:3r/2\le|z|_\infty\le5r/2\},\qquad
 I=\{z:7r/4\le|z|_\infty\le9r/4\},\qquad w=h\mathbf1_{D_*}.
$$
对 $0<p_x\le1$，将普通键 $xy$ 改为 $\beta_\chi p_xp_y$，场 $a$ 改为 $p a$，记配分为 $Z_p(a)$。在 $a=u+v+w$ 取横向核 $K_p$。定义
$$
 \begin{aligned}
 U(p,z)&=\sum_y K_p(z,y)p_y v_y,\\
 P(p)&=\log Z_p(u+v+w)-\log Z_p(u+v),\\
 \Delta P(p)&=P(\mathbf1)-P(p)\ge0 .
 \end{aligned}
$$
$\nu$ 为[横向开路](layer.md)从 $u$ 到 $w$ 的归一化路径律，初始 $p=\mathbf1$。在终点 $z$ **取最后一个标记之前**读取参数 $p$。对任意固定 $\delta>0$，有 $c_\delta>0$，只要 $0<h\le1$、$R\rho(h)\le c_\delta T$，对充分大的纪录半径和全部 $1\le s\le r/32$ 有
$$
 \boxed{\quad
 Y_s\le C s^2(W+M)^2+
 \frac{C B_R'}{(hR)^2}
 \mathbb E_\nu\!\left[
 \mathbf1_{\{z\in I,\ \Delta P(p)\le\delta\}}\frac{U(p,z)^2}{p_z}
 \right].
 \quad}                                                               \tag{1}
$$
常数可依赖 $\delta$ 和模型。以前[单层截断 (3)](layer.md)用 $U(p,z)\le C p_z W$；这里保留同一条前段实际造成的后缀响应，并去掉全部增压损失过大的历史。

若另有 $Q$ 在零附近有界，取固定小常数 $a>0$，使 $hM(h)=(aT/R)^3$。对充分大的纪录值定义
$$
 \Lambda^2=\left(\frac{hR^3}T\right)^2
 \mathbb E_\nu\!\left[
 \mathbf1_{\{z\in I,\ \Delta P(p)\le\delta\}}\frac{U(p,z)^2}{p_z}
 \right].
$$
则对[单步谱降幅](exponent.md)的 $0<\eta<1/2$，
$$
 \boxed{\qquad
 \mathbb E_\nu\!\left[
 \mathbf1_{\{z\in I,\ \Delta P(p)\le\delta\}}\frac{U(p,z)^2}{p_z}
 \right]\ge c\frac{T^4}{R^2},
 \qquad T^{7-\eta}\le C R^{1-\eta}\Lambda^2 .
 \qquad}                                                              \tag{2}
$$
未削弱时在 $I$ 上有 $U(\mathbf1,z)\le C T/(hR^3)$，所以 $\Lambda$ 以未削弱图上的响应上界为单位。若在[单频率上界 (4)](frequency.md)的量级 $T\gtrsim R^{(1-\eta)/(4-\eta)}$ 上，则 $\Lambda\gtrsim T^{3/2}$，即使预先把 $\delta$ 固定得任意小也如此。若能控制 $\Lambda=O(1)$，则 (2) 会把幂次降为 $(1-\eta)/(7-\eta)$。本页未证这一控制。

## 从原柱到低损失历史

令 $K=K_{\mathbf1}$，$F_h=u^\mathsf T K v$，$A_h=u^\mathsf T K w$，$F_0$ 取 $h=0$。由[硬端分片比较 (3)](penetration.md)及[正场层 (4)](layer.md)的证明，
$$
 F_0\ge cT,\qquad 0\le F_0-F_h\le A_h\le\epsilon T .
$$
最后的 $\epsilon>0$ 可先任选，再将 $c_\delta$ 取得充分小。该比较先将原柱一端分成有界多个小片，分别补至环带固定端，再对 $w$ 分片用软硬混合扭角上界。因此允许在固定环带起步，且没有假设原柱横向平移不变。对 $z\in I$，去掉 $u$ 后将以 $z$ 为中心的半径 $32\lfloor r/256\rfloor$ 盒外全固定到 $v$，删去盒外软场。此处缩盒比较需要 $32\lfloor r/256\rfloor$ 的尺度。按[固定盒两次缩小 (2)](budget.md)，保留内部半径 $8\lfloor r/256\rfloor$ 的软场，得到
$U(\mathbf1,z)\le C T/(hR^3)$。

另记 $\mathbb P$ 为从 $u$ 到 $v$、仍在 $u+v+w$ 下的开路律，归一化为 $F_h$。在时刻 $n$ 记当前点 $z_n$、抽取标记之前的参数 $p^n$，最终停止后记 $p^{\rm end}$，包含停止点的最后标记。则有
$$
 \mathbb E_{\mathbb P}\exp\{\Delta P(p^{\rm end})\}=F_0/F_h.             \tag{3}
$$
事实上，[整条路的权重](deletion.md)中唯一随 $h$ 改变的是
$Z_{p^{\rm end}}(u+v+w)/Z_{\mathbf1}(u+v+w)$，两端的出发、终止权不变。乘 $e^{\Delta P}$ 恰将其改为 $h=0$ 的比值。每次降低某个 $p_x$ 时 $P(p)$ 不增。对 $p_x$ 求导，普通边项与原有硬场项均因增添 $w$ 后相应余弦均值不降而非负，新增软场项本身也非负。于是用 (3) 对 $e^{\Delta P}-1$ 作 Markov 估计，取 $\epsilon$ 足够小，有
$$
 \mathbb P\{\Delta P(p^n)\le\delta\ \text{对全部时刻成立}\}\ge7/8.
$$
该要求只控制软场带来的增压差，不要求删边造成的全部配分差有界。

## 改换终点前保留两个后缀因子

独立均匀选整数 $l\in[15r/8,17r/8]$，记 $F_l$ 为半径 $l$ 的立方体边界，$\tau$ 为其首达时刻。写
$$
 U_n=U(p^n,z_n),\qquad H_n=\sum_{y\in F_l}K_{p^n}(z_n,y)p_y^n .
$$
截至 $\tau$，$H_n/U_n$ 是非负鞅，因到达前两种终点都无原地停止项，下一步的公共权重相消，见[加权访问](mesh.md)。给定 $l$ 的初始期望为 $u^\mathsf T K\mathbf1_{F_l}/F_h$，再对 $l$ 平均至多为 $C A_h/(hR F_h)\le C/(hR)$。故以联合概率至少 $7/8$ 有 $H_n\le C U_n/(hR)$ 对全部 $n\le\tau$ 成立。

取 $d=\lfloor r/8\rfloor$。用[正场层 (7)–(8)](layer.md)的局部望远镜不等式，得到
$$
 Y_s\le C s^2(W+M)^2+C H_\tau+
 C\sum_{n<\tau:\,1\le k_n\le d}G(k_n e_1)H_n,\qquad k_n=l-|z_n|_\infty .
$$
具体地，围绕首达点只计留在半径 $d$ 的立方体内的路。初始时将此盒外固定，所得横向核下界用 $(G-(W+M)^2)/2$。每次降低出发点参数时只需付经过该点的路，若在局部盒外则不用付费，盒内按[单点删减 (3)](deletion.md)付 $C G(k_ne_1) H_n$。所有计入的点及首达点均在 $I$ 内。

在上面两个好事件的交集上使用该式，取期望后放宽为逐时刻的 $\Delta P(p^n)\le\delta$。对固定路径与时刻 $n$，它至多在一个 $l$ 上作为首达项，较早项按 $l$ 求和至多 $B_R'$。故
$$
 Y_s\le C s^2(W+M)^2+
 \frac{C B_R'}{hR^2}
 \mathbb E_{\mathbb P}\sum_{n:\,z_n\in I,\ \Delta P(p^n)\le\delta} U_n .
$$
最后将每个时刻的前段权记作 $d\gamma$，它包括 $u$ 的出发权。在 $\mathbb P$ 中该前段的未归一化权为 $d\gamma\,U_n$，故上式累加的是 $d\gamma\,U_n^2/F_h$。在 $\nu$ 中恰好在此时停止的未归一化权为
$$
 d\gamma\,h p^n_{z_n}\,\frac12\int_0^1
 \frac{Z_{p'}(u+v+w)}{Z_{p^n}(u+v+w)}\,ds ,
$$
其中 $p'$ 把当前坐标再乘 $\sqrt s$。积分因子一致离零，因只改一个点的有界相互作用。逐前段相加并用 $A_h/F_h\le C$ 得 (1)。这一换端不要求知道前段结束后的参数，且每个重复访问单独计重。

## 在两个尺度上代入

设 $Q\le C_Q$ 于零附近。由[零剩余刚度](../continuity/onset.md)与[主文 (7)](proof.md)有 $T=o(R)$，故上述选择的 $h$ 趋零。写 $b=R/(aT)$，则 $hM=b^{-3}$，$\xi\le C b$，$R\rho\le C_Q^{2/3}aT$。固定 $a$ 充分小即符合 (1)。由[混合扭角 (2)](arm.md)，在半径为 $R$ 的充分小固定倍数的盒上用场 $h$ 及纪录性，有
$$
 W\le M+C T/(hR^3)\le C M .
$$
由二阶矩界 $\chi\le X_{\lceil4\xi\rceil}\le C b^{2-\eta}$，且 $B_R'\le C$。滑动红外估计给 $Y_s\ge c s\chi/b^2$ 对 $s\le b$ 成立。取 $s=\lfloor\alpha b\rfloor$，$\alpha>0$ 足够小，$T$ 充分大时该尺度可用，且 $s^2(W+M)^2\le C s^2\chi/b^3$ 能被左边吸收。于是 (1) 中的期望至少为 $c h^2 R^2\chi/b=c R^2/b^4$。乘 $(hR^3/T)^2$ 再用 $h^2=b^{-3}/\chi\ge c b^{-5+\eta}$ 即得 (2)。

这里对 $\Delta P$ 的控制不能直接换成后缀响应的单调性。例如只有两个点 $i,j$，普通键 $J$，$v$ 在 $i$ 上强度 $t$，$w$ 在 $j$ 上强度 $s>0$，无其余场。则
$$
 \lim_{t\downarrow0}\frac{Z(v+w)}{Z(v)}\frac{(K_{v+w}v)_i}{t}
 =\tfrac12\big[I_0(s)-I_2(s)I_2(J)/I_0(J)\big].
$$
将两点差角先积分即得，$I_k$ 为修正 Bessel 函数。右侧在 $J=0$ 到任意 $J>0$ 都有严格损失。因此即使先乘增压比，也不能逐图用加边将后缀响应放大。这里仍须利用所抽前段的分布。
