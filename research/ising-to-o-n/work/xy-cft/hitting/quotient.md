# 两个探针的比值在小盒开闭下的交错和

**研究推导，待复核。** 取[共同背景的小盒差](ambient.md)的伸缩不动磁聚点 $P$，第一色以单位距离二点一归一，维数 $h$，钉扎系数 $M_P$。用同文的 $K_P(Y)$ 表在 $0$ 及互异表 $Y$ 上的连通矩。以下在 $P$ 中试验时总先用[多盒钉扎](pin.md#结论)从原格实现。所有盒是轴向立方体。

## 布置和结论

在 $0,e_1$ 两点读磁化。有一份共同背景 $B$，由有限个互离第一色正向硬钉盒构成，距两个探针均至少 $d$，$0<d<1/8$ 固定。在 $0$ 附近另放各小盒
$$
        r y_i+Q_{r^3},\qquad 0\le i\le k,\quad
        y_0=e_1,\quad 8^{-i}<|y_i|<\tfrac{11}{10}8^{-i}
                              \quad (1\le i\le k).
$$
这里点长取欧氏长度。令 $m(J),u(J)$ 为只增加编号集 $J$ 中的盒后，依次在 $0,e_1$ 处的磁化。假设 $u(\varnothing)\ge c_*>0$。写
$$
        T(J)=\frac{m(J)}{u(J)},\qquad
        \Delta_I F=\sum_{J\subseteq I}(-1)^{|I|-|J|}F(J).
$$
则有以下两个估计，常数可依赖 $d,c_*$，与 $B$ 的盒数及彼此间距无关。

* 对 $k\ge1$、$r$ 充分小且 $k\le\sqrt{\log_2(1/r)}$，一致有
  $$
       \boxed{\quad
       T(J)-T(\varnothing)
         =\frac{M_P}{u(\varnothing)}r^h
             \left(\sum_{i\in J}|y_i|^{-2h}
                                  +O(C^k r^\sigma)\right).
       \quad}                                                       \tag{1}
  $$
  此处 $\sigma>0$ 与 $k$ 无关。
* 对每个固定 $k$，写 $I=\{1,\ldots,k\}$，$Y=(y_i)_{i\in I}$。把第零盒固定开启，其余各盒按开闭作交错和。则
  $$
       \boxed{\quad
       \Delta_I\big(J\mapsto T(J\cup\{0\})\big)
         = r^{(2k-1)h}\left(
               \frac{M_P^k}{u(\varnothing)}K_P(Y)+O_k(r^{\sigma_k})\right).
       \quad}                                                       \tag{2}
  $$
  $\sigma_k>0$ 可依赖 $k$。单看远探针的磁化在加入任意一盒时改动 $O(r^{3h})$，不足以逐项控制高阶交错和。

## 任意盒数时的一次项

置 $q=r^{2h}$。给定 $k,r$，用同一条实现列，格距 $1/N$。原格点均值除以 $A_N=(E_0 X_0 X_{N e_1})^{1/2}$。每只小盒用格点半宽 $l=\lfloor r^3N\rfloor$ 和场强 $l^{-2}$，背景盒可用同样规则，所有长度固定后送 $N\to\infty$。取 $D=\lfloor 8^{-k} rN/100\rfloor$ 为原点和各盒中心的共同真壁半宽。$D/l$ 充分大，且所有壁互离。

在[逐盒首项 (2)](contrast.md#每盒只留一个系数)中，令 $D_i$ 为小盒指数除以自己的配分、再减一后给定自己 $D$ 壁的预测。它在零场下满足
$$
         \|D_i\|_\infty\le C,\qquad
         \|D_i\|_2\lesssim A_D/A_l .
$$
原点的 $Z=X_0/A_N$ 在自己的 $D$ 壁上的预测 $Z_*$ 有上界 $C A_D/A_N$。按[共同背景 (2)](ambient.md#按相对尺度估计共同背景)，给定 $Q_{\lceil 4rN\rceil}$ 后的背景密度一致有界。设 $E_B$ 表原格仅加背景后的期望，则 $m(J)$ 是
$$
       \frac{E_B[Z_*\prod_{i\in J}(1+D_i)]}
                 {E_B\prod_{i\in J}(1+D_i)}
$$
的极限。两项展开中，任一涉及至少两盒的积由两项取二阶、其余取上确界控制。由于 $A_D/A_l\to 100^h8^{kh}q$、$A_D/A_N\to 100^h8^{kh}r^{-h}$，分母的所有这些积之和的绝对值上极限至多 $C^k q^2$，分子至多 $C^k r^{-h}q^2$。相应一次项之和的界各少一份 $q$。$C^k q$ 一致趋零，故分式的一次逼近误差至多 $C^k r^{-h}q^2$。减去逐盒的一次逼近可写为
$$
      m(J)-m(\varnothing)
        =\sum_{i\in J}\big(m(\{i\})-m(\varnothing)\big)
                    +O(C^k r^{-h}q^2).
$$

对每个单盒用[有限远钉 (7)](ambient.md#任意有限远钉下的交错和)，取长度单位 $r|y_i|$、点 $y_i/|y_i|$、远场距离 $d$。一次项为
$$
       M_P r^h |y_i|^{-2h}+O(C^k r^{h+\sigma}),
$$
其中 $\sigma$ 取一盒通用的固定小正数，因 $r^3/(r|y_i|)\le 8^k r^2$。另一方面由[一盒上界与次可加 (3)](ambient.md#按相对尺度估计共同背景)，$0\le u(J)-u(\varnothing)\le C(k+1)r^{3h}$。$m(\varnothing)$ 由 $d$ 邻域的正壁控制。合并并适当减小 $\sigma$ 得 (1)。

## 远探针的各次项

下文固定 $k$。对任意非空 $S\subseteq\{0,\ldots,k\}$ 断言
$$
                    |\Delta_S u|\le C_k q^{|S|}r^{\sigma_k}.        \tag{3}
$$
仍在原格上先估，取 $Z'=X_{N e_1}/A_N$ 和仅有背景时的均值 $u_B=E_B Z'$。取 $L=\lfloor dN/4\rfloor$。令 $W_B$ 为背景指数除以自己的配分，
$$
                  G= E_0[W_B(Z'-u_B)\mid \partial Q_L] .
$$
$G$ 在零场下中心化且有一致上确界。确实远探针离 $\partial Q_L$ 及所有背景至少 $2L$，给它自己的 $L$ 壁后预测绝对值至多 $C A_L/A_N$，而 $E_0[W_B\mid\partial Q_L]$ 按全正比较及固定倍率的接线曲率有共同上界。

取 $F=\prod_{i\in S}D_i$。按[逐盒高阶界 (2)](contrast.md#每盒只留一个系数)，$\|F\|_2\le C_k(A_D/A_l)^{|S|}$。同时 $F$ 在 $Q_{\lceil 4rN\rceil}$ 内。由[完整外部预测 (3)](../aperture/kernel.md#完整外部预测)和两点幂，
$$
                  |E_0[FG]|\le C r^\eta\|F\|_2
                     \qquad(\eta>0).                               \tag{4}
$$
具体地，先以 $r^{-\alpha/2}\|F\|_2$ 为高度对 $F$ 截断，$\alpha>0$ 使 $A_L/A_{\lceil 4rN\rceil}\le C r^\alpha$。截断部分用有界预测，尾项用一阶范数，均付 $C r^{\alpha/2}\|F\|_2$。这样保留了每枚盒的自然小系数。

按内外 Markov 性，$E_B[(Z'-u_B)F]=E_0[GF]$。将含 $1+D_i$ 的积展开，(4) 给中心化分子的 $S$ 项上界 $C_k q^{|S|}r^\eta$，分母的 $S$ 项至多 $C_k q^{|S|}$，都指 $N$ 趋无穷的上极限。以 $S$ 为全表，作[多盒与归一分母](contrast.md#多盒与归一分母)的有理函数展开。在所有复参数模不超过 $c_k/q$ 的圆盘上，分母离零、中心化分子至多 $C_k r^\eta$。交错和保留每个变量至少一次的系数，故得 (3)。相同论证或有限集上的乘积法则还给
$$
                   |\Delta_S (1/u)|\le C_k q^{|S|}r^{\sigma_k}.
$$
例如 $u$ 与 $1/u$ 的积恒为一，在交错和中用
$\Delta_S(FG)=\sum_{A\cup B=S}\Delta_A F\,\Delta_B G$。把含 $\Delta_S(1/u)$ 的项合并，系数是 $u(S)\ge c_*$，其余各项按较小集合归纳。

## 比值的主项

对任意非空 $S$，由[有限远钉 (7)](ambient.md#任意有限远钉下的交错和)有
$$
     \Delta_S m=r^{-h} q^{|S|}
        \left(M_P^{|S|}K_P((y_i)_{i\in S})+O_k(r^{\sigma_k})\right).
$$
用同一乘积法则于 $m\cdot(1/u)$，除 $\Delta_S m/u(\varnothing)$ 外，每项都带有 (3) 的额外正幂。这里 $m(\varnothing)$ 一致有界。最后
$$
      \Delta_I\big(J\mapsto T(J\cup\{0\})\big)
                       =\Delta_I T+\Delta_{I\cup\{0\}}T ,
$$
第二项多付一份 $q$，即得 (2)。
