# 有固定绕路的一组删键与真实比热

研究推导，待复核。三维最近邻 XY，$s<\beta$ 在固定正紧区间内，$\delta=\beta-s$，$0<h\le1$。先在任意偶边长 $L\ge4$ 的环面上取齐次场 $h$，写 $M_{s,L}(h)$ 为逆温 $s$ 时的磁化。下面只使用在每条候选边旁可预留一条三步路的分组。与[独立删键的无穷簇估计](../solid/island.md)相比，这里每一组均可使用全部端点，允许接到场的鬼点，删率可正比于温差。

## 结论

对任意实边权 $b_e$ 有
$$
   \boxed{\qquad
       \operatorname{Var}_{\beta,h,L}\sum_{e=ij} b_e\,s_i\cdot s_j
                     \le \frac{C}{\delta M_{s,L}(h)^2}\sum_e b_e^2 .
          \qquad}                                                   \tag{1}
$$
因而固定 $\beta>\beta_\chi$ 时，先将 $L$ 送往无穷，每点比热或上述任意加权方差与权平方和之比均至多为 $C_\beta h^{-2/(3+\eta)}$，其中 $\eta>0$ 来自[磁化率端点严格等温线下界](../../../ising-to-o-n/work/xy-cft/amplitude/thermal.md#结论)。这里只需以 $s=\beta_\chi$ 比较。原来在[所有有界度数图](../../../ising-to-o-n/work/uniform-phase-diagram/arm/radial.md#结论)只能取 $2/3$。在 $\beta=\beta_\chi$，式 (1) 中要付温差，因此不从此处声称同一增益。

## 只在一组内删除

把边按格向、起点在该格向及一个指定垂直格向的奇偶分组。每组 $I$ 是匹配，每条边沿该垂直格向有一条三步方格绕路，全部避开 $I$。取 $I$ 的任意子集，对其中每条边独立地以概率 $a$ 删除，记为 $\omega$。其余边保持强度 $\beta$。允许任意表的同向非负场，视为通向一个鬼点的边。写 $F$ 为图上指定两点的点积，允许有一个是鬼点，此时 $F$ 即指定点的纵向磁化。只在图上该两点连通时使用。对任意固定 $k>0$，
$$
      a\le c_k\delta\quad\Longrightarrow\quad
          \mathbb E_\omega (F^\omega_\beta)^{-k}\le F_s^{-k} .
                                                                    \tag{2}
$$
$F_s$ 保留原场，所有普通键取强度 $s$。

先说明任一候选边 $uv$ 从零加强到 $\beta$ 时 $F$ 至多增大固定倍数，即使组内其它边已经部分或全部删除。写 $F_{ij}=c(i-j)$，其中 $c$ 是归一化角矩。对任意 $i,j,z$ 有
$$
             F_{iz} F_{zj}\le 2 F_{ij}.
$$
确实[移荷 Gram](../erosion/matrix.md#任意多份荷移动)取 $P=i-j$、$d=z-i$，得
$(F_{iz}F_{zj})^2\le F_{ij}c(2z-i-j)\le 2F_{ij}F_{iz}F_{zj}$，末步用[四腿配对](../../../ising-to-o-n/work/switch/identity.md#四个外腿)。沿绕路迭代得 $F_{uv}\ge c>0$。于是同一四腿上界和两次三点式给
$$
      0\le\partial_{J_{uv}} F_{ij}
             \le \tfrac12(F_{iu}F_{vj}+F_{iv}F_{uj})
             \le 4F_{ij}/F_{uv}.
$$
积分即得所需倍数，与场表及盒长无关。

只改这一条边，写 $f(v)$ 为强度 $v$ 时的 $F$。由上一步和[大幅降键 (1)](../erosion/dilution.md#一条键)，对 $0<v\le\beta$，
$$
 \begin{aligned}
        f(0)^{-k}-f(v)^{-k}
         &\le C_k f(v)^{-k-1}(f(v)-f(0))\\
         &\le C_k' v\,\partial_v[-f(v)^{-k}].
 \end{aligned}
$$
故可直接对递增函数 $-F^{-k}$ 使用[逐坐标保留率插值](../erosion/dilution.md#独立删边)。每条键独立以概率 $1-a$ 保留时该函数的期望不小于把对应强度统一改成 $\beta(1-a)^{C_k'}$ 时的读数。取 $c_k$ 充分小使之至少为 $s$，其余普通键再由 Ginibre 降为 $s$，证得 (2)。

## 随机抽取高斯长度

在 $I$ 内取 $a=c_2\delta\le1/2$。先定入选表 $J$，每条边独立以概率 $a$ 入选。对 $J$ 作[高斯替换](radius.md#结论)。对入选的 $e=ij$，给定 $J\setminus\{e\}$ 上的长度，写 $m_i^\circ$ 为后验磁化。积分 $e$ 的高斯向量恢复原键和端点场，所有其它已读高斯点均给非负耦合，原点的直接场至少为 $h/2$。故删掉这些高斯点后用 Ginibre 有
$$
             m_i^\circ\ge M^{J\setminus\{e\}}_{\beta,i}(h/2).
$$
右侧是在普通图删除 $J\setminus\{e\}$ 后的磁化，不读任何长度。条件于 $e\in J$，其余边仍为独立抽样。因此
$$
       \mathbb E[(m_i^\circ)^{-2}\mid e\in J]
              \le M_{s,L}(h/2)^{-2}\le 4 M_{s,L}(h)^{-2}.
$$
最后用 Lee–Yang 的 $M(t)/t$ 不增。

由[径向分部传回真实能量](radius.md#传回真实能量)，一组固定入选表的加权方差至多为
$$
        C\sum_{e=ij\in J} b_e^2
                     \left(h+\mathbb E[(m_i^\circ)^{-2}\mid J]\right).
$$
这一步在有限图上成立。记 $U_J=\sum_{e=ij\in J} b_e\,s_i\cdot s_j$，原图上有 $\mathbb E_J U_J=a U_I$。对中心化读数用 Jensen，得到
$$
    a^2\operatorname{Var} U_I\le \mathbb E_J\operatorname{Var} U_J
            \le Ca M_{s,L}(h)^{-2}\sum_{e\in I}b_e^2 .
$$
最后合并有界个匹配即得 (1)。整个删键步骤只为估计方差而用，式 (1) 左侧没有改变格图。
