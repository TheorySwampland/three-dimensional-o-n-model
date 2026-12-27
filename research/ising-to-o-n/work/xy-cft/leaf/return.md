# 形式驻定根的字母泛函是磁表的局部全纯读数

**条件推导，待复核。** 在[形式驻定根](formal.md)的全部假设下，通道取[有限频率及严格余量](report.md#通道的取法)的版本，$B$ 固定充分大的三幂，$b=B^d$ 充分大。采用[有限柱比较](seed.md)及[局部球孔](local.md)的输入和记号。下面把 L7 的一次辨认升到任意阶。

## 结论

取任一给定的驻定势弧，实或复，允许只到任意有限阶。其归一字母泛函 $\nu$ 与从磁表独立取得的[全纯读数 (6)](report.md#全纯整盒读数与两类相容性)满足
$$
                      \boxed{\quad \nu(F)=q^\#_{\widehat Z}(F)
                                 \quad\text{对全部有限柱 }F.\quad}   \tag{1}
$$
若给到全阶，且有限磁检测坐标 $\widehat x$ 是收敛参数弧，则 $h$、整张 $\widehat Z$ 及**每个有限盒的全部串概率**在共同参数圆盘收敛。这里“串概率”是实基点概率的解析延拓。实段上每个固定盒在依赖该盒的区间中保持正性，未由此取得所有盒共同正性。正向一步在共同复圆盘上为严格恒等式。

## 两份字母核使用同一次收缩

用 $Q_u\Subset D=Q_v\Subset Q_{v'}\Subset C$。按 L7 取窗口更严格地支在 $Q_{u-\varepsilon_0}$，$u$ 足够大以容纳模板。用 $J\subset J_b$ 记通道实际可能读取的所有子位，取对称并集。每个 $i\in J$ 的整个开子格胞 $(i+C)/b$ 都在 $Q_u$ 内。记
$$
                    T_i=[1/b,i/b],\qquad D_i=(i+D)/b .
$$
在 $Q_{v'}$ 上用两个局部图空间 $\mathcal B_{\eta_+}$ 和 $\mathcal B_{\eta_-}$，$0<\eta_-<\eta_+$ 都充分小。可预留中间参数供几何估计。二者的[压缩变换](report.md#一次变换)选相同公式，$c$ 充分小使输出实际支在 $Q_u$ 中，哪怕输入支在 $Q_{v'}$ 中。L7 的证明同时对两个空间取常数，再确定 $b$，只须两组。因从同一个初始三角表迭代，所得解 $U$ 相同。求导前的 $U$ 用较强的 $\eta_+$，局部响应及以下差项都用 $\eta_-$。需要的实收缩只用后者。

归纳到某阶，令 $A_+,A$ 如[有限柱 (1)](seed.md)，即 (1) 已在 $A$ 知道，待升到 $A_+$。实基点由 L7 成立。暂只用低一阶 $A$ 上的 $Z,U$，在全体字母局部读数向量上定义线性算子
$$
      (\mathcal A T)_c
        =\sum_{i\in J}\sum_{a\in\mathcal L^J}K_c(a)
                     (T_i T_{a_i}^{\rm in})
                       \prod_{s\in J\setminus\{i\}} T_s U_{a_s} ,
                                                                    \tag{2}
$$
其中 $T^{\rm in}_a$ 表输入向量 $T$ 的第 $a$ 分量，$T_i$ 只作几何推前。$\mathcal A$ 在 $\eta_-$ 级有界，因为 $b$ 已固定，子盒互离。以下不使用这一上界作收缩。对输入向量取 $\equiv$ 为逐分量的[外部配对等价](seed.md#外部配对等价)，使用 $Q_{v'}$。则 $\mathcal A$ 保持 $\equiv$。逐个小盒放大以后，其余盒都在外端，展开并置图即可。

在内部带符号置换和立方群等变、分量和为零的子空间上，
$$
      \mathcal A T\equiv \mathcal G T,\qquad
      \mathcal G=D_U\mathfrak G_b(Z,U),\qquad
                  \|\mathcal G^n\|\le C_j\theta_j^n,\quad\theta_j<1 .
                                                                    \tag{3}
$$
首式将 $U+\epsilon T$ 代入[替换式 (2)](report.md#一次变换)取一次系数即可，这里 $\epsilon$ 是额外参数，等式在每个固定磁外词前成立。取 $c$ 更小可使所有活跃子位与外测有 L6 所需余量。注意 $Z$ 固定不动，故只对局部核求导。界由[整个局部核的实收缩](report.md#整个局部核的隐函数)得到。$\mathcal G$ 的常数项在实等价范数下收缩，复化后取幂仍指数降。每一正阶项提高幂零次数，$\mathcal G^n$ 至多有 $j-1$ 次这种项，有限次分段与位置求和只付固定多项式，故有 (3)。两个算子都保持该子空间，且 $\mathcal G$ 在其中保持 $\equiv$，由首式及 $\mathcal A$ 的性质。

## 固定一只粗格胞

取 (2) 意义下的[有限柱 $H$](seed.md#固定支撑的柱)，即 $\mathscr J_{<3}H=0$，$\mathscr J_3H=V$。为免输入在同一点取两次，下面始终先作字母柱的逐点乘法，才把所得有限柱换为图。令 $f_c=\mathbf1_{\{A_0=c\}}$，$N=b^n$，记
$$
  W_{n,c}=[1/N,0]\mathfrak U((K^*)^n f_c),\qquad
  L_{n,c}=\sum_{z/N\in D}
               [1/N,0]\mathfrak U\big(\tau_z H\,(K^*)^n f_c\big).
                                                                    \tag{4}
$$
每个 $n$ 的图代价有限，不作一致估计。$W_{n,c}$ 在 $n\ge1$ 时支在 $Q_u$，且
$$
                         W_{n,c}\equiv_{Q_u} U_c .                 \tag{5}
$$
在零步 $W_{0,c}=U_c$，一步由 L7 (2)、(5) 及严格配对得到。以后每步先同时对所有子格胞用前一等价，再用一步。每一应用都具备格胞内的固定余量。此处 (5) 也适用于 $A_+$ 上的候选表，因为只用了其配对等式及 $U=\mathfrak G_b(Z,U)$，并未用 (1) 的高一阶结论。$L_{n,c}$ 在 $n$ 足够大时支在 $Q_{v'}$，因为 $H$ 的支撑固定，缩放后直径趋零。

写 $r_n=N^{-(\gamma-3)}$，$3<\gamma<\min(4,d_{\rm circ})$ 如[整条低带 (4)](seed.md#整条低带的高余项)。下文 $O_{\rm loc}(r_n)$ 表示按 $\equiv$ 有一份 $\eta_-$ 级图代表，各系数的范数至多 $C_j r_n$。由[空隙求和 (11)](seed.md#对整个空隙求和)，
$$
   \sum_c L_{n,c}\equiv
                \int_D\mathfrak V(y)\,dy+O_{\rm loc}(r_n).
                                                                    \tag{6}
$$
这里是先用 $\sum_c (K^*)^n f_c=1$。所剩的图中没有其它字母，因此可对整个 $D$ 用空隙公式。

## 细格递推与局部球孔的同一余项

置
$$
   \mathcal K_c(U)=\sum_{a\in\mathcal L^J}K_c(a)\prod_{i\in J}T_i U_{a_i},
       \qquad
   D_{\rm out}=D\setminus\bigcup_{i\in J}D_i .
$$
则
$$
       L_{n+1,c}\equiv
               (\mathcal A L_n)_c
                +\int_{D_{\rm out}}\mathfrak V(y)\mathcal K_c(U)\,dy
                +O_{\rm loc}(r_n).                                \tag{7}
$$
为证，先在 $(K^*)^{n+1} f_c$ 上展开最后一次 $K_c(a)$。给定细表，各个 $i$ 使用不同的私有数和不交的支撑。因此每个项为各子胞的 $(K^*)^n f_{a_i}$ 之积。把 $z/(bN)\in D$ 分为两类。

* 若它在第 $i$ 个 $D_i$，则 $z-Ni$ 是 $N D$ 的整数点。$n$ 大时，平移的 $H$ 完整地落入该子格胞，先与该子位的 $(K^*)^n f_{a_i}$ 相乘，求和得 $T_i L_{n,a_i}$。其它位由 (5) 换成 $T_s U_{a_s}$。求和正是 (2)。
* 在 $D_{\rm out}$，细格柱 $H$ 与所有输出子位的支撑有固定正空隙，因为这些支撑在 $(i+Q_u)/b$，且 $u<v$。对足够大 $n$，$H$ 可以单独作图，其余先用 (5)。此时 (11) 的空隙公式给 (7) 的积分及误差。$b$ 及 $|J|$ 固定，域有有限个胞面。取代表的小球可避开全部稍小子图，并留在 $Q_{v'}$ 中。

另一方面现在取高一阶输入 $Z,U$，令 $\mathfrak D_c=\mathfrak C_D U_c$，结果在 $A$。由[局部球孔 (2)–(3)](local.md#结论)，
$$
     \mathfrak D_c\equiv (\mathcal A \mathfrak D)_c
           +\int_{D_{\rm out}}\mathfrak V(y)\mathcal K_c(U)\,dy,
               \qquad \sum_c \mathfrak D_c\equiv \int_D\mathfrak V(y)\,dy .
                                                                    \tag{8}
$$
确实 $U_c\equiv_{Q_u}\mathcal K_c(U)$ 到 $A_+$，故先用外部等价再用内部分配，$K$ 为常系数，各子格局部响应正是 $T_i \mathfrak D_{a_i}$。分量和用 $\mathfrak C_D\mathbf1$。此处没有把对 $Z$ 的微分误算为对 $U$ 的微分。对独立表作磁变分的贡献，在 (8) 中已分为各子胞的局部响应及所列的空隙积分。

## 在零和分量中迭代

所有图代表可按内部带符号置换和空间立方群投影为等变。$L_n$ 由对称的 $H$、$K$ 和 $U$ 给出，$\mathfrak D$ 在外配对上也等变，由局部球孔的分配及整表的对称性。固定等变的常概率向量 $p$，写 $P_0 T=T-p\sum_a T_a$。令
$$
                    E_n=L_n-\mathfrak D,\qquad \widetilde E_n=P_0E_n .
$$
由 (6) 及 (8)，$E_n-\widetilde E_n\equiv O_{\rm loc}(r_n)$。由 (7)–(8)，
$$
    \widetilde E_{n+1}\equiv P_0\mathcal A\widetilde E_n+e_n
                       \equiv\mathcal G\widetilde E_n+e_n,
          \qquad \|e_n\|\le C_j r_n .                              \tag{9}
$$
选 $e_n$ 时对上述小代表先用有界的 $\mathcal A$，再作零和及群投影。因此每个 $e_n$ 本身就在 (3) 的子空间。注意 $E_n$ 的裸图范数可以很大。固定一个足够大的 $n_0$，取 $\widetilde E_{n_0}$ 自己作起点。由 (3)、(9) 及保持外部等价，$\widetilde E_n$ 有一份图代表，范数至多
$$
       C_j\theta_j^{n-n_0}\|\widetilde E_{n_0}\|
             +C_j\sum_{p=n_0}^{n-1}\theta_j^{n-1-p}r_p .
$$
这趋零。恢复零和以外的部分，得到 $L_n-\mathfrak D\equiv o_{\rm loc}(1)$。特别地，可在任何固定数目的其它字母胞前取得局部响应的极限。

## 整格求导

只须比较有限个不同格位 $i\in\Lambda$ 上的串指示 $F$。使用[整格变分 (2)](../relative/variation.md#记号与结论)及[有限柱的细格和 (3)](seed.md#固定支撑的柱)。先固定一个格位 $i$ 比较 $\nu(F\tau_i R)$。

* 若 $i\in\Lambda$，将 $i+C$ 分为 $i+D$ 及余下的空带。在 $i+D$，先让该子位与 $H$ 逐点相乘，所有其它位按 (5) 替换即可，得平移的 $L_{n,a_i}$ 与其余 $U_{a_s}$ 的配对。由上节极限为 $\mathfrak D_{a_i}$ 的相应配对。空带离所有字母支撑有正余量，由[空隙求和](seed.md#对整个空隙求和)给该带上 $\mathfrak V(y)$ 与全部 $U_{a_s}$ 的配对积分。
* 若 $i\notin\Lambda$，整个 $i+C$ 都可用上述空隙求和，包括紧邻 $\Lambda$ 时，因为字母的支撑严格在自己格胞内。

对 $i$ 求和。整格变分的一端本来绝对可和，另一端为[局部球孔 (1)](local.md#结论)的完整积分及各胞项，也绝对可和。所有细格极限都已在单格上作完，不需 $n$ 与无限和交换。于是
$$
                \partial\nu(F)
                    =\sum_i\nu(F\tau_i R)
                    =\partial q^\#_{Z}(F) \qquad\text{在 }A .
$$
由低一阶相等升至 $A_+$。以实基点为起点完成归纳，得到 (1)。这个证明也可替代 L7 最末的一次辨认。

最后，若 $\widehat x$ 收敛，按 L5 的[控制解](formal.md#哪些级数已知收敛)和 L7 的[全纯读数](report.md#全纯整盒读数与两类相容性)取同一个小圆盘，对每个有限盒的读数作复合。各个正向恒等式只涉及有限个柱，故由 Taylor 相等在整个小圆盘相等。实弧上固定的有限盒有有限个字串，零阶各自概率严格正，故依赖盒的正性成立。若磁表来自实际伸缩不动场，L7 已识别全部串为该场的真实字母概率。一般复解的实段是否产生真实概率固定律仍需检查，尤其不能把分盒的正性半径直接取下确界当作正数。
