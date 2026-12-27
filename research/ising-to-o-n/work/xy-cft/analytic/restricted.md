# 约化零集上选择有共同上盖的磁读数

**研究推导，待复核。** 取[有限阶代入](remainder.md)及[同时比较 (1)](filtered.md#形式局部性和单腿)，不要求 $F$ 为零。由[约化驻定集合的磁表](../transport/graph.md#结论)取 $V=\{g=0\}$ 上的解析图和一个整球上的全纯延拓 $\mathcal Z(y)$。可以选取实代表，保持 $X_{\eta'}$ 中的共同界，$0<\eta'<\eta$ 充分小。按[局部全纯字母通道](../leaf/report.md#通道的取法)，在这个小球内给出局部图 $I(y)=\sum_c m(c)U_c(\mathcal Z(y))$，$\widehat h(y)$ 表磁维数，$l(y)=l_{\mathcal Z(y)} I(y)$，$\ell=l(0)>0$。这里只是在 $V$ 上的等式可以逐坐标取原点的标准代表。一般延拓在 $V$ 外不要求任何物理恒等式。

## 结论

用[多处磁腿](manyfield.md)的几何及 $G^p$，记
$$
            L_0=L\big((x_i,r_i)_{i\le n}\big)\le A L,
              \qquad D^A\le r_i\le1,\qquad n\le A L .
$$
左边的 $L(\cdot)$ 指图复杂度，右边 $L=\log(e/D)$。各点在预定有界盒内，间距相对较大的一端有共同正余量。可有保护半径与真实单位的共同固定比例。令 $\widehat G(y)$ 为从 $\mathcal Z(y)$ 读出的这组普通磁矩，所用保护半径为 $c r_i$，补上每腿 $c^{-\widehat h(y)}$，$c>0$ 固定充分小。则有
$$
 \boxed{\qquad
        |G^p-\widehat G(x)|
                   \le P\exp(C(L_0+n))D^{(k+1)/2}.
              \qquad}                                              \tag{1}
$$
$P$ 是 $L$ 的固定幂多项式，允许依赖 $A,k$。$C$ 与 $A,k$ 无关，只看预选的模板、几何余量、磁表参数和局部实估计。该处的 $k$ 仍是 $A_k$ 的截断阶。其线性控制的幂将用于整张表。

## 哪些等式在取商后成立

凡固定的有限图切分恒等式、换单位、各处伸缩、短距离磁点的替换和[低磁换位 (5)](../leaf/slot.md#第一磁腿的标量)，在 $\mathcal Z(y)$ 上对所有 $\rho$ 截断都成立。类似地，
$$
           \nu(H)=\rho\big(q^\#_{\mathcal Z(y)} H\big)
                         \qquad(H\text{ 为任一有限柱}).
                                                                    \tag{2}
$$
理由是在[各分支的满秩参数族](../transport/wedge.md#结论)上，对每个固定 $v$ 作 $t$ 的形式比较。由[约化磁表 (1)](../transport/graph.md#结论)及[形式恢复](../leaf/return.md#结论)，等式逐阶成立。于是它们作为联合形式式成立，因为 $t$ 的各系数在 $v$ 的开集上均相等。各分支拉回的核之交为 $I$，故每个差都在 $I$，再按 $A_k$ 取截断即可。每次比较的图数、支撑和链长均可先任意固定，无须让拉回该图后所得的收敛半径在这一步起定量作用。

## 对一个巨大字母词选择另一份代表

取 $D_*$ 足够大，$b^{k_*}\asymp D^{-D_*}$，其余记号同[多处换位](manyfield.md#参照标记的共同主项)。对
$$
              Q_{\rm raw}(y)=q^\#_{\mathcal Z(y)}
                                         \left(\prod_i\widehat m_i\right)
$$
不直接估计复球上的模。存在另一份全纯代表 $Q_*(y)$，满足
$$
 \begin{aligned}
     \rho Q_*&=\rho Q_{\rm raw},\\
     Q_*(y)&=\left(\prod_i\beta_i(y)\right)\widehat G(y)+E(y),
            \qquad \beta_i(y)=N_i^{h-\widehat h(y)}l(y)/\ell,\\
      |Q_*(y)|&\le e^{C(L_0+n)},\qquad
         |E(y)|\le e^{C(L_0+n)}\sum_i N_i^{-\sigma},
                              \qquad |y|\le c_1 L^{-2}.
 \end{aligned}                                                       \tag{3}
$$
$\sigma>0$ 固定，$C$ 不随 $k,A,D_*$ 变化。在任何固定 $D_*$ 下取 $D$ 充分小，活动球内有 $|\beta_i|\le2$。

具体地，在第 $i$ 处将 $N_i^h I(y)/\ell$ 缩放平移后的项改用[大一层的图表示](manyfield.md#参照标记的共同主项)，由
$$
         \frac{N_i^h}{\ell}
           \left(B^{-j_i\widehat h(y)}l(y)\varphi^{\alpha_i}
                     +S_{j_i}(\mathcal Z(y))I^{\alpha_i}(y)\right),
                            \qquad B^{j_i}\asymp c N_i ,
$$
按尺度 $B^{j_i}s/S$ 放入。这个改动只在 $\rho$ 后保持等式，改后的表达在整个球内有界。按[多处的并球代价 (3)](manyfield.md#多处同时放大时的空隙代价)，所有项中含一次以上的余项 $S_{j_i}$ 部分的和有 (3) 所写的 $E$ 界。其余主项在 $\rho$ 后为 $\prod_i\beta_i$ 乘用 $\tilde x_i=(s/S)v_i$ 读出的同一保护半径普通磁矩。逐腿将 $\tilde x_i$ 换为 $x_i$。每次另留一份[移位差的局部图](manyfield.md#参照标记的共同主项)，用 $S_j$ 计费。它的 $l$ 投影在 $\rho$ 后为零，由形式二点律或在每个分支拉回后用该页的证明。因而可在球上选代表时彻底省去此投影，改动后的误差图又有 (3) 的 $E$ 界。

取 $Q_*$ 为最终主项及以上所有保留的误差图之和。主项的普通读数直接在 $\mathcal Z(y)$ 中取，模至多 $e^{C(L_0+n)}$。这证明 (3)。在这些运算中，即使 $Q_{\rm raw}(x)$ 本身极大，只要它的标准代表与 $Q_*$ 相同就够用。


## 取值与两点

用[代入 (3)](remainder.md#位置及近似乘法)作用在 $Q_*$ 上，在 (2) 的 $H=\prod_i\widehat m_i$ 得
$$
       |\mathcal E\nu(H)-Q_*(x)|
              \le P e^{C(L_0+n)}D^{k+1}.
$$
该处半径倒数的 $k+1$ 次幂只增加 $P$。将[归一远标记比较 (1)](filtered.md)及[真壁公式 (2)](ring.md#结论)代入，先取 $D_*$ 充分大，使 $N_i^{-\sigma}$ 的和所生误差及 (3) 中的误差优于所需固定幂。实际撤窗误差同样足够，因为 $L\le\log(e/d)$ 且时间余量对后者充分。于是
$$
       \left|\left(\prod_i a_i\right)G^p-
                      \left(\prod_i\beta_i(x)\right)\widehat G(x)\right|
                            \le P e^{C(L_0+n)}D^{(k+1)/2}.         \tag{4}
$$

对 $0,r_i e_1$ 及两枚半径单位 $r_i$ 作同色配对，使用同一个 $s$。实际二点为一。解析延拓的此二点在 $V$ 外未必为一，但其与一的差由 (2) 上方的形式恒等在 $I$ 中。球上上盖为常数，因图的整体倍率可约掉，故由[代入 (3)](remainder.md#位置及近似乘法)在 $x$ 处是 $O_k(D^{k+1})$。代入 (4) 可得 $|a_i-\beta_i(x)|\le P D^{(k+1)/2}$，因两者均在一附近。所需 $D_*$ 的下界可同时覆盖这些二点。再用 (4) 及普通乘积望远镜，除去所有 $a_i$ 至多多付固定的 $C^n$，得 (1)。所写指数的常数全来自固定几何的原格零次上盖、固定磁表的球及一次并置，不依赖截断阶。
