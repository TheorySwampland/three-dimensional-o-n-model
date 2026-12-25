# 只在相距趋远的平行键上检验负二阶项

研究推导，待复核。三维最近邻零场 XY。与[稀疏删键](screen.md)相比，底图有一致正的键强下界，且只按深度改变第一方向的键强。取导的键形成匹配。即使这些键之间的非对角平方点积行和一致趋零，若有中间温带，其中一组的一阶响应在调低另一组时仍须出现无界的相对增长率。不假定临界指数存在。

## 结论

设 $\beta_\chi<\beta_c$。固定开温带内几乎每个 $\beta$，取[全格严格幂](../xy/endpoint.md)的 $1<p<3/2$，取
$$
    3-2p<d<1,\qquad w=\lceil C_0\log R\rceil,\qquad
    m=\lceil w^{d/3}\rceil .
$$
对每个充分大的二进 $R$，取自由盒 $\Lambda=Q_{R^2}$，$x=0,y=R e_1$。所有键强原为 $\beta$。取连续 $w$ 个切面，每个切面包含所有从深度 $j$ 到 $j+1$ 的键，$R/4\le j<3R/4$。把这些键的强度全部改成同一个 $s\in(1/20,\beta)$。切面位置和 $s$ 允许选取，$C_0$ 是充分大的绝对常数。

写 $P=x-y$，$F(J)=\langle C_P\rangle_J$，$C_P=\cos(\theta_x-\theta_y)$。对键集 $E$ 写 $D_E=\sum_{e\in E}\partial_{J_e}$。可以在上述切面中取两个非空不交键集 $E_1,E_2$，总集记为 $E$，相异两键最近端点的最大范数距离至少 $m$，使
$$
 \boxed{\begin{aligned}
    F(J)&\ge \tfrac12 F(\beta)\ge c_\beta R^{-3/2},\\
    D_E F(J)&>0,\qquad
     -D_{E_1}D_{E_2} F(J)\ \ge\ c_\beta w^{1-d} D_E F(J),\\
    \sup_{e\in E}\sum_{f\in E\setminus\{e\}}
       \sum_{a\in e,b\in f} G_J(a,b)^2
        &\le C w^{3-2p-d}=o(1).
 \end{aligned}}                                                       \tag{1}
$$
$F(\beta)$ 用未改动的盒子，$G_J$ 为当前盒的普通点积。最后一行可以把 $G_J$ 换成 $\beta_c$ 的全格自由点积，还可把平方改成略小的幂 $q$ 并将右侧换成 $C_q w^{3-pq-d}$，只须 $pq>3-d$。

因此在上述有限图中，若最后一行用全格零场平方点积的和小于某个固定正数，且 $F(J)\ge F(\beta)/2$，只需证明
$$
                  -D_{E_1}D_{E_2} F\le C_\beta D_E F                         \tag{2}
$$
即可排除开温带。允许右侧另乘 $(\log R)^\delta$，其中 $0\le\delta<2p-2$，只须选 $d<1-\delta$。已知的无重入即可补齐 XY 相图。下文未证明 (2)。[平行链例子](parallel.md)说明，必须用到小平方行和以外的结构。

## 一道薄层

未改动的自由盒在整个候选开温带有 $F(\beta)\ge c_\beta R^{-3/2}$。确实全格有[两点下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)。从全格普通链只留不出盒部分，质量在盒内不减，见[自由盒比较 (7)](../xy/inside.md#带根闭迹与内部二荷)。所去掉的质量至多是触及六个盒外坐标面的质量之和，每一项由[混合触面界](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)和位置比较至多 $C R^{-2p}$。

对未改图的共同强度求导，由 Ginibre，在每个开温带内的闭区间 $[a,b]$ 上
$$
        \int_a^b\sum_e\partial_{J_e}\log F(\beta)\,d\beta
                  =\log\frac{F(b)}{F(a)}\le C_a\log R .
$$
用 $(\log R)^3$ 作分母沿二进求和。对几乎每个 $\beta$，未改动时该导数和至多 $C_\beta(\log R)^3$。把容许的深度分成 $\gtrsim R/w$ 组各 $w$ 个连续切面，取总响应最小的一组，键集记为 $A$。记改动 $A$ 后的点积为 $f(s)$，则
$$
         f'(\beta)/f(\beta)\le C_\beta w(\log R)^3/R .               \tag{3}
$$

在 $s=1/20$ 时，$f(s)\le R^{-5}$。这里用[有理上界](../erosion/quartet.md) $\beta_c<0.4669$。取这批键中间的一道切面，先将该面所有穿边强度置零，两点断开。逐边恢复。该面任一端点 $u$ 与弱区的法向边界相距至少 $w/2-2$。在弱区内部，从任一点迈出一步的系数和至多
$$
                          2\beta+1/20\le0.9838 .
$$
这是[首次越界 (5)](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)的一点版本，非负边强图上到任意其它点的点积至多是各近邻到该点的点积乘各自的半边强后求和。对 $u$ 至任一外端迭代 $\lfloor w/2\rfloor-3$ 次，不触外端，总权至多 $C(0.9838)^{w/2}$。该界在整个恢复过程中一致。对每条恢复的键 $uv$ 有
$$
   0\le\partial_{J_{uv}}F\le
       \tfrac12\big(G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u)\big)
$$
由[四点配对](../../../ising-to-o-n/work/infrared/sharpness/bubble.md#闭迹损耗)。所以 $O(R^4)$ 条键的一阶积分给出所需小量，取 $C_0$ 足够大即可。

由 (3) 和 $f(1/20)$ 的界，如[一阶到二阶的中值论证](screen.md#从一阶到二阶)，在 $f(s)\ge f(\beta)/2$ 的一段内，沿强度降低，$f'(s)/f(\beta)$ 由 $R^{-1/2}$ 增到 $1/(4\beta)$。故存在内部一点使
$$
     -D_A^2 F\ge c_\beta w D_A F,\qquad
             D_A F\ge R^{-1/2} f(\beta)>0 .                         \tag{4}
$$
此后固定在该点。

## 用精确的两点抽样率处理二阶项的符号

置 $h_e=\partial_{J_e}F,\ M_{ef}=-\partial_{J_e}\partial_{J_f}F$。对所有 $e,f$，包括 $e=f$，
$$
                    M_{ef}\le 2\min(h_e,h_f).                       \tag{5}
$$
因 $Z^2h_e$ 为非负系数幂级数，见[能量协方差 (1)](../../../ising-to-o-n/work/embedding/energy.md#精确比较)。对 $J_f$ 微分并用 $\langle C_f\rangle\le1$，再交换两键。

把每条键按第一坐标较小的端点编号。在 $A$ 上作辅助图，编号距离不超过 $2m$ 的不同键相邻，最大度为 $D\asymp m^3$。取 $u=1/(4(D+1))$。可以抽一个独立集 $E$，使每个点入选的概率为 $u$，且每对不相邻的不同点同时入选的概率**精确等于** $u^2$。这一步是有限图的 Shearer 构造，给出证明。

对辅助图的任意诱导子图 $B$，记
$$
       Z_B^*=\sum_{I\subset B\text{ 独立}}(-u)^{|I|}.
$$
空图取一。归纳得 $Z_B^*>0$ 且每个 $v\in B$ 均有
$$
         Z_B^*/Z_{B-v}^*\ge1-1/(2(D+1)).
$$
事实上分是否取 $v$，比值为 $1-u Z_{B-N[v]}^*/Z_{B-v}^*$，其中 $N[v]$ 含 $v$ 及其邻点。后一个比值至多 $(1-1/(2(D+1)))^{-D}\le2$，因为逐点删邻点可用归纳假设。对每个独立集 $I$ 给概率质量 $u^{|I|}Z^*_{A-N[I]}$，$N[I]$ 是这些闭邻域的并。展开求和，包含指定独立集 $T$ 的质量为
$$
       \sum_{J\supseteq T\text{ 独立}}u^{|J|}
            \sum_{T\subseteq I\subseteq J}(-1)^{|J|-|I|}=u^{|T|}.
$$
取 $T$ 为空集、单点或不相邻点对即得。

选中的键再彼此独立公平分成两组 $E_1,E_2$。于是 $\mathbb E D_E F=uD_A F$。记 $e\sim f$ 为上述相邻关系，只对不同编号使用。精确抽样率给
$$
 \mathbb E[-D_{E_1}D_{E_2}F]
  =\frac{u^2}4
     \left(-D_A^2F-\sum_{e\sim f} M_{ef}-\sum_{e\in A} M_{ee}\right)
  \ \ge\ \frac{u^2}4(c_\beta w-2D-2)D_AF .                          \tag{6}
$$
求和按有序对。这里用 (4)、(5)，只从上控制被减项。$D=O(w^d)=o(w)$。所以存在一份选取使 $-D_{E_1}D_{E_2}F$ 严格大于 $c'_\beta u w D_E F$，因 $D_E F=0$ 时由 (5) 左侧不正，这一份必有 $D_E F>0$。分两组是为了在 (6) 只用对角项的单侧界。若把左侧直接换成 $-D_E^2 F$，则还会有 $(u-u^2)\sum_e M_{ee}$，没有在这里对该和给出充分的下界。

最后，以任一入选边为中心，距其 $l$ 至 $2l$ 内的其它入选边至多
$$
                  C m^{-3}\min(l^3,w l^2)\qquad(l\ge m).
$$
因为各编号的半径 $m$ 盒子互不交，且都在厚度 $w+2m$ 的带中。乘 $C l^{-pq}$ 并按二进距离求和，$2<pq<3$ 给上界 $C_q m^{-3}w^{3-pq}$。由自由增边及[全格严格幂](../xy/endpoint.md)，这就证明了最后一条。

## 只按一条键的角流平方改权

(1) 还强制出现一条指定键 $e$ 和一组远键 $B$。$e$ 与 $B$ 一起满足同样的间隔和行和界。记 $k$ 为物理 $x-y$ 有源流与独立真空流合计的无向 Taylor 重数。在给定 $k$ 的均匀 $x-y$ 定向中记有符号净流的条件均值为 $j_e(k)$。对 $h_e>0$ 用 $j_e(k)^2/k_e$ 将 $k$ 的律改权归一得 $\nu_e$，重数为零时该权取零。$n_f$ 记单份物理真空在 $f$ 上两个方向的 Taylor 总数。可以要求
$$
 \boxed{\begin{aligned}
      &h_e\ge R^{-14},\qquad 0<h_f\le h_e\quad(f\in B),\\
      &a_f:=2\mathbb E_0 n_f-\mathbb E_{\nu_e} k_f>0\quad(f\in B),
             \qquad \sum_{f\in B} a_f\ge c_\beta w^{1-d}.
 \end{aligned}}                                                       \tag{7}
$$

事实上[温度导数的平方表示 (1)](../../../ising-to-o-n/work/infrared/sharpness/flow.md#问题与结果)给 $Z^2 J_e h_e$ 正是把合计重数的未归一权乘 $j_e(k)^2/k_e$ 后的和。给定 $k$ 后该权因子不再含耦合参数。对 $f\ne e$ 取对数微分得
$$
       \frac{J_f M_{ef}}{h_e}=2\mathbb E_0 n_f-\mathbb E_{\nu_e} k_f .
$$
在 (6) 左侧先将 $M_{ef}\le0$ 的项去掉，只会增大。把每一正项交给 $h$ 较大的那条键，等号时按预定顺序打破并列。删去接收者 $h_e<R^{-14}$ 的全部项，由 (5) 及 $|A|=O(R^4 w)$，至多损失 $O(R^{-6}w^2)$。由 (4)、(6)，原期望至少是 $c_\beta R^{-2}w^{1-2d}$。故剩余正项的期望仍至少为 $c_\beta w^{1-d}\mathbb E D_E F$。先选一份抽样，再按接收者的 $h_e$ 作加权平均，取比值最大的一条 $e$，用 $J_f\ge1/20$ 就得 (7)。

这里两份真空的基线也不能改成一份。未改权时 $\mathbb E k_f=2\mathbb E_0 n_f+J_f h_f/F$，在基线上方。假设开温带要求在一条键上改权后，远处分离的许多键在基线下方产生发散的总亏量。另一方面每个 $a_f\le2J_f$。所得下界针对一批键的和，仍须排除改权后亏量远距离累加。
