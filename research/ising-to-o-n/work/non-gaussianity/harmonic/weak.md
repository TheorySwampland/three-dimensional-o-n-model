# 任意弱外腿在磁根尺度的混合标记

**研究推导，待复核。** 对[实锥的逐格转移](report.md)补充一根外腿。以它和内盒的二点作单位，外腿的自配方差可以任意大。关键在于让它与一枚真正格点在大场下的协方差有额外幂。为此先给出逐点粗界，再把少数较大位置一起放大。

## 设定及结论

取[格点四阶紧性](mesh.md#设定和结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点原温度的偶周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录。固定盒内实磁列为 $Y$，$n=R^3$。将 $Y$ 的同一正常数倍单位延到全格。在全文用
$$
       U=(-\mathrm iY^0,Y^\perp),\qquad A=\pi UU^\top,\qquad
                   K_{ij}=\pi Y_i^0Y_j^0 .
$$
$A$ 只在盒内取。取任意有限支撑的外腿
$$
      X=\sum_l w_l^\top U_l,\qquad
        w_l^0\ge |w_l'|,\qquad
      \max_{i\text{ 在盒内}}\sqrt n\sum_l K_{il} w_l^0\le C_0 .
                                                                    \tag{1}
$$
$w_l$ 为实向量，$w_l'$ 是横色部分。外腿可与盒内重叠。允许随格距改窗，不要求有非零下界。记
$$
        \mathcal W(z)=e^{z^\top U-z^\top A z/2},\qquad
          T^X_l=\partial_z^{\otimes l}\pi[X\mathcal W(z)]\big|_{z=0}.
$$

存在 $a,c>0$ 满足下列结论。对于任意复色场 $|h_i|\le c/(\eta\sqrt n)$，写 $\pi_h$ 为按 $e^{h^\top U}$ 归一的泛函。则
$$
 \boxed{\qquad
          \eta|\pi_h X|\lesssim1,\qquad
           \eta\|\operatorname{Cov}_h(X,U)\|_2\lesssim\eta^a .
       \qquad}                                                      \tag{2}
$$
再给任意固定 $k\ge0$ 及逐格复色标记 $|F_{l,i}|\le n^{-1/2}$。则有 $C_1$ 与 $j,k$ 无关，使
$$
 \boxed{\quad
     \eta\,\|T^X_{k+j}[F_1,\ldots,F_k,\cdot^{[j]}]\|_{\rm HS}
       \le C_k C_1^{j+1}\sqrt{j!}\,\eta^{k+a}
                                     \quad (j\ge1).
       \quad}                                                       \tag{3}
$$
$j=0$ 去掉额外幂。取任意固定数目外腿的**线性组合**，系数有界即可。特别 $X$ 可以只用一根物理色。这些式子没有用到外腿的二次矩上界。

## 放大任一小集合

先证明对 $\#B/n\le C\eta$ 可用非负密度
$$
             v=\mathbf1+\eta^{-\alpha}\mathbf1_B
$$
作包络，其中 $\alpha>0$ 固定。由[局部四阶型](mesh.md#横向真报告给出的局部质量)，
$$
        L_B\lesssim \eta^\epsilon+(\#B/n)^{1-\rho/3},
$$
第二项只须用行核的 $d^{-\rho}$ 界由近到远求和。由[局部放大](packet.md#非负权放大的代价)，取小 $\alpha$ 使 $d(v)\lesssim1$，且 $\sum_i v_i/n\lesssim1$。$d$ 已除以 $\eta^4$。

任一实闭锥标记 $F$ 满足逐点 $|F_i|\le 3v_i/\sqrt n$ 时，$Z=F^\top U$ 的负四阶累积量为 $O(\eta^4)$。并有 $0\le-\pi[X Z]\lesssim1$，只用 (1)。由[单腿交错 (3)](../forecast/palette.md#同一根场的全部次数)的第一行，$|s|\le c/\eta$ 时
$$
                        \eta|\pi_{sF} X|\lesssim1 .
$$
该证明中的新增单腿可以是任意实闭锥方向，其有理函数留数仍非负。由零场同时反号，只余奇次。在时间窗 $2v/\sqrt n$ 附近作逐阶极化时仅多付 $C^l$，故上式对所有 $|F_i|\le v_i/\sqrt n$ 的复窗成立。无零性由[放大包络的累积量界](packet.md#非负权放大的代价)保证，也可将收敛的对数级数取指数延拓。

在稍小的原场域内，沿任意支在 $B$ 上且逐点模至多 $1/\sqrt n$ 的方向，可取半径 $c\eta^{-1-\alpha}$ 的 Cauchy 导数。令 $u_i=|\operatorname{Cov}_h(X,U_i)|$。在各处取相位并配合未放大的全盒估计，得到
$$
          n^{-1/2}\sum_i u_i\lesssim1,\qquad
          n^{-1/2}\sum_{i\in B}u_i\lesssim\eta^\alpha
                             \quad(\#B/n\lesssim\eta).              \tag{4}
$$

## 最坏一处的协方差

再证
$$
                       \sqrt n\,u_i\lesssim\eta^{-2}.               \tag{5}
$$
先在实闭锥标记 $F$、模至多 $C/\sqrt n$ 上，取 $Z=F^\top U$，$I$ 为盒内一处固定闭锥单位读数。沿 $sZ$ 的两个附加标号取 $X,I$。由 (1) 及单腿交错，
$$
 \begin{aligned}
      l_X=-\pi X Z&\lesssim1,\qquad l_I=-\pi I Z\lesssim n^{-1/2},\\
      q_X=-\kappa(X,Z,Z,Z)/6&\lesssim\eta^2 l_X,\qquad
      q_I=-\kappa(I,Z,Z,Z)/6\lesssim\eta^2 l_I .
 \end{aligned}
$$
零场 $|\pi X I|\lesssim n^{-1/2}$，还需
$$
                         |\kappa(X,I,Z,Z)|\lesssim n^{-1/2}.
$$
由[两对的正性](../summable/average.md#两对变量的正性)拆成三种配对。若在一项 $S$ 中 $X,I$ 同对，固定另外两根非负腿作 Cauchy，用同号矩非负将两次对角值上控为相应二点积，得到 $C n^{-1/2}$。若两者分在不同对，例如 $S(X,Z;I,Z)$，仍在第一对作 Cauchy。此时 $S(X,X;I,Z)$ 和 $S(Z,Z;I,Z)$ 均至多 $C n^{-1/2}$，前者用了 $K(w^0,I)\lesssim n^{-1/2}$。各色拆成有号实窗再拆正负作上述计算，均不需 $K(w^0,w^0)$。

由[两份实平方 (2)](../forecast/factor.md#高阶变分)，所在式的 $D_{XI}\lesssim n^{-1/4}$、$P_{XI}\lesssim\eta n^{-1/4}$。在 $|s|\le c/\eta$ 内的协方差遂至多 $C n^{-1/2}\eta^{-2}$，一次项由零场反号为零。先对 $s$ 作 Cauchy，再沿闭锥极化到全部复色并缩小半径，给出 (5)。

由 (4) 首项，$B=\{i:\sqrt n\,u_i>\eta^{-1}\}$ 满足 $\#B/n\lesssim\eta$，故可对它用 (4) 次项。以 (5) 乘该项，在补集上用定义阈值，得到
$$
             \eta^2\sum_i u_i^2\lesssim \eta^\alpha+\eta .
$$
证明了 (2)。

## 在实区间上先中心化外腿

仍用 $Z=F^\top U$，先取实闭锥方向，$|F_i|\le C/\sqrt n$，$s$ 实且 $|s|\le c/\eta$。置 $\mu=\pi_{sF}$，$X_c=X-\mu X$，选 $a_0>0$ 使 $\eta\|\operatorname{Cov}_\mu(X,U)\|_2\le C\eta^{a_0}$。考虑归一泛函
$$
                      \widetilde\mu=(1+\eta^{1-a_0}X_c)\mu .
$$
它保留实稳定逼近。在外腿变量上用实常数加一次导数，再取实值即可，因为上半平面的对数导数虚部非正，非恒定时严格为负。实平移 $sF$ 亦允许。由定义，$\widetilde\mu U-\mu U$ 的二范数有界。协方差差的 Hilbert–Schmidt 范数亦有界，具体地令
$$
       B_{ij}=-\operatorname{Cov}_\mu(U_i,U_j),\quad
                         v_i=\eta^{1-a_0}\operatorname{Cov}_\mu(X,U_i)
$$
并在固定实闭锥基上计算。由[三阶微分界 (4)](../slow/array.md#实稳定多项式的一项微分界)，两张表的协方差差逐项至多
$$
                          2\sqrt{B_{ij}|v_i v_j|}+|v_i v_j|.
$$
这是将两次对数导数之差写成 $\log(1+\eta^{1-a_0}(\mu_z X-\mu X))$ 在零处的二次导数。按 $\|B\|_{\rm op}\lesssim1$ 和 $\|v\|_2\lesssim1$ 求平方和即得。$\mu$ 自身相对均值 $sAF$ 和协方差 $A$ 的误差各在相应二范数内有界，由[复域估计](wide.md#结论)。于是[稳定矩 Wick 界](../forecast/weight.md#结论)及补回有界的一、二次误差给
$$
 \begin{aligned}
    V_j(s)&=\partial_z^{\otimes j}\pi[\mathcal W(sF+z)]|_{z=0},\\
    B_j(s)&=\partial_z^{\otimes j}\pi[\eta X\mathcal W(sF+z)]|_{z=0},\\
    \|B_j(s)-\eta(\pi_{sF}X)V_j(s)\|_{\rm HS}
            &\le\sqrt{j!}\,C^{j+1}\eta^{a_0}.
 \end{aligned}                                                       \tag{6}
$$
这里直接作两张表的差，乘回 $\eta^{a_0}$ 及标记的标量 Wick 指数。后者由纯窗四阶界一致有界。

## 复盘与取系数

在 $|s|\le 2c/\eta$ 的复盘上，(6) 左侧至多 $\sqrt{j!}\,C^{j+1}\eta^{-j}$。对 $V_j$ 用[交错大圆](../forecast/dense.md#结论)。对 $B_j$ 则用两份表 $\pi$ 和 $(1+\eta X)\pi$ 作差。后一份的实稳定逼近同上，零位的均值修正是 $\eta\pi[XU]$，有界于 $C\eta/\sqrt n$ 逐点，协方差修正是此列的负外积。沿标记 $Z$ 的额外对数为
$$
                         \log(1+\eta\pi_{sF}X).
$$
其前四次导数依次是 $O(\eta^l)$，$1\le l\le4$，由 (2) 在小盘上给出的 Cauchy 界及零场 $\pi X=0$ 得到。这正是大圆估计所需的条件。

按[实区间取固定系数](../forecast/interlace.md#从实区间取固定系数)，(6) 左边取 $k$ 次导数，费用至多
$C_k\sqrt{j!}C^{j+1}\eta^{k+a_0}(1+J)^{2k}$，$J=\log(1/\eta)$。余下乘积 $\eta(\pi_{sF}X)V_j(s)$ 在 $j\ge1$ 时用 (2) 及[粗糙标记 (1)](rough.md#结论)，也有 (3) 的界。最后吸收对数及极化，给 (3)。$j=0$ 直接由 (2) 和原场的[整函数估计](entire.md#整个函数的一致阶)得到。
