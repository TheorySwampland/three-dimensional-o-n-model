# 中性对偶网上可搬移的局域整数磁荷

**研究推导，待复核。** 在[中性真空的对偶网](wedge.md#对偶网)上，由[整数扇区的外部酉等价](localization.md#整个外部)给出 Doplicher–Haag–Roberts 意义下的局域表示。仍在配平点，采用[完整类空补](spacelike.md#结论)及直立双锥。下面直接构造表示和荷的加法，无须预设统计维数有限或不可约。

## 结论

记 $\mathcal V=\mathcal H_{\rm vac}$，$\mathcal H_b=\mathcal H_b^{\rm pt}$，$b\in\mathbb Z$。用 $\mathcal B$ 表 $\bigcup_D\mathfrak B(D)$ 在 $\mathcal V$ 上的算子范数闭包。则有局部正规的忠实表示
$$
                 \pi_b:\mathcal B\longrightarrow B(\mathcal H_b).
$$
它在原来的中性热场、磁通网上就是给定点词空间的表示。平移由真实的 $U_b(a)$ 实现，保留[扇区的正能联合谱](boost.md#质量曲面)。每个双锥 $O$ 都可以用一个酉变换把 $\pi_b$ 搬回 $\mathcal V$，得到局部正规的端同态 $\rho_{b,O}:\mathcal B\to\mathcal B$，满足
$$
     \rho_{b,O}|_{\mathfrak B(D)}=\operatorname{id}
               \quad (D\subset O'),\qquad
      \rho_{b,O}(\mathfrak B(L))\subset\mathfrak B(L)
               \quad (O\subset L).
\tag{1}
$$
任何两个定位间的交织酉元均可在包住两定位区的一个有界双锥中选取。相应地有精确荷数公式。取公共局部磁荷
$V_j(u)=e^{iu\overline{Q(g,h_j)}}|_{\mathcal V}$，用[对数耗尽](ward.md#耗尽到整个空间)，则对任一固定有限张定位表，$j$ 充分大时
$$
   \boxed{\qquad
       (\rho_{b_1,O_1}\cdots\rho_{b_l,O_l})(V_j(u))
                        =e^{iu\sum_i b_i}V_j(u).
          \qquad}                                                 \tag{2}
$$
因此在端同态合成下，真实单位磁通的**总荷**相加。不同总荷之间无非零有界交织算子。这并未证明该合成等价于 $\pi_{\sum_i b_i}$。


## 由外部等价延到对偶网

对每一个直立双锥 $P$，取酉算子 $L_{b,P}:\mathcal V\to\mathcal H_b$，使其在 $P'$ 交织原网 $\mathfrak A_v$ 和点词上的 $\mathfrak A|_{\mathcal H_b}$，这是[外部交织](localization.md#整个外部)及[精确支撑域](spacelike.md#结论)。对 $P,Q\subset K$，
$$
                L_{b,P}^* L_{b,Q}\in \mathfrak B(K),
\tag{3}
$$
因为它与 $\mathfrak A_v(K')$ 交换。这里两个定位即使相同，也允许各自独立选择一个酉算子。

对 $X\in\mathfrak B(D)$ 选 $P$ 紧含于 $D'$，置
$$
                    \pi_b(X)= L_{b,P} X L_{b,P}^* .
\tag{4}
$$
若两种 $P,Q$ 同时含在 $D'$ 内的一只双锥中，(3) 和对偶网的局域性给同一结果。一般情形可先将两只定位缩成其内小锥，再用 $D'$ 中小锥链连接。确实 $D'$ 由
$|x-x_D|>R_D+|t-t_D|$
给出，先沿时间方向到 $t_D$，再在二维圆盘外走一条空间路径即可。紧路径用有限个相邻重叠的内置小锥覆盖，在每个交叠处选更小的双锥。于是任意两种选择给同一结果。此论证也允许直接用 $P\subset D'$，在 $P$ 中先取紧含小锥即可。

对 $D_1\subset D_2$ 可共用一只定位，故 (4) 给出相容、等距、局部正规的表示，并按范数延拓。对 $X\in\mathfrak A_v(D)$，定义即为原点词的作用。若 $\alpha_a$ 为真空上的平移，则
$U_b(a)L_{b,P} U_{\rm vac}(-a)$
也是 $P+a$ 的可用选择。这给出 $\pi_b(\alpha_a X)=U_b(a)\pi_b(X)U_b(-a)$。相同方法可在任意一只楔及其开子集上，整体取相反楔内的一只 $P$，得到该楔代数上的正规表示。


令 $\rho_{b,O}(X)=L_{b,O}^* \pi_b(X)L_{b,O}$。若 $D\subset O'$，在 (4) 直接取 $P=O$，得到 (1) 首式。若 $O\subset L$，则 $\rho_{b,O}(X)$ 对 $X\in\mathfrak B(L)$ 仍与 $\mathfrak B(L')$ 对易，由[双锥对偶](wedge.md#结论)得 (1) 后式。每个局部 $X$ 均可选这样的 $L$。于是 $\rho_{b,O}$ 是端同态，其搬移由 (3) 实现。相应的平移余循环为
$$
         z_{b,O}(a)=L_{b,O}^*U_b(a)L_{b,O}U_{\rm vac}(-a).
$$
它在强拓扑连续，属于任一包住 $O,O+a$ 的双锥代数，并有
$$
  z(a+c)=z(a)\alpha_a(z(c)),\qquad
     \rho_{b,O}\alpha_a=\operatorname{Ad}z(a)\circ\alpha_a\rho_{b,O}.
\tag{5}
$$
这里 $\operatorname{Ad}v(X)=vXv^*$。合成 $\rho\sigma$ 时取余循环 $\rho(z_\sigma(a))z_\rho(a)$。强连续性来自 $\rho$ 在每个局部代数上的正规性，以及紧平移参数段内 (3) 的公共局域界。这里只对单独的物理表示使用已知正谱。

## 覆盖各定位的磁荷

固定共同的时间测试 $g$，紧支、实 Gevrey 且积分为一。取 $j$ 足够大，使 $h_j$ 的恒一区覆盖所有 $O_i$ 在 $\operatorname{supp}g$ 所需的圆锥扩大。再令 $k\to\infty$，使 $h_k$ 的恒一区还覆盖 $\operatorname{supp}h_j$ 加足够的时间余量。则
$$
  [\,\overline{Q(g,h_k)},\overline{Q(g,h_j)}\,]=0
                                      \quad\text{按强交换},
\qquad
            V_k(u)V_j(-u)=V(u;g,h_k-h_j).
\tag{6}
$$
后一个 $V$ 表相应磁荷在真空循环空间的指数。第一式是[覆盖区内的法向磁流交换](../bound/unitary.md#局部荷对内区法向流的作用)，也可直接以守恒将相对时间导数移到 $\nabla h_k$，在完整类空域消失，等时由水平磁通的强交换。第二式用共同整向量核心。


因 $g\otimes(h_k-h_j)$ 支在每个 $O_i'$ 内，(6) 的乘积由每一份 $\rho_{b_i,O_i}$ 固定。此处若外支撑不能放在同一只外部双锥中，就用 $\mathfrak A_v(O_i')$ 的开区生成性和 $\rho_{b_i,O_i}$ 在一只大有界双锥上的正规性。令 $k\to\infty$，真空上 $V_k(u)\to I$，而
$$
       \rho_{b_i,O_i}(V_k(u))
            =L_{b_i,O_i}^* \left.e^{iu\overline{Q(g,h_k)}}\right|_{\mathcal H_{b_i}}
                 L_{b_i,O_i}\ \longrightarrow\ e^{iu b_i}I .
$$
两者均为[真实总荷的强极限](ward.md#耗尽到整个空间)。得
$\rho_{b_i,O_i}(V_j(u))=e^{iu b_i}V_j(u)$，逐一代入即为 (2)。强趋极限只用了原来的物理表示，未让一般端同态作用在无限体积强极限上。

## 为点场保留的外部交换

在 $\mathcal H=\bigoplus_b\mathcal H_b$ 上用 $\pi=\bigoplus_b\pi_b$。若有界 $T:\mathcal H_b\to\mathcal H_c$ 在 $O'$ 交织原热磁流观测，则
$$
                     L_{c,O}^* T L_{b,O}\in\mathfrak B(O).
\tag{7}
$$
故 $T$ 还交织 $O'$ 内的全部 $\pi_b,\pi_c$，因为 (4) 在该区可取 $P=O$。对原网的全空间交织，在每只读数双锥外任选一只 $O$ 后应用 (7)，所以也是对偶网的全空间交织。特别真空包含映射 $\mathcal V\hookrightarrow\mathcal H_0$ 仍交织 $\mathcal B$ 的真空表示和 $\pi_0$，未要求它满射。

若 $T$ 是支在 $O$ 内的实时间点单极 $\mathcal M_{c-b}(F)$ 的闭包，或总荷为 $c-b$ 的有限场词在共同域上的闭包，则由[实时间局域性](spacelike.md#结论)及中性实场指数保持共同域，$T$ 的图投影与 $O'$ 的原观测在两扇区上的直和交换。于是 (7) 可逐块用于图投影。等价地，变换后的闭算子从属于 $\mathfrak B(O)$，且原 $T$ 与对偶网在外部的作用交织。每个[由单位点极部分等距得到的局部酉移荷](../bound/unitary.md#结论)也具有这种对偶网的外部交换。形式伴随给出词的可闭性。这些结论允许有外部有界观测时通过图投影处理定义域，仍未给出两枚带荷点闭算子之间的强交换。
