# 固定稀疏真角表可以超出临界数量

取[中面增长纪录](record.md)的同一非零全格距前提与记号，$1<q=2\Delta<3/2$，$a=a_R$，$T=\mathcal T_R=R^{\sigma+o(1)}\to\infty$。以下为研究推导，待复核。

## 结果

取固定 $4q/3<d\le3$，标准柱距两端至少 $cR$ 的中段内一张**确定的**点表 $S$。设 $N=\lceil T^\gamma/a^2\rceil$、$|S|\le N$，且满足[互异计数 (1)](distinct.md#结论)，即
$$
      \#\{j\in S:0<|i-j|_\infty\le l\}\le C N(l/R)^d
                                   \qquad(i\in S,\ l\ge1).
$$
可选固定 $\gamma,\eta>0$，使对所有这种点表，给出每点全部真实角度时有
$$
 \boxed{\quad
   \|\mathcal L_\alpha(s_S)-\mathcal L_0(s_S)\|_{\rm TV}
        \le C|\alpha|T^{(1-\eta)/2}+C e^{-R^\eta},\qquad
       \mathbb E|\mathbb E[F+G\mid s_S]|^2\le C T^{1-\eta} .
 \quad}                                                             \tag{1}
$$
$F,G$ 为两端角得分，$\mathcal L_\alpha$ 仍指共同旋转两固定端。特别在真中面上取任意互距至少 $c R/\sqrt N$ 的确定表，$d=2$ 即可。此时还可将第二项写为归一化[中面角得分](angle.md)的预测平方为 $O(T^{-\eta})$，整条[似然路径](orbit.md)的条件极限不变。与[随机取样](dense.md)相比，点数同阶而不需位置随机化。

## 去掉随机位置

写 $u=N a^2$、$l=R N^{-1/d}$。计数保证点距至少 $c l$。取 $q<b<3d/4$，设 $K$ 为零对角核，其余点对用
$$
                K_{ij}= C (u/N)(R/|i-j|_\infty)^b
$$
控制零场点积核 $G_{ij}$。则
$$
       \max_i\sum_j K_{ij}\le C u,\qquad
       \max_i\sum_jK_{ij}^2=o(1),\qquad
       (K^m)_{ij}\le (C u)^m/N\qquad(m\ge4).                        \tag{2}
$$
首式按距离二进求和即可。第二式至多 $C u^2 N^{\max(2b/d-2,-1)}(1+\log N)$，这里允许先固定 $\gamma$ 足够小。为说明第三式，可将 $b$ 增大到 $d/2<b<3d/4$，按距离小于 $|i-j|/2$ 的两端及其余距离二进分档，两次卷积至多
$$
         C(u^2/N)\big(R/\max(l,|i-j|_\infty)\big)^{2b-d}.
$$
平方行和至多 $C u^4/N$，故第三式成立。

现在用[平面重叠矩](scattered.md)的 $Z(S)$，把该文指数中的标量 $b$ 另记为 $v\in[0,4]$。有
$$
       \log Z(S)\le v^2\operatorname{Tr}W^2+
                                   C(1+u)^{C_1}T^{1-\delta}.        \tag{3}
$$
$W=c_1^2 G$，$c_k$ 的定义见[小方差输入](harmonic.md)。说明固定位置时的改动。小盒条件谐波上界仍可取 $w^2\le R^{-4\eta_0}$，$\eta_0$ 先固定为充分小的正数。于是只处理总次数 $m<N R^{-\eta_0}$。该文中每个方块编号改为一个确定点的编号。单纯二圈直接以实际 $G$ 积分，得到 (3) 的首项。见证树、短路、长路删边及候选点重合的估计都只用 (2)，无须取样平均。最后[式 (6)](scattered.md#未抽的实际路给阶乘增益)的互异点求和直接按[互异磁矩 (4)](distinct.md#结论)估计，
$$
      \sum_{i_1,\ldots,i_{2j}\in S\ {\rm 互异}}
               \mathbb E_h\prod_{\nu=1}^{2j}X_{i_\nu}
           \le (C N a)^{2j}\left[(j!)^{1-2\xi}+T^{2\theta j}\right].
$$
因为 $2j\le m$，适用条件均保留。$\theta=(1-\delta)/2$。这正是之前对随机位置所用的费用，余下长图计数与阶乘求和不变，得 (3)。

## 对角及真实得分

取
$$
      \lambda=l^{-q+\sigma(1-\delta)+\epsilon}
$$
作提升方差，$\epsilon$ 充分小。因 $l\ge R^{1-q/d-O(\gamma)+o(1)}$，它以正幂衰减且 $\lambda/w^2$ 以正幂增长，见[纪录的局部上界](record.md#临界数量与曲率增速的相容性)。在[增长剂量的对角扣除](dense.md#随机取样)中不需对 $S$ 取平均，只将重叠界换成 (3)。该处的行和、四次迹仍按 (2)，且 $\|\mathbf m\|^2\le C uT^{1-\delta}$。对剩下的一项，计数与二点正则变化给
$$
         \operatorname{Tr}G^2\le R^{o(1)}\left(u^2+N l^{-2q}\right).
$$
首项乘 $\lambda^2/T$ 后为 $R$ 的固定负幂。次项用 $N=R^{q+O(\gamma)+o(1)}$，得到
$$
       \lambda^2 N l^{-2q}/T
          \le R^{q(4q/d-3)+\sigma(1-2q/d)+O(\epsilon+\gamma)+o(1)} .
$$
当 $d\le2q$ 时前两项之和严格为负。$d>2q$ 时 $Nl^{-2q}$ 已由 $R^{o(1)}u^2$ 控制。取 $\gamma,\epsilon$ 充分小后，同一[旋转 Fisher 界](rotation.md)给出 (1) 首式。

还要把总变差界送到真值得分。取覆盖 $S$ 且距两端有固定比例间隙的完整柱段 $D$。其角度密度中与 $\alpha$ 有关的两因子是从固定端到 $D$ 最近层的配分函数，整体分母不动。由[角度曲率上界](../winding/angle.md#与固定端曲率比较)与[同截面比较](strength.md#同一批较短柱)，负对数的二阶导数至多为 $C T$。因此密度的二阶导数至少为 $-C T$ 乘原密度，且积分为零，$L^1$ 范数至多为 $2C T$。投到 $S$ 后同样成立。在首式取 $\alpha=T^{-1/2-\eta}$，以一阶差商估计零角导数，得 $S$ 上得分的一阶绝对矩至多为 $C T^{(1-\eta)/2}$。由[单侧得分的次高斯矩](visible.md#单侧真记录的角信息)，四阶范数至多 $C\sqrt T$，插值并减小 $\eta$ 得次式。

在 $d>2q$ 时甚至无须增长纪录的选择，只须 $T$ 为通常纪录。用 $1+\mathcal T_j\le C j$，在提升方差中取 $\sigma=1$，首项的负幂及所有其它估计不变。这里还未断言在真中面上每条无界纪录都可给出同样多的确定真角。
