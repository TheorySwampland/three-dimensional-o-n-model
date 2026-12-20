# 球半径的微分和协方差逆矩阵

本文和[局部空间](saddle-scale.md)、[接触微分](saddle-contact.md)、[标记方程](saddle-mark.md)合用。目标是在固定 $n$、鞍点二点有正下界的全部尺度上，估计任意两个键的每一阶 $1/N$ 系数。这里给出精确方程和不含指定键导数的基本估计。高阶接触的证明接在下一页。

## 改变半径

沿用[局部空间](saddle-scale.md)的 $T,Q,k,s_i,\rho_{ij},H,B,P,I_i,J_i,E_i$。以下 $s_i$ 始终是权的平方根。自旋改记为 $t_i$，长度为 $\sqrt{d_i}$，作用 $N\sum k_{ij} t_i\cdot t_j$。求值点为 $d_i=T_{ii}=G_{ia}^{-2}$，在此点作 $t_i\mapsto G_{ia}t_i$ 就是原单位球面模型。记
$$
 \eta=1/N,\quad g_{ij}=\langle t_i\cdot t_j\rangle,\qquad
 \partial_i=\frac{\partial}{\partial d_i},\quad
 \partial[h]=\sum_i h_i\partial_i .
$$
半径导数固定 $k$，边导数固定 $d$。球面先验均归一化为概率测度。把配分函数乘以 $\prod_i d_i^{N/2-1}$ 后取对数除以 $N$ 得 $\Phi$。则
$$
 \lambda_i=2\partial_i\Phi=\frac{1-2\eta+\sum_j k_{ij}g_{ij}}{d_i},
 \qquad
 ((\operatorname{diag}\lambda-k)g)_{il}
                                     +2\eta\partial_i g_{il}=\delta_{il}.        \tag{1}
$$
为验证第二式，对 $t_i\cdot t_l$ 作球面分部。当 $i\ne l$ 时，其球面 Laplace 算子的值为 $-(N-1)t_i\cdot t_l/d_i$，与 $t_i\cdot t_j$ 的梯度内积为
$t_j\cdot t_l-(t_i\cdot t_j)(t_i\cdot t_l)/d_i$。当 $i=l$ 时两项均为零。用
$$
             2d_i\partial_i g_{il}
                 =(1+\delta_{il})g_{il}
                              +\sum_{j\ne i} k_{ij}\partial_{k_{ij}}g_{il}
$$
代入协方差项便得 (1)。

设
$$
 r_i=\frac{g_{ia}}{\sqrt{d_a}},\quad R=\operatorname{diag}r,\qquad
 g=R M R,\quad Y=M^{-1},\quad
 \mathcal Q=\mathcal L_{(k_{ij}r_i r_j)}+e_a e_a^{\mathsf T}.
$$
$M e_a=\mathbf1$。将 (1) 用 $R$ 归一化，左乘到 $M$ 上的矩阵非对角元为 $-k_{ij} r_i r_j$，且由 $a$ 列知其行和是 $e_a$。因此
$$
 \begin{aligned}
 (\mathcal Q M)_{il}+2\eta r_i^2\partial_i M_{il}&=\delta_{il},\\
                 Y&=\mathcal Q-2\eta S,\qquad
 S_{jl}=r_j^2(M\,\partial_j Y)_{jl},\qquad
                          d_j=r_j^2 M_{jj}.                         \tag{2}
 \end{aligned}
$$
第二式用 $\partial_j M=-M(\partial_jY)M$。$Y,\mathcal Q,S$ 均对称，$Y\mathbf1=\mathcal Q\mathbf1=e_a$，$S\mathbf1=0$。这包括所有后续微分。特别地，若已知右侧的二次型可在一条腿上减去常数，拆成各项前就可以先减。

## 逐阶估计的约定

对每组固定正参数，前述量有任意阶 $\eta$ 渐近展开，也可先作任意有限次半径及耦合微分，见[约束鞍点展开](cubic/saddle.md)。变半径只是改变单位球面模型的耦合，再乘显式半径因子。以下按形式级数运算，常数项为
$$
                       r_i=1,\qquad Y=Q,\qquad M=T.
$$
所有范数、空间、尺度均固定在求值点。说某个估计成立，是说对每一固定次数的系数成立，且在**再加任意固定个方向属于 $H$ 单位球的导数**后也成立。称这些附加导数为正规导数。常数可依赖次数和导数个数，不能依赖耦合强度。方向取常列，微分时不改变这些方向及范数。特别地，额外写出的 $\partial_i$ 和 $\partial_l$ 是指定的坐标微分，不把它们当作有界的正规导数。

记
$$
 \begin{gathered}
 Y_i=\partial_iY,\quad Y_{il}=\partial_i\partial_lY,\qquad
 P_i=\partial_i M,\quad P_{il}=\partial_i\partial_l M,\\
 \kappa_{iu}=\partial_i\log r_u
              =\frac{\delta_{iu}}{2d_u}+\psi_{iu},\quad
 \psi_{iu}=-\frac{P_i(u,u)}{2M_{uu}},\qquad
 \kappa_{il,u}=\partial_i\partial_l\log r_u .
 \end{gathered}
$$
$P_i$ 是矩阵，$P$ 是势的空间。记 $C_i$ 为由
$(v-v_i)(w-w_i)$，$v,w\in P$，生成的空间，按生成元赋范如[局部空间](saddle-scale.md#空间与约定)。因 $Q$ 的乘积公式和局部能量界，$P$ 对点乘有界，因此
$$
       C_i\subset P,\qquad C_i\subset C_l+\rho_{il}P+\mathbb R\mathbf1,
 \qquad
 I_i\subset I_l+\rho_{il} H .                                       \tag{3}
$$
最后两个包含的意思是可按右侧尺度分解，直接换中心即可。$P$ 对点乘的断言中，$Q$ 在根点的额外项用 $s_a\gtrsim1$。

要证明以下表中的估计。$V_0(X,Z)$ 表示矩阵 $V_0$ 是两个空间上的有界双线性型。标量因子写在估计中，不另写单位球。

* 无坐标微分时，
$$
 \begin{gathered}
      r,\log r\in H,\quad Y:H\to H^*,\qquad
      [v,Y]:H\to B^*\quad(v\in P),\qquad Y:P\to B^*,\\
      M:H^*\to H,\quad M:B^*\to P,\quad
      [v,M]:H^*\to P,\quad M:J_i^*\to E_i .
 \end{gathered}                                                      \tag{4}
$$
* 单个坐标微分时，
$$
 \begin{aligned}
 |Y_i(H,H)|&\lesssim1,& |Y_i(H,J_i)|&\lesssim s_i,&
 |Y_i(J_i,J_i)|+|Y_i(H,C_i)|&\lesssim s_i^2,\\
 (v-v_i)Y_i P&\subset s_i B^*\quad(v\in P),&
       Y_i C_i&\subset s_i B^*,\\
 \|\psi_i\|_H&\lesssim1,&\|\psi_i\|_{E_i}&\lesssim s_i,&
       |\kappa_{iu}|t_i(u)^2&\lesssim s_i^2,\qquad |\kappa_{iu}|\lesssim1 .
 \end{aligned}                                                       \tag{5}
$$
* 双坐标微分时，允许 $i=l$，
$$
 \begin{aligned}
 |Y_{il}(H,H)|&\lesssim1,&
 |Y_{il}(P,J_i)|+|Y_{il}(H,C_i)|&\lesssim s_i s_l,\\
 |\kappa_{il,u}|&\lesssim1,&
              |\kappa_{il,u}|\,s_u(t_i(u)+t_l(u))&\lesssim s_i s_l .
 \end{aligned}                                                       \tag{6}
$$
表内所有指标均自由，故 (6) 对交换 $i,l$ 后的版本同样成立。下文在同一个向量上同时使用多行时，每行只用各自的尺度。

## 逆矩阵与系数递推

先说明表中各行的计算顺序。(4) 中 $Y$ 的交换子估计与 $Y\mathbf1=e_a$ 立即给出 $Y:P\to B^*$。对逆展开，以 $T$ 为常数项，用 $T:B^*\to P$，得到 $M:B^*\to P$，再对逆取交换子和用[局部空间 (5)](saddle-scale.md#电流估计与交换子)即得 $M$ 的其它界。对 $v\in P$，
$$
              Y:J_i\to E_i^*,\qquad M:E_i^*\to J_i.                 \tag{7}
$$
第一式由 $Y((v-v_i)u)=(v-v_i)Yu-[v,Y]u$ 及 $Y\mathbf1=e_a$ 得到，第二式是 (4) 中末式的对偶。

由 $P_i=-M Y_i M$ 得
$$
 \begin{gathered}
 P_i:H^*\to H,\qquad P_i:H^*\to s_i E_i,\qquad
 P_i:E_i^*\to s_i H,\qquad P_i:E_i^*\to s_i^2 E_i,\\
    [v,P_i]:H^*\to s_i H,\qquad P_i:B^*\to s_i H,\qquad
                    (v-v_i)P_i B^*\subset s_i P .                   \tag{8}
 \end{gathered}
$$
前四项由 (5)、(7) 及对偶。交换子一项只要在两侧分别乘 $v-v_i$。最后一项先把乘子移过左边的 $M$，交换子项用 $Y_i P\subset s_i H^*$，主项用 (5) 第二行。

由
$$
       P_{il}=-M Y_{il} M+M Y_i M Y_l M+ M Y_l M Y_i M
$$
得到
$$
     P_{il}:H^*\to H,\qquad
     P_{il}:B^*\to s_i s_l E_i,\qquad
     P_{il}:B^*\to s_i s_l E_l.                                     \tag{9}
$$
只须说明第二项的两个交叉项。对 $x\in P$，$Y_l x\in s_l H^*$，故 $M Y_i M Y_l x$ 属 $s_i s_l E_i$。另一项对 $u\in J_i$ 测试 $u^{\mathsf T}Y_l M Y_i x$。可令 $u=(v-v_i)w$，$w\in H$。移过 $Y_l$ 时，$[v,Y_l](H,H)\lesssim s_l$，因为两处可用 $v-v_l$，而 $Y_l I_l\subset s_l H^*$。剩下的 $(v-v_i)M Y_i x$ 属 $s_i P$，如 (8) 末项的证明。用 $Y_l P\subset s_l H^*$ 即可。换 $i,l$ 得第三项。

现说明如何避免循环使用表中结论。按 $\eta$ 次数归纳，在每个次数中依次处理零、一、两个指定坐标微分。每一类内再对正规导数总数归纳。每一步 (2) 的 $S$ 只用**严格较低的 $\eta$ 次数**，可用所有 (4)–(6) 及其任意固定阶正规导数。下节和[接触微分](saddle-contact.md)分别证明这个余项满足所需界。

同一次数、同一微分的未知量记作 $\gamma$，取自 $\log r$。$Y$ 的新项为 $\mathcal L_\gamma$ 加已知项，其中 $\mathcal L_\gamma$ 是[对角反演](saddle-scale.md#鞍点对角反演)中的算子，底电导为 $k$。$M$ 的新项为 $-T\mathcal L_\gamma T$ 加已知项。由 $r^2\operatorname{diag}M=d$，要求解的算子正是
$$
               \mathcal A\gamma
                   = 2\operatorname{diag}(T_{jj})\gamma
                                    -\operatorname{diag}(T\mathcal L_\gamma T).
                                                                    \tag{10}
$$
先在 (4) 中按 $H$ 解。含一个指定坐标微分时，先从 $\gamma$ 提出 $\delta_{iu}/(2d_u)$ 及其正规导数，余下的光滑部分按 (5) 的 $H,E_i$ 和逐点界解。含两个时按 (6) 的逐点界解。全部逆界正是[局部空间 (9)、(10)](saddle-scale.md#鞍点对角反演)。

例如在一次指定微分、没有附加正规导数、次数 $p>0$ 时，$\gamma=\psi_i^{[p]}$。按 $P_i=-M Y_i M$ 收集当前次数，恰为 $P_i^{[p]}=-T\mathcal L_\gamma T+B_0$。$B_0$ 中包括次数为 $p$ 但没有指定微分的 $M^{[p]}$，这时它已经求出。于是
$$
   \mathcal A\gamma
      =-\operatorname{diag}B_0
        -2\sum_{j=1}^p
                  (\operatorname{diag}M^{[j]})\circ\psi_i^{[p-j]} .
$$
次数为零且有指定微分时，$B_0$ 还包括所提出的已知坐标项。附加正规导数时，只要有一个导数落在某个系数上，同一次数同一类待求量的正规导数总数就严格下降。这种排序只给出每个固定次数、固定导数总数的界。

为说明右端的范数，(4) 只用 $H$ 的乘积和矩阵取对角。(5) 已知项在 $P_i$ 的前三种强度上满足 (8)，对角除以 $M_{uu}$ 后由[对角估计](saddle-scale.md#对角与迹的两个用法)在 $H,E_i$ 有所需界，且
$$
                 |P_i(u,u)|\, t_i(u)^2\lesssim s_i^2
$$
来自 $P_i:E_i^*\to s_i^2 E_i$ 和 $t_i(u)e_u\in E_i^*$。这里对 $\psi_i$ 使用精确式 $2M_{uu}\psi_{iu}=-P_i(u,u)$，不会把 $e_i$ 误当成有界的 $H$ 元素。单独提出的坐标项只进入 $\mathcal L_\gamma$，其所需界见下节。(6) 对角上由 $P_{il}B^*\subset s_i s_l E_i$ 得
$|P_{il}(u,u)|s_u t_i(u)\lesssim s_i s_l$，交换 $i,l$ 亦然。对数的乘积项由 $|\psi_{iu}|t_i(u)\lesssim s_i$、$|\psi_{lu}|s_u\lesssim s_l$ 给出。由此，当未知线性部分暂取为零时右端即有相应强度；解 (10) 后把它代回即可。常数项无导数时直接用 $T,Q$。正规微分始终按乘积法则处理，因为除包含最高阶未知量的线性部分外，其余因子都已在先前步骤得到相同的估计。

## 电导部分

在 $\mathcal Q$ 的系数和正规微分中，原边权乘的是顶点 $H$ 函数在两端取值的乘积的有限和。以下记一项为 $k_g c_g$。可令 $c_g$ 在交换端点后取平均。在任一端 $u$ 处，把另一端的值也换成 $u$ 处的值，所得 $c(u)$ 一致有界，且
$\sqrt{k_g}|c_g-c(u)|\lesssim1$。故由离散乘积法则这类 Laplace 算子满足 (4)，包括交换子。更具体地，对 $v\in P$ 在 $u$ 处，
$$
   \left|\sum_{g=uw} k_g c_g (v_u-v_w)\right|\lesssim s_u.
$$
常数部分用 $Qv\in B^*$ 和 $s_a\gtrsim1$，差量逐边估计。与 $H$ 函数相乘的交换子另有一个能量项，同样成立。

取边 $g=uw$，记 $\sigma_g=\min(s_u,s_w)$，$\mu_i(g)=\min(t_i(u),t_i(w))$，以及 $\nabla_g z=\sqrt{k_g}(z_u-z_w)$。由[局部空间 (2)](saddle-scale.md#空间与约定)和生成元有
$$
 \begin{array}{c|cccc}
 z\text{ 的单位球}& H & P & J_i & C_i\\ \hline
|\nabla_g z|\ \text{的上界}& C\min(1,\sqrt{k_g}) & C\sigma_g & C\mu_i(g)
                                     & C\sigma_g(\mu_i(g)+\rho_{uw}).
\end{array}                                                         \tag{11}
$$
最后一项取较小 $t_i$ 的一端为基点展开差，另一端的值用 $\rho_{iw}\le\rho_{iu}+\rho_{uw}$。当它和第一栏相乘时，由 $\sqrt{k_g}\rho_{uw}\lesssim \sigma_g$ 得到上界 $C\sigma_g\mu_i(g)$。这样弱边也允许以任意速率趋于零。

一次微分的边系数另乘 $\kappa_{iu}+\kappa_{iw}$，绝对值至多为 $C\min(1,s_i^2/\mu_i(g)^2)$。由能量的双线性形式与 (11)，立即有 (5) 第一行。对第二行的两个逐点界，先取 $\psi$ 部分。在节点 $u$ 处将 $\psi_{iw}$ 改成 $\psi_{iu}$ 加差量。对 $v\in P$，常值部分已经有 $O(|\psi_{iu}|s_u)$，差量的每一项为
$$
                     O\big(|\nabla_g \psi_i|\,|\nabla_g v|\big).
$$
乘以 $|w_u-w_i|$，$w\in P$，用
$$
    |w_u-w_i|\,|\nabla_g\psi_i|\lesssim s_i ,
$$
来自 $\|(w-w_i)\psi_i\|_H\lesssim s_i$，以及
$|\psi_{iv}|s_v\lesssim s_i$ 对任意 $v$。对 $x=(v-v_i)(w-w_i)$，先用乘积公式，除去两个刚估过的项，只多出
$(|\psi_{iu}|+|\psi_{iw}|)\sigma_g^2\lesssim s_i s_u$。单独的坐标项只作用于 $i$ 的邻边。在 $u=i$ 处第一种乘子为零；在 $u\ne i$ 处只须用
$k_{ui}\rho_{ui}^2\lesssim s_i s_u$。对中心平方在 $u=i$ 处也用同一估计，结果为 $O(s_i^2)$。

两次微分的边权系数是一端的 $\kappa_{il,u}$ 或两端的一阶系数的积。由 (5)、(6)，系数有界，且乘 $\sigma_g\mu_i(g)$ 或 $\sigma_g\mu_l(g)$ 后至多为 $C s_i s_l$。所以相应双线性型有 (6) 的估计。

## 迹项的零阶与一阶

以下在右端出现 $S$ 时，只使用严格较低次数的完整估计。由[迹恒等式](saddle-scale.md#对角与迹的两个用法)，对 $u,x\in H$，
$$
          u^{\mathsf T}S x
           =\operatorname{tr}\{h\longmapsto (r^2 u)\circ M\partial[h]Y\, x\}
$$
有界。$x\in P$ 时第 $j$ 项直接用 $Y_j P\subset s_j H^*$，得 $S:P\to B^*$。在 $[v,S]x$ 的 $j$ 项中，用
$(v_j-v)x\in I_j$，便得 $[v,S]:H\to B^*$。

一次指定微分为
$$
 \partial_i(S x)_j=r_j^2\left[
         \big(P_i Y_j x + M Y_{ij}x\big)_j
                        +2\kappa_{ij}(M Y_j x)_j\right].            \tag{12}
$$
$H,H$ 界中前两项用迹，最后项直接用逐点有界。测试 $J_i,H$ 时，由零行、列和可把 $J_i$ 腿取为 $z\in I_i$。对第一项在迹中用 $P_i:H^*\to s_i E_i$；对第二项应将 $Y_{ij}$ 看成 $\partial_j Y_i$，在迹中有 $Y_i:H\to s_i J_i^*$，再用 $M:J_i^*\to E_i$。两处乘 $z$ 后都在 $s_i H$。末项用 $|z_j\kappa_{ij}|\lesssim s_i$。

测试 $J_i,J_i$ 时同理，第一项用 $Y:J_i\to E_i^*$ 和 $P_i:E_i^*\to s_i^2 E_i$，第二项用 $Y_i:J_i\to s_i^2 J_i^*$。末项由 (3) 得 $| (M Y_j x)_j|\lesssim s_j+\rho_{ij}$，再用 $\kappa_{ij}$ 的平方权。

还要测试 $H,C_i$。留意下列两个界，对任意 $x\in C_i$，
$$
                \|Y_j x\|_{H^*}\lesssim s_j t_i(j),\qquad
                \|Y_j x\|_{E_i^*}\lesssim s_j.                     \tag{13}
$$
第一个由 (3) 和 $Y_j(H,C_j)$。对第二个，若 $x=(v-v_i)(w-w_i)$，用
$$
 Y_j x=(v-v_i)Y_j w+(w-w_i)Y_j v
                                    +[v,[w,Y_j]]\mathbf1 .
$$
这里 $Y_j\mathbf1=0$。最后项用
$Y_j((v-v_j)(w-w_j))-(v-v_j)Y_j w-(w-w_j)Y_j v$
表示，故在 $s_j B^*$，由 (5) 第二行得出。前两项由 $Y_j P\subset s_j H^*$ 与 $E_i$ 的定义控制。于是 (12) 第一项逐点配对 $P_i e_j$ 和 $Y_j x$，用
$\|P_i e_j\|_{E_i}\lesssim s_i^2/s_j$，得到 $O(s_i^2)$。第二项用迹，取 $Y_i C_i\subset s_i^2 H^*$。末项用 (13) 首式和平方权。

最后验证 (5) 第二行。取 $x\in P$，由 (8)、(9) 的同类界，
$$
     |(P_i Y_j x)_j|+|(M Y_{ij} x)_j|
           \lesssim s_i s_j/t_i(j).                                \tag{14}
$$
第一项用 $Y_jx\in s_j H^*$，第二项用 $Y_{ij}x\in s_i s_j J_i^*$。乘 $|v_j-v_i|$ 即够。末项亦然。若 $x\in C_i$，(12) 第一项由 (13) 末式及 $P_i:E_i^*\to s_i H$ 为 $O(s_i s_j)$；第二项用 $Y_{ij}(H,C_i)$；末项用 (13) 首式及 $|\kappa_{ij}|t_i(j)\lesssim s_i$。这就完成零阶及一次指定微分的余项估计。
