# 角时间二点的小正阶与独立抽取的删键簇

研究推导，待复核。以下给[固定图普通点积的负矩](island.md)增加一层角时间取样。这里先处理小正阶的平均，随后在[角时间的负矩](axis.md)中使用。取正紧强度区间 $[s_-,s_+]$，常数可依赖这个区间。图为三维最近邻零场 XY，允许去掉任意键。对保留图 $H$，记 $P^H_s$ 为每条保留键普通强度为 $s$ 时的[真空角时间律](../xy/cable.md#先读角时间)，$u_e=e^{-\tau_e/2}$，$G^H_u$ 是给定这些时间后用圆周热核所得的自由点积。固定 $x,y$，令
$$
       T_{s,m}(H)=\mathbb E_{P_s^H} G^H_u(x,y)^m,\qquad 0<m\le1 .
$$
有限图中不同分支间取零。对无限图用有限自由穷竭，图的增大同时使 $u$ 的律与给定 $u$ 后的点积增大，见[增大图](../xy/quenched.md#先验条件尾与增大图)。故 $T$ 也单调，极限等于无限时间表上自由核的同一矩。具体可先固定小盒读点积，送抽时间的图增大，再放开小盒，两个极限交换用单调性。

## 结论

取任一有限自由立方盒 $\Lambda$，边长至少一条键。用[连通键集的独立抽取](island.md#独立抽取连通键集)的有限集合 $\mathcal L$ 及乘积律 $\mu_b$。$X\subseteq\mathcal L$ 是所选的一批连通键集，$H_X$ 在盒内去掉其中的全部键。存在 $b_*>0$ 和 $C<\infty$，使
$$
 \boxed{\quad
   \mathbb E_{\mu_b}T_{s,m}(H_X)\ge T_{r,m}(\Lambda)
   \quad\text{若}\quad
       C\left[b\log(2/m)+b^2 m^{-1/2}+b^3 m^{-1}\right]\le s-r ,
       \quad 0<b\le b_*,\quad s_-\le r<s\le s_+.
       \quad}                                                       \tag{1}
$$
特别允许 $m$ 与 $b^2$ 同阶且二者趋零。若只用一条键在任意图上的估计，会遇到 $b/m$ 的代价。下面仅把**局部出现一条或两条坏键**的情形另作估计，在自由盒边角也够用。

## 固定图上去掉一组键

固定有限图 $H$ 和 $s$，简记 $P=P_s^H$、$F=G_u^H(x,y)$、$f=F^m$ 及
$$
             d_i(H)=\operatorname{Cov}_P(f,u_i).
$$
对不在 $H$ 中的键记 $d_i=0$。$d_i$ 非负，且[普通温度方向的比较 (4)](../xy/windowpower.md#对数方向的比较)给
$$
                 \partial_s T_{s,m}(H)\ge c\sum_i d_i(H)
                          \quad\text{几乎处处}.                    \tag{2}
$$
左边的函数局部 Lipschitz，因 $f$ 有界且无显含 $s$。对非空的 $U\subseteq H$ 记 $k=|U|$，$H-U$ 表删去这些键。则
$$
       T_{s,m}(H)-T_{s,m}(H-U)
                     \le C^k m^{-1}\sum_{i\in U}d_i(H).             \tag{3}
$$
若 $k=1,2$，且 $U$ 中每条键都属于 $H$ 内的一个完整单位立方体的棱，取每条键的这样一个立方体，令 $S$ 为所取立方体的全部棱的并，则
$$
       T_{s,m}(H)-T_{s,m}(H-U)
          \le C L_m(k)\sum_{i\in S}d_i(H),\qquad
       L_m(1)=\log(2/m),\quad L_m(2)=m^{-1/2}.                      \tag{4}
$$

### 条件律中的低值

固定一组 $S$，其余时间表记作 $h$。条件律 $\nu_h$ 相对各单边先验 $\rho_s$ 的乘积，密度正比于热核图真空配分 $Z(v,h)$，$v=(u_i)_{i\in S}$。写
$$
     \mathcal D_\nu(g)=\sum_{i\in S}\operatorname{Cov}_\nu(g,v_i).
$$
令 $0<a_0<a_1<1$ 为[平方次数插值 (2)](../xy/muntz.md#平方次数的内区控制)给定的固定数，$\mathbf a_j$ 为各坐标相同的向量。用[局部条件律 (5)–(6)](../xy/muntz.md#小盒中的条件律)，对递增 $g$ 有
$$
 \mathbb E_\nu|g-g(\mathbf a_0)|+
         g(\mathbf a_1)-g(\mathbf a_0)\le C^{|S|}\mathcal D_\nu(g).
                                                                    \tag{5}
$$
若 $L(v)$ 递增，且分子、分母各为 $v_i$ 的平方次幂级数，分母为正常数乘 $Z(v,h)$，则
$$
       L(\mathbf a_0)-L(\mathbf0)
             \le C^{|S|}\big[L(\mathbf a_1)-L(\mathbf a_0)\big].    \tag{6}
$$
这里只在 $L=F$ 和两个条件律的密度比上使用。说明常数的大小。在 (5) 中逐坐标读出条件均值，各步的一维常数一致，条件协方差的平均至多为原协方差，因两个条件均值都递增。再用所有坐标低于 $a_0$、所有坐标高于 $a_1$ 的概率均至少 $c^{|S|}$，即可得到所写常数。在 (6) 中逐坐标套用一次单变量插值，再用 $Z(\mathbf a_1,h)/Z(\mathbf0,h)\le(\sum_{n\in\mathbb Z}a_1^{n^2})^{|S|}$。这两步不要求 $S$ 本身有绕路。

先取 $S=U$。由 (6) 及 $0<m\le1$，
$$
       f(\mathbf a_0)-f(\mathbf0)
              \le C^{|S|}m^{-1}
                    \big[f(\mathbf a_1)-f(\mathbf a_0)\big].
$$
确实 $F(\mathbf a_0)-F(\mathbf0)\le F(\mathbf a_0)/2$ 且 $F(\mathbf a_1)\le 2F(\mathbf a_0)$ 时直接比较导数。其余情形 $F(\mathbf a_1)$ 比 $F(\mathbf a_0)$ 至少多 $C^{-|S|}F(\mathbf a_0)$，用 $(1+d)^m-1\ge md/2$ 对 $0\le d\le1$ 即可。若原点对不通则全为零。由 (5) 并对外表平均得
$$
       \mathbb E_P[f(u)-f(u^{U=0})]
                        \le C^{|U|}m^{-1}\sum_{i\in U} d_i(H) .     \tag{7}
$$
$u^{U=0}$ 把 $U$ 的所有 $u_i$ 换成零。此时只换了给定时间的读数，尚未改变外表的分布。条件协方差均值至多为无条件协方差仍用格条件。

在 (4) 的条件下，改取其中的 $S$，有 $|S|\le24$。记
$$
               D_f=f(\mathbf a_1)-f(\mathbf a_0),\qquad
                   v'= v^{U=0}\wedge \mathbf a_0 .
$$
每条 $i\in S$ 在所属单位立方体上取本边和绕它的两个三步方格路，三路边不交。去掉 $U$ 后至少还剩 $3-k$ 路。用这些路 $\gamma$ 定义
$$
               K_i(v')=\log\frac{3}
                        {\sum_\gamma \prod_{j\in\gamma}v'_j} .
$$
[局部绕路对数界 (3)](../xy/logcost.md#逐边灵敏度的一份共同上界)给
$$
            0\le\log F(\mathbf a_0)-\log F(v')
                                      \le C\sum_{i\in S}K_i(v').
$$
这里沿 $S$ 逐边降低，只需每条被改动边的三条路。也可先把各零值换成正数，最后取极限。若点对原来相通，去掉 $U$ 后仍相通。条件于 $h$，每个 $K_i(v')$ 有一致上尾 $C(1+z)^{-(3-k)/2}$。事实上每条可用路的负对数至多为常数加该路各 $\tau_j/2$ 之和，每边有[条件尾 (3)](../xy/quenched.md#先验条件尾与增大图)，互不交的路可依次条件化。

若 $F(\mathbf0)\ge F(\mathbf a_0)/2$ 且 $F(\mathbf a_1)\le2F(\mathbf a_0)$，由 (6) 已有 $f(\mathbf a_0)-f(v')\le C D_f$。否则 $D_f\ge c m f(\mathbf a_0)$。用 $1-e^{-x}\le\min(1,x)$ 及对数界，两种情形合给
$$
        f(\mathbf a_0)-f(v')
              \le C D_f\left(1+\sum_{i\in S}\min(m^{-1},K_i(v'))\right).
$$
积分上述尾界，右端期望至多 $C L_m(k)D_f$。再用 (5) 及 $v'\le v^{U=0}$，得到 (7) 右边可换成 (4) 的右侧。

### 改变剩余时间的律

现在只取 $S=U$，$h$ 为其外表，写
$$
       B(h)=\frac{Z(\mathbf0,h)}
                  {\int Z(v,h)\prod_{i\in U} d\rho_s(v_i)}.
$$
有 $c^{|U|}\le B\le1$，由每条边的配分比上界 $D(u)=\sum_n u^{n^2}$ 和 $\int D\,d\rho_s=e^s/I_0(s)$ 即得。删去 $U$ 之后的外表律正是原外表律乘 $B$ 再归一。对 $h\le h'$，密度比 $J=d\nu_{h'}/d\nu_h$ 递增，$J(\mathbf0)=B(h')/B(h)$。由 (5)–(6) 用于 $J$，
$$
    0\le B(h)-B(h')
        \le C^{|U|}\sum_{i\in U}\left[
                    \mathbb E_{\nu_{h'}}v_i-\mathbb E_{\nu_h}v_i\right].
$$
故 $B(h)+C^{|U|}\sum_i\mathbb E_{\nu_h}v_i$ 随外表递增。将它与 $\mathbb E_{\nu_h} f$ 用正关联，得
$$
          \operatorname{Cov}_P(f,-B)\le C^{|U|}\sum_{i\in U}d_i(H).
$$
最后
$$
 T_{s,m}(H)-T_{s,m}(H-U)
          =\frac{\operatorname{Cov}_P(f,-B)
               +\mathbb E_P B(h)[f(u)-f(u^{U=0})]}
                      {\mathbb E_P B(h)} .
$$
代入两种 (7) 即得 (3)、(4)。

## 按局部坏键数分开

令 $\Phi(s,b)=\mathbb E_{\mu_b}T_{s,m}(H_X)$，$\bar d_i=\mathbb E_{\mu_b} d_i(H_X)$。把选取率 $p_K=b^k/(1+b^k)$，$k=|K|$，逐个微分，得
$$
     -\partial_b\Phi
       =\sum_K p'_K\,\mathbb E_{X\setminus\{K\}}
                        [T_{s,m}(H)-T_{s,m}(H-K)] ,
                 \qquad p'_K\le k b^{k-1}.
$$
$H$ 由除 $K$ 外的其它选取决定，$H-K$ 只删其中现存的 $K$ 内键。对 $k\ge3$，用 (3) 并忽略不存在的键。去掉 $K$ 的读数平均至多是未条件化的 $2\bar d_i$，因为 $K$ 不被选的概率至少一半。对每条键，大小 $k$ 的有关 $K$ 至多 $D^{2k}$，故这部分总贡献至多 $C b^2 m^{-1}\sum_i\bar d_i$。

以下固定 $k=1,2$ 且 $K$ 碰到盒内键。给其中每条盒内键选择一个完整单位立方体，令 $C_K$ 为它们全部棱的并。以 $\mathcal M_K$ 表示所有碰 $C_K$ 的候选键集，含 $K$。先固定 $\mathcal M_K$ 以外的选取，令 $H_0$ 为只按外部选取删键以后的图。在 $\mathcal M_K\setminus\{K\}$ 中实际选到 $Y$，记 $l=\|Y\|$，$U_Y=\bigcup_{K'\in Y}K'$。当前差值至多为
$$
           T_{s,m}(H_0)-T_{s,m}\big(H_0-(K\cup U_Y)\big)
$$
由图单调性。若 $k+l\le2$，所有要去掉的边都在 $C_K$ 中。特别 $l=1$ 时新来的就是 $C_K$ 中的一条键。因此能在 $H_0$ 中使用 (4)，用已选立方体即可。若 $k+l\ge3$，用 (3)。令 $L_m(j)=m^{-1}$ 对 $j\ge3$。平均掉内外选取，固定 $K$ 的贡献至多
$$
      2k b^{k-1}\sum_{Y\subseteq\mathcal M_K\setminus\{K\}}
              b^l C^{k+l} L_m(k+l)
                     \sum_{i\in C_K\cup U_Y}\bar d_i .              \tag{8}
$$
确实取到 $Y$ 相对取空的概率比是 $b^l$。而 $\mu_b(\mathcal M_K\text{ 中全空})$ 乘 $H_0$ 下 $d_i$ 的外部平均至多为 $\bar d_i$，至多还需除以 $1-p_K\ge1/2$。$L_m(1)\le C L_m(2)$ 处理碰到盒外键或重复删同一键。

给定 $i,k,l$，(8) 中涉及它的 $K,Y$ 对数至多 $C_1^{k+l}$。事实上 $K$ 离 $i$ 至多 $C(1+l)$ 步，因为每个被选的 $K'$ 都碰 $C_K$。$K$ 的选择数至多是常数乘 $(1+l)^3$。固定 $K$ 之后每个大小 $j$ 的 $K'$ 至多有 $24D^{2j}$ 种，按总长 $l$ 的有序拆分计数即可。综上，对足够小的固定上界 $b_*$，
$$
     -\partial_b\Phi\le C\big[\log(2/m)+b m^{-1/2}+b^2m^{-1}\big]
                  \sum_i\bar d_i
            \le C'\big[\log(2/m)+b m^{-1/2}+b^2m^{-1}\big]\partial_s\Phi .
$$
末步用 (2)。从 $(r,0)$ 出发，令 $s$ 随 $b$ 增大，斜率取上式末项 $\partial_s\Phi$ 的系数，$\Phi$ 沿路不降。有限图仅涉及有限个 $H$，共同的 $s$ 方向例外集为零测，沿严格递增的曲线积分成立。再用 $s$ 方向单调性，得到 (1)。
