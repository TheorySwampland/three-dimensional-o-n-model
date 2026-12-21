# 随机孔集修正的对数幂节省

**研究稿，待复核。** 三维最近邻铁磁 XY，零场，取自由磁化率阈值 $\beta_\chi$。用[六点源增长盒](endpoint.md)的 $G,g,X_r,A_r$ 及假设 W，另记
$$
 D_r=A_r X_r,\qquad
 C_+(F)^{-1}=\min_{\mu\text{ 为 }F\text{ 上概率}}\langle\mu,G\mu\rangle,
 \qquad C_+(\varnothing)=0.
$$
固定闭长方体 $K\Subset\{x_1>0\}$，各边长为正，$K_R=RK\cap\mathbb Z^3$。在关于格点镜面 $x_1=0$ 的自由盒上取一份[折叠真空](../../sector/fold.md)。记 $F$ 为所有触面迹访问的点，$\Lambda_x$ 是[触面份额](../../sector/residue/fold-moment.md)，故 $F=\{\Lambda_x>0\}$ 几乎处处。先固定 $R$ 及全部试验参数取盒穷竭。

## 结论

在 W 下存在 $c>0$ 使所有充分大的 $R$ 满足
$$
 \boxed{\quad
 \limsup_{\rm box}\mathbb E C_+(F\cap K_R)
 \le C_K (\log R)^{-c}\sum_{x\in K_R} g(2x_1)
 \le C'_K(\log R)^{-c} X_R .
 \quad}                                                            \tag{1}
$$
相比[深部无偏容量 (2)](../../large-charge/deepcapacity.md)，幂节省不依赖于磁窗四阶亏损的收敛速度，也无须假定 $D_R$ 有界。对固定非负 $v\in C_c^\infty(\operatorname{int}K)$，可逐样本选择 $0\le u\le v_R=v(\cdot/R)$ 支于 $K_R\setminus F$，使全格逆能量满足
$$
 \boxed{\quad
 A_R \limsup_{\rm box}\mathbb E E(v_R-u)
              \le C_{K,v} D_R(\log R)^{-c}.
 \quad}                                                            \tag{2}
$$
因此在 $D_R=o((\log R)^c)$ 的坏列上，[正源障碍 (14)](../../large-charge/positiveobstacle.md)成立。这样的列上若两次相邻放大比有该文 (3) 的性质，就强制产生该文 (15) 的正源延拓反例。这里未证明存在这样的坏列，也未排除延拓反例。

## 先对整份六点物理流换根

取镜面根 $a=ne_1$，$b$ 为镜像，$B=g(2n)$，用[真实镜面根](../../large-charge/rootprefix.md)的局部实验。用 $\Lambda_a$ 偏置真空，按份额选择一条经过 $a$ 的触面迹，切开根标记得到两条正根腿。记根律为 $\mathbb P_*$。固定 $r$ 为[下降纪录](../../large-charge/rootring.md)，即
$$
 r=2^i,\quad r^{5/2}g(r)=\max_{0\le j\le i}2^{5j/2}g(2^j),
 \quad g(2r)\le 2^{-13/10}g(r).
$$
要求 $\exp((\log n)^{1/4})\le r\le n^{1/30}$。$0\le f\le1$ 可读 $a+Q_H$ 内的合计编号副本、根标签、无向接合、单纯形份额及未翻转的 $\eta$ 方向，$H\le r^{1/64}$，计算接合时含全部关联边。置 $p=\mathbb E_* f$，这里及下文局部读数均先取自由盒极限。

在[六点源增长盒](endpoint.md)的两个内探针盒各取 $x,y$，横线代表独立均匀平均。与[原六点差](../../large-charge/rootread.md)相比，两探针的中心分别移到 $a-2re_1,a-re_1$。在该文三种六点源上读同一个 $f$，包括从根切开的两枚标签，质量分别记作 $F_+(f),F_-(f),F_0(f)$，对应 $U=a+x-y,a-x+y,a-x-y$。则
$$
       F_i(f)=pF_i(1)+O(B A_r^2/\sqrt{\log r}) .                    \tag{3}
$$
确实，每种源下局部核从两端物理流重数到 $f$ 的规则相同，因在旧盒内的外腿未变。用六点源增长盒 (1) 转到 $q\otimes q$，再用[两端增长盒 (1)](../../large-charge/enddirection.md)把该律转回物理源 $a-b$ 的两端联合律，后者正好给 $p$。六点源总质量至多 $C B A_r^2$。允许读数随几何改变。

若 $I_f(x,y)$ 为以 $\Lambda_a$ 加权后读 $f\Lambda_x\Lambda_y$ 的未归一质量，则[双标记反向 (7)](../../large-charge/pairedmoment.md)给出
$$
                 4I_f(x,y)\ge F_+(f)-F_-(f)-F_0(f).
$$
这里只翻转带标号段的 $\alpha$ 方向，保持 $f$。按[单壳根迹 (3)–(7)](../../large-charge/rootring.md)，有
$$
        \overline{F_+(1)-F_-(1)-F_0(1)}\ge c B A_r^2 .              \tag{4}
$$
说明所用的几何和常数。三条同侧腿 $G_{ay},G_{xy},G_{ax}$ 分别是 $u+O(hu),u+O(hu),v+O(hu)$，其中 $u=g(r)\asymp A_r,\ v=g(2r)$，由轴向夹逼及纪录上的凸性估计可用任一坐标轴。跨面腿均是 $B(1+o(1))$，由[相对差分](../../large-charge/relativegradient.md)及 $r\le n^{1/30}$ 得到。该文中的平均四点损失界对当前探针盒也成立，因只用三个近端的共同平移与 $Q_{6r}$ 中的正磁窗。固定镜像端的平移误差由[任意端距版本](../../large-charge/enddirection.md)的反射估计控制。因此
$$
 \overline{C(a+x-y-b)}\ \ge\ (2-O(h)-o(1))u B .
$$
反射 Cauchy–Schwarz 后用 Jensen，$\overline{F_+(1)}$ 至少为 $(4-O(h)-o(1))u^2 B$。其余两项的 Wick 上界各至多 $B(u+v)^2+O(h B u^2)+o(Bu^2)$，因 $B/A_r\lesssim r/n$。由 $2^{-13/10}<\sqrt2-1$，取足够小的固定 $h$ 即得 (4)。此处 W 只须保证从某一半径起四点损失足够小。

将 (3) 代入后，(4) 的正下界乘上整个 $p$。这给出
$$
  \liminf_{\rm box}\overline{I_f(x,y)}
        \ge c' B A_r^2 p-C B A_r^2/\sqrt{\log r}.                   \tag{5}
$$
若先用未加权的近高斯等式再删去 $1-f$ 的贡献，四点损失会留在与 $p$ 无关的误差中。

## 根的条件命中

从两条正根腿出发各追至首次到达距根 $r^8$ 的壳。令 $M_r$ 为两段在 $r/2\le |z-a|\le 3r$ 的份额之和。由 (5) 有
$$
 \boxed{\quad
     \mathbb E_*[f\,\mathbf1_{\{M_r\ge \theta X_r\}}]
          \ge c_0 p-C(\log r)^{-1/2}.
 \quad}                                                            \tag{6}
$$
核对从二盒探测到 (6) 的输入。设 $T$ 为两盒内 $\Lambda$ 总量的乘积除以 $X_r^2$，则 (5) 给 $\liminf\mathbb E_* fT\ge c_1 p-C/\sqrt{\log r}$。[条件命中 (4)–(5)](../../large-charge/rootprefix.md)的三阶上界及其[任意端距版本](../../large-charge/enddirection.md)给
$$
              \limsup_{\rm box}\mathbb E_* f T^3
                    \le C(p+(\log r)^{-1/2}).
$$
这里该证明的七腿配对及局部旧盒计数只需两探针各离根及彼此至少 $cr$，跨面腿至多 $C B$。各团仅一条对外腿时，用两端增长盒 (1) 将所读概率放到 $p+O((\log r)^{-1/2})$。额外外腿的损失 $O((1+H)^{48} A_r)$ 是负幂。该上界用的是 Wick 上界，没有用到磁窗的四阶亏损。分格求和用纪录上的 $X_s/X_r\lesssim(s/r)^{1/2}$，也与方向无关。最后，探针中的活动接合未被两前缀读到的例外代价为 $O(r^{-1})$，同样由该文的 $r^8$ 截断给出。若 $p$ 大于足够大的常数乘 $(\log r)^{-1/2}$，对 $T\ge c_1/4$ 用 Hölder 即得 (6)，否则右边可取非正。前缀只读局部资料，所以 (6) 可在根的局部极限使用。

## 对低势点求和

记 $A=F\cap K_R$，$U_A(z)=\sum_{y\in A}g(6|z-y|)$。由[均衡测度估计 (3)](../../large-charge/deepcapacity.md)对任意 $T_0>0$ 有
$$
        C_+(A)\le |A|/T_0+\#\{z\in A:U_A(z)<T_0\}.
$$
采用该文 (6) 后的权和选块。最小二进指标至少为 $\sqrt{\log R}/16$，最大半径不超过 $R^{1/31}$。对 $z\in K_R$，端距 $n=z_1\asymp_K R$，取 $R$ 充分大后整段满足 (6) 的尺度条件。各块分配总权 $c_2\sqrt{\log R}$，逐个纪录的权不超过 $D_r$，共有至少 $c_3\log\log R$ 块。相邻块中下一半径的对数至少为前一半径对数的 $1024$ 倍，故前块的全部成功读数可作 (6) 的 $f$。

在离边界至少 $3R^{1/31}+2$ 的点 $z$，按 $\Lambda_z$ 偏置选根。每个成功环贡献势至少为 $c D_r$，因 $g(18r)\gtrsim A_r$，各环重数有界。令 $T_0$ 为足够小的常数乘 $\sqrt{\log R}\log\log R$，用[加权下尾 (5)](../../large-charge/deepcapacity.md)，其中误差 $\epsilon_i$ 由 (6) 取为 $(\log r)^{-1/2}\lesssim(\log R)^{-1/4}$。因而某个 $c_4>0$ 给
$$
      \limsup_{\rm box}\mathbb P_{*,z}(U_A(z)<T_0)
                        \le C(\log R)^{-c_4}.
$$
按该文最后一节对根处度数作指数矩去偏，损失至多 $O(\log\log R)$。边界带只收每点触面概率，由相对差分其权重比例是 $O_K(R^{1/31-1}\log^2 R)$。又 $\limsup\mathbb E |A|\le 2\sum_{z\in K_R}g(2z_1)$，减小幂次即得 (1)。用[非负纠正 (2)](../../large-charge/boxcapacity.md)逐样本取 $u$ 得到 (2)。

当 $D_R$ 增长快于所省下的对数幂时，(2) 仍不足以控制归一化修正。即使在节省足够的尺度，正源延拓方向仍须另外证明。
