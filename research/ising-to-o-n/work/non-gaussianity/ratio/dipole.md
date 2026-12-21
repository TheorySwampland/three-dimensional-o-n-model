# 停止后保留一个活动端的多枚小偶极

**研究稿，待复核。** 三维最近邻临界自由 XY。沿用[停止的两个小偶极](../clock/dipole.md)的 $C,F,U,\nu_a,\mathcal P$ 及标签约定。这里不假设 W，也不排除纯接触子列。先在有限自由盒内作普通桥和换向，所有上界用全格自由态。记 $g_s,b_s$ 为全格一荷轴值和二荷轴值的平方根两种单位，即
$$
  g_s=G(se_1),\qquad b_s=\sqrt{K(se_1)},\qquad
  \widehat b_s=\max_{1\le r\le s}(r/s)^\rho b_r,\qquad 3/2<\rho<2 .
$$
距离用最大范数。$\widehat b_s$ 与[短移 (1)](../../large-charge/shortshift.md)中的平滑量同阶，取 $\eta=\rho-3/2$。对 $r\le s$ 有 $\widehat b_s\le\widehat b_r\le(s/r)^\rho\widehat b_s$，由 $b_s$ 单调直接得出。

## 结论

固定偶数 $m\ge 2$，取 $a,t$ 为原起点和预定终点。普通桥从 $a$ 开始，按[到达步停时](../clock/active.md#截止到任一前缀)停下，$u$ 为活动点。可附加随机性及筛选，规则中可用固定参数 $t$，未读此次时间及是否终止。停下时在某个固定 $N$ 点区域内选择随机集合 $\mathcal D$，$|\mathcal D|\le n\le N$。要求 $\mathcal D$ 中各点距盒外及已读步列 $\mathcal P$ 均至少 $C_1s$，$s\ge1$ 为整数。取 $l\ge C_m s$，撇号表示只取 $a,t,x_1,\ldots,x_m$ 两两相隔至少 $l$ 的组。令
$$
  L=\lfloor l/512\rfloor,\quad M=g_s,\quad A=g_L,\quad
  Q=\max\{\widehat b_s/M,\widehat b_L/A\}.
$$
$C_1$ 为充分大固定数，$C_m$ 可随 $m$ 取大。对任意 $\epsilon_i=\pm1$ 且 $\sum_i\epsilon_i=0$，
$$
 \boxed{\quad
 \int\sum_{x_1,\ldots,x_m\in\mathcal D}'
       C\left(t-u+\sum_i2\epsilon_i x_i\right)\,d\nu_a
          \ \lesssim_m\ Q^m A^{m+1}N^2 n^{m-2} .
 \quad}                                                             \tag{1}
$$
去掉对 $\mathcal D$ 的全部距离要求，仍可用 $Q=1$ 和 $A=g_{1\vee L}$，保留撇号。后一个版本直接用普通 Wick 上界，含 $u$ 的一对留到积分后估计。

(1) 适合固定大 $m$。其要点是只有两枚位置可能要在积分前保留，余下 $m-2$ 枚可以先用 $n$ 计数。$m=2$ 时原[两偶极 (8)](../clock/dipole.md#对同一停时的总量)另有节省。

## 近腿及跨中心的界

对各中心 $x_i$ 取 $v_i=x_i+se_1$。到 $x_i$ 或 $v_i$ 的腿称在该中心。$t$ 也可以单独作为一个没有辅助点的中心。由[逐点尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)及[未削弱小盒的下界](../clock/dipole.md#两点各有一小段未削弱)，
$$
     A/M\lesssim s/l,\qquad F_{x_i v_i}\asymp M .
$$
以下跨中心上界可先把图放大到全格。普通对至多 $C A$。二荷 $2x_i$ 接两根异号普通腿，若两根都在其它中心，三点至多 $C Q A^2$；若一根在 $v_i$，另一根在其它中心，至多 $C Q M A$。这两式用[短移 (1)](../../large-charge/shortshift.md)，较远腿至少长 $l-s$，较近腿分别用 $\widehat b_L,\widehat b_s$。

两中心各有一根本地腿时，
$$
       C_\infty(2x_i-v_i-2x_j+v_j)
                \lesssim\widehat b_s^2 A\le Q^2 M^2 A.              \tag{2}
$$
这是[最长边估计](../../large-charge/finitebridge.md#在最长边断开欧拉路)的六点部分。核实任意上述 $\rho$ 的使用。依[两侧反射 (5)](../../large-charge/eulermoment.md#两个尺度不同的反射范数)在两端取镜面，设反射中心距 $d\asymp |x_i-x_j|/2$。关于一侧的反射平方范数至多
$$
     \frac{b_d^2}{g_d}\big(g_d g_{d-2s}+M^2\big)
                   +\frac{H_{v_i,\vartheta x_i}(x_i)^2}{g_d}.
$$
第一项用[方向荷比 (2)](../../large-charge/directionalratio.md)及[平滑荷比 (1)](../../large-charge/chargeratio.md)得 $b_d^2/g_d\lesssim A(\widehat b_s/M)^2$。这里普通平滑量在 $s$ 处至少是 $c g_s$。第二项先用短移得 $H\lesssim\widehat b_s g_{d-s}$，再用轴向对数凸性 $g_{d-s}^2/g_d\le g_{d-2s}\le A$。对侧相同，双面反射得 (2)。

## 交换时让活动端始终留在主表

对每个中心取任意方向的小偶极 $D_i=b_i'-a_i'$，两个点是 $x_i,v_i$，记 $B_I=\sum_{i\in I}D_i$。在本节用
$$
                 L^I_{rs}=C(B_I+r-s)/C(B_I)
$$
表示加两腿的比，$s$ 在下标中代表点。若 $i\notin I$ 则 $L^I_{b_i'a_i'}\gtrsim M$。若 $r,s$ 分属不同中心 $i,j$，要求 $i\in I$ 时 $r=b_i'$，$j\in I$ 时 $s=a_j'$，则
$$
                     L^I_{rs}\lesssim_m A Q^{|I\cap\{i,j\}|}.        \tag{3}
$$
普通端 $t$ 永远不在 $I$ 内。这里 $p_t$ 可能小于一，按外腿保留。

这是[行和归纳 (6)–(8)](../../embedding/association/harmonic-row.md#加入任意多其它偶极)的固定端数版本。只含两端自己的背景时，分子用上一节的普通、三点或六点界，分母至少 $c M^{|I|}$。一般按背景大小同时归纳。去掉 $k\in I$ 得 $J$，由[四腿交换 (3)](../../xy-threshold/power-window.md#两种开迹比较)，
$$
        |L^I_{rs}-L^J_{rs}|
             \le L^J_{r a_k'} L^J_{b_k' s}/L^J_{b_k'a_k'} .
$$
先证本地腿的下界，从空集加入各个其它偶极，累计误差 $O_m(A^2/M)$，由 $s/l$ 足够小吸收。这也保证本级所有分母的下界。对跨中心式，若存在无关的 $k$，去掉它的误差至多 $C_m A^2 Q^{|I\cap\{i,j\}|}/M$，由此得 (3)。外腿半径因子在交换前后相同，允许零值用连续性。

现在主表 $P$ 初值为 (1) 中的荷表。只选**负二荷** $-2x_i$ 操作，取
$$
          B_I=-x_i+v_i+\sum_{j:\,\text{当前正二荷}}(x_j-v_j).
$$
正二荷中心的辅助点允许已有一枚负腿。按[主表换向 (9)](../../embedding/association/harmonic-row.md#去掉二荷)先在差中消掉每个背景中心的一对标签，以及已有辅助点负腿和背景相应标签。指定 $-x_i$ 剩下的一腿，交换后
$$
               C(P)\le\sum_z C(P+x_i-z)L^I_{z x_i}.
$$
目的地是余下正标签，故活动端 $-u$ 始终不动。普通端即使同址也按标签保留，未要求 $u$ 在哪一处。共有三种情况。

* $z$ 是 $t$ 或某一普通正中心，系数至多 $C_m Q A$。
* $z=x_j$ 是正二荷中心，系数至多 $C_m Q^2 A$。
* $z=v_j$ 属于尚无辅助腿的正二荷中心。主表在该处添一枚 $-v_j$。取 $J=I\setminus\{j\}$，系数 $L^J_{x_j x_i}/L^J_{x_j v_j}\lesssim_m Q A/M$。

一个负二荷被换后只剩一枚负普通腿。辅助点若已有负腿，中心从二荷变普通或消失时，该辅助腿仍可保留。以 $d$ 记剩余二荷数，$e$ 记普通腿数（含辅助腿和 $-u$），$j$ 记现有辅助腿数。置
$$
                 w(P)=Q^d A^{d+e/2}(M/A)^j .
$$
上述三种变换使新旧权比分别为 $1/(Q A),1/(Q^2 A),M/(Q A)$，恰抵消各自的系数。每步使负二荷少一，项数只依赖 $m$。

## 末项和求和

当没有负二荷时，用[真空交换 (3)](../../large-charge/dipole.md#输入和交换)依次抽取正二荷的两根负伙伴，每次留一个 $U$ 因子。负腿此时全为普通标签，故未抽出的正二荷都保持完整。余下普通腿按 Wick 配对。除了唯一含 $-u$ 的一个因子，普通对付 $A$，三点付 $Q A^2$，每用到一根同中心辅助腿可再付 $M/A$。由此全部费用不超过 $C_m w(P)$，其中含 $-u$ 的因子暂按将 $u$ 换成 $a$ 后的同样标准预留。换成 $a$ 后它至少有一根跨中心的腿。

实际保留的因子只能是 $F_{uz}$ 或 $U_x(u,z)$，涉及的标记坐标至多两个。对每种固定的标签选择，先对余下坐标逐样本计数。若所留因子用到 $j'\le2$ 个坐标，则费用至多 $n^{m-j'}$。去掉所留坐标的集合限制，保持这些坐标和 $a,t$ 的原分离条件。由[换终点 (7)](../clock/dipole.md#对同一停时的总量)
$$
      \int F_{uz}\,d\nu_a\le G(a-z),\qquad
      \int U_x(u,z)\,d\nu_a\le U_{x,\infty}(a,z) .
$$
故预留的费用足够。所留坐标最多 $N^{j'}$ 种，$N^{j'} n^{m-j'}\le N^2 n^{m-2}$。初值 $w(P)=Q^m A^{m+1}$，得 (1)。全程没有除以活动端到预定终点的剩余二点。
