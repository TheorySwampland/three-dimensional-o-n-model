# 两个方孔的标签取遍同一荷群，窄隙时趋于平移不变

**研究推导，待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$ 和[两个方孔的物理空间](../armmotion/product.md)所用的任一磁聚点与格距超滤。写 $\mathcal G$ 为[紧交换群](../comparison/symmetry.md#平行平移自动对易)，$\Gamma$ 为其在 $\mathcal K_{\rm loc}$ 上出现的特征标生成的离散群，群运算写成加法。因此 $(\gamma+\chi)(V)=\gamma(V)\chi(V)$，$V\in\mathcal G$。$\Gamma$ 至多可数。这里给出同一聚点上与两个方孔位置和大小无关的编号办法，只留共同平移的不确定性。后半段再假定这份聚点伸缩不动，例如 W。

## 同一群的两个读数

取正离的有界开坐标方片 $X,Y$ 及其余面 $Z$。用[两孔坐标 (1)](../armmotion/product.md#坐标)的正则参数，同时要求 $X$ 从内侧穷尽时，给定其补面的投影在磁空间上趋于给定 $X^c$ 的投影。按[面角投影的正则性](support.md#无界外区与磁投影)可对几乎每个半径这样选。以 $a,c$ 记 $X,Z$ 上的磁坐标，$b,c$ 记 $Y,Z$ 上的磁坐标，$c$ 是余面的共同坐标。令
$$
    q=\pi(dc)\,\mu_c(da)\nu_c(db),\qquad
    k=dp/dq,\qquad
    \mathcal K_{\rm loc}=L^2(q),\quad \Omega=\sqrt k,\quad
    p_{\rm m}=1_{\{k>0\}} ,
$$
其中 $p$ 是磁真空律，$\mu_c,\nu_c$ 是给定 $c$ 时两端在 $p$ 下的边缘。

有可测的 $\ell_X(a,c),\ell_Y(b,c)\in\Gamma$，满足
$$
 \boxed{\begin{aligned}
    (Vf)(a,b,c)&=(\ell_X(a,c)-\ell_Y(b,c))(V)\,f(a,b,c),
                           && V\in\mathcal G,\\
    \{k>0\}&=\{\ell_X=\ell_Y\} &&\pmod q ,\\
    w_\gamma(c)&=\mu_c\{\ell_X=\gamma\}
                  =\nu_c\{\ell_Y=\gamma\}>0
                           &&(\gamma\in\Gamma,\ \pi\text{ 几乎处处}).
 \end{aligned}}                                                     \tag{1}
$$
特别每个 $\Gamma$ 中的特征标都出现。给定 $c$ 后两个编号同时加上一个可测群元，是第一行允许的全部变化。真空下两个编号相同，记为 $J$。两份单侧磁事件域的交为 $\sigma(c,J)$，且
$$
      H(J\mid c)=\int\sum_\gamma -w_\gamma(c)\log w_\gamma(c)\,d\pi(c)
                         \le \lim_{\mathscr U}I_n(X:Y\mid Z)<\infty .\tag{2}
$$
这里 $I_n$ 用原格全部真角。有限上界可以依赖几何，不对趋零间隙作此断言。

### 把每份对称拆为两侧相位

固定 $V\in\mathcal G$，按[局部相位 (1)](../screening/local.md#取掉远框外的相位)，可写 $V=v u$，$v$ 为 $X$ 略增厚内的磁乘子酉，支撑仍避开 $Y$，而 $u\in\mathcal D$ 与 $\mathcal R(X)$ 对易。$v$ 在上述坐标为 $a,c$ 的乘法。下面说明 $u$ 必为 $b,c$ 的乘法。用到 $u\Omega=v^*\Omega=:h$ 的普通磁读法，它有模一的真角代表。取任一 $P\Subset X$ 小方片，给它加一圈缓冲后仍严格在 $X$ 中，以 $T_P$ 表[给本圈的秩一投影](../armmotion/product.md#两次局部重抽给出严格正的测试)。则
$$
           \langle h,T_P h\rangle=\langle\Omega,T_P\Omega\rangle .
$$
左、右均可在原时间零面上用单次压缩以前的投影计算。由[秩一投影的平方差 (4)](support.md#在未读区选一个量子投影)，$h$ 可由 $P^c$ 读取。具体在该文的记号中将右侧与左侧实部相减，因 $|h|=1$，得到一半的带 $\sqrt{kk'}$ 权的平方差。改变权时只用单孔的条件信息上盖。

取 $P$ 递增至 $X$，由正则性知 $h$ 可只读 $X^c$。它的这份代表是 $b,c$ 的物理乘子，同样与 $\mathcal R(X)$ 对易。两者作用于真空相同，故由[小开盒循环](../cofinal/open.md#一个共同的小开盒)相同。于是对固定 $V$，有
$$
                       V=v_V(a,c)\,\overline{z_V(b,c)} .
$$
两份相位在真空律下相同，但还没有把它们在 $q$ 下认作相同。

### 统一特征标及其支撑

在 $\mathcal G$ 取可数稠密表 $V_j$，它在可分空间的强拓扑下紧且可度量。把刚才两侧的相位按 $j$ 并列为两份圆周序列 $v(a,c),z(b,c)$。按[共同本征向量的稠密性](../comparison/symmetry.md#平行平移自动对易)和 $\mathcal D=L^\infty(q)$，在 $q$ 几乎处处，序列 $v\bar z$ 等于一枚出现的特征标在该表上的值。事实上可取每个本征空间的一组可数正交基，在每个基向量非零处用对应本征值，所有基向量的共同零区为零测。共同不动投影是 $p_{\rm m}$，故
$$
                          \{k>0\}=\{v=z\}\pmod q .
$$

对几乎每个 $c$，两份序列有相同条件分布。对 $\mu_c$ 几乎所有 $a$，$\int k(a,b,c)\,d\nu_c(b)=1$，所以该分布在 $v(a,c)$ 处有正原子。故只有至多可数个正质量值且占满分布。选其中一枚 $v_0(c)$ 作基准，例如最大质量中按固定 Borel 编码最先的一枚，原子的可测枚举同[支撑按行分类](../armmotion/label.md#支撑按行分类)。各原子的笛卡尔积在 $q$ 的条件律下有正质量，故 $v/v_0,z/v_0$ 都是出现的特征标在该表上的值。按该可数表辨认特征标得到两份 $\ell$。先在所取稠密表上得 (1) 第一行，再用强连续性及支配收敛放到全群。若另有两份这样的群值函数，其同侧差在给定 $c$ 后与另一独立槽的差几乎处处相等，故都是同一 $c$ 函数。

还需要各次选取都能读到**全部** $\Gamma$。对每个出现的 $\chi$，在 $\mathcal R(X)$ 内的 $\chi$ 本征算子 $A$ 满足
$$
                V A V^*=\chi(V) A,\qquad
                \bigvee_A\operatorname{supp} A^* A=1 .              \tag{3}
$$
后一式由[一只开盒中的每个荷 (5)](../armmotion/boost.md#用一只重叠开盒补入各荷)对伴随使用；共轭特征标也出现，因为在一个有开类空补的小盒中取非零本征算子，伴随作用于真空也非零。可直接取发展等于 $\mathcal R(X)$ 的开时空区域。由[单侧作用 (4)](../armmotion/product.md#两侧算子的作用)，$A$ 只作用于 $a$ 槽并允许依赖 $c$。结合 (1) 第一行，在这一槽把编号 $\gamma$ 移为 $\gamma+\chi$。只须对可数稠密表及可数编号检验。若在一份正测度的 $c$ 集合上编号 $\gamma$ 有正质量而 $\gamma+\chi$ 没有，取该集合和第一槽编号 $\gamma$ 的联合投影，所有这样的 $A$ 都消去它，违反 (3)。从基准的零号起加减出现的特征标，给出 (1) 末行。至此每个 $\gamma$ 也实际出现，因为两份各取编号 $\gamma,0$ 便得到正质量的共同本征区域。

每对同号块上的条件积与真联合律等价，故任何共同函数在每块上为常数，即得交的结论。(2) 由[条件振幅及给定余面的编号熵 (9)](../armmotion/label.md#支撑按行分类)的对数和不等式。具体地，给定 $c$，真律在第 $\gamma$ 块的质量为 $w_\gamma$，积律为 $w_\gamma^2$。先用联合坐标上的有限分箱，再用熵的下半连续性即可。正距小方片只须[逐聚点的穿带输入](../armmotion/subsequence.md#先分隔再投到磁表)。

## 直边相距趋零

以下取伸缩不动场。令 $X,Y$ 的一对相向直边间距为 $s>0$，切向投影的重叠长度至少为一，方片边长在固定正紧区间。允许按几乎处处的合格参数趋于相接。将 (1) 所得的量写作 $w_\gamma(s,c)$，简称 $w_\gamma$。则对每个固定 $\chi\in\Gamma$，
$$
 \boxed{\quad
  \int\sum_{\gamma\in\Gamma}
           |\sqrt{w_{\gamma+\chi}}-\sqrt{w_\gamma}|^2\,d\pi(c)
                       \le C_\chi s\log(e/s),\qquad 0<s\ll1 .
              \quad}                                                \tag{4}
$$
相加的编号起点允许随 $c$ 改变。这里得到的是取平方再按余面平均的界。

先取直线两侧与之各有正距的一对有界开方片；放大位置模板，使两片在法向上的距离足够跨过单位宽空隙。由 (3) 和该处的本征制备稠密性，存在两枚局部收缩 $A,B$，分别支在内外两片，荷为 $\chi,-\chi$，使 $m=\omega(BA)>0$。具体先取 $A\Omega\ne0$，再在另一片上用 $B^*\Omega$ 逼近它，缩放 $B$ 并调相位。使用[与伸缩对易 (3)](collar.md#对称与几何变换)，按 $s$ 的比例缩放并沿相向直边平移，放下 $N\asymp1/s$ 对 $A_i,B_i$。相邻两组之间的距离是各组直径的足够大常倍。各自支在 $X,Y$ 内，故在 (1) 的坐标下 $A_i$ 将第一槽编号加 $\chi$，$B_i$ 将第二槽编号也加 $\chi$，后者用 (1) 中的负号。二者都与 $c$ 乘子对易。令
$$
                        P=N^{-1}\sum_i B_i A_i .
$$
按[一条直边的均方估计 (5)](collar.md#在一直边的两侧选测试)分实虚部，得
$$
               \|(P-m)\Omega\|^2+\|(P^*-m)\Omega\|^2
                                  \le C s\log(e/s).                 \tag{5}
$$
这里 $A_i,B_i$ 不要求自伴。只要在各组所在的小方片中分别取 $B_iA_i$ 的实部和虚部即可。

给定 $c$，令 $\Omega_\gamma$ 为 $\Omega$ 在两个编号同为 $\gamma$ 处的部分，范数恰为 $\sqrt{w_\gamma}$。$P$ 在每份纤维内将同号块 $\gamma$ 移入同号块 $\gamma+\chi$。记
$$
       e_{\gamma+\chi}=P\Omega_\gamma-m\Omega_{\gamma+\chi},
       \qquad f_\gamma=P^*\Omega_{\gamma+\chi}-m\Omega_\gamma .
$$
将同一份矩阵元 $\langle\Omega_{\gamma+\chi},P\Omega_\gamma\rangle$ 从两侧各展开一次，得
$$
       m |w_{\gamma+\chi}-w_\gamma|
          \le \sqrt{w_{\gamma+\chi}}\,\|e_{\gamma+\chi}\|
                            +\sqrt{w_\gamma}\,\|f_\gamma\|.
$$
除以两个平方根之和，再平方、求和并积分。由块间正交，误差总和正是 (5) 左侧，这就证明 (4)。

## 条件熵及独立重抽

* 若 $\Gamma$ 有限，令 $M=|\Gamma|$，则 $w$ 到均匀律的平均总变差为 $O_\Gamma(\sqrt{s\log(e/s)})$，$H(J\mid c)\to\log M$。
* 若 $\Gamma$ 无限，$H(J\mid c)\to\infty$。若其中有 $d$ 个整数线性无关的元，则更有
  $$
       \boxed{\qquad
           H(J\mid c)\ \ge\,
             \frac d2\log\frac1{s\log(e/s)}-C_d .
            \qquad}                                                \tag{6}
  $$
  $C_d$ 可依赖所选的独立元。
* 给定余面后两端独立重抽，落在真密度零区的概率趋于 $1-1/|\Gamma|$，无穷阶时按一理解。

事实上 (4) 由 Cauchy 给出每份固定平移的平均总变差至多 $C_\chi\sqrt{s\log(e/s)}$。有限群中对全部平移平均即可，再用有限概率单纯形上熵的连续性。无限群中取 $M$ 个互异平移，平均后每一点概率至多 $1/M$。固定 $M$ 送 $s$ 到零，故 $\int\max_\gamma w_\gamma\,d\pi\to0$。由 $H(w)\ge-\log\max_\gamma w_\gamma$ 及 Jensen 得到发散。零区的概率恰为 $1-\int\sum_\gamma w_\gamma^2\,d\pi$，这也给出第三项。

最后记 $t=s\log(e/s)$，令 $\chi_1,\ldots,\chi_d$ 为所选独立元。按它们生成的子群选可数陪集代表，把编号写成陪集及 $\mathbb Z^d$ 上的整数 $n_1,\ldots,n_d$。固定 $j$，给定 $c$、陪集及其它全部整数，令 $p_k$ 是 $n_j$ 的条件律。由 (4) 对 $\chi_j$ 应用，得到
$$
                    E\sum_k|\sqrt{p_{k+1}}-\sqrt{p_k}|^2
                                                        \le C_j t .
$$
因为所给的各份资料在这一平移下不变，各行的未归一化平方差正好按行总质量加权。每一行从负无穷起将 $p_{k+1}-p_k$ 望远镜求和，用 Cauchy，有
$$
      \max_k p_k\le 2\left(\sum_k|\sqrt{p_{k+1}}-\sqrt{p_k}|^2\right)^{1/2}.
$$
故一维条件熵的平均至少为 $\frac12\log(1/t)-C_j'$。按链式分解 $H(J\mid c)$，每个整数的条件熵只给此前的整数，因此至少是上述平均。求和给 (6)。

以上没有为 (2) 右端取得与窄隙无关的上界。普通分片会随直边上的格数增长，因而 (6) 本身未排除任何非平凡群。
