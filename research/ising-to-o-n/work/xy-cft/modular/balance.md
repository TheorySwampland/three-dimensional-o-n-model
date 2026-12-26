# 双交换子与两份低能边缘

**研究推导，待复核。** 以下是从双交换子的联合界到能量分解的算子论步骤。只作一个二分，不要求对数组中不同测试状态共同选择纯化。近似结论使用一个量子二元检验；精确边缘时连这个检验也可以省去。

## 一次二分

设 $\mathcal H=\mathcal H_A\otimes\mathcal H_B\otimes\mathcal H_C$，$P\le P'$ 是正交投影。设 $K=K^*=P'KP'$ 有界，$\|K\|\le k$。允许另加任意标量，则以下双交换子和所求低能分解不变。假设双线性式
$$
       X\otimes Y\ \longmapsto\ P[[K,X],Y]P,
       \qquad X\in\mathcal B_A,\quad Y\in\mathcal B_B
$$
在整个 $\mathcal B_{AB}$ 上有正规延拓，完全有界范数至多 $\epsilon$。具体地，有任意辅助空间 $Z$ 时，允许输入在 $ABZ$ 上联合，算子范数仍至多 $\epsilon$。另假设只在 $A$ 侧有正规展开
$$
       P' X P'=\sum_\nu f_\nu(X)T_\nu,\qquad
       \sum_\nu\|f_\nu\|\,\|T_\nu\|\le N,\qquad N\ge1.               \tag{1}
$$
$B$ 可以是整个无界外区。则对任何迹类自伴 $D=PDP$，$\|D\|_1\le1$，写
$$
        s=\|\operatorname{Tr}_A D\|_1+\|\operatorname{Tr}_B D\|_1 ,
$$
有
$$
 \boxed{\qquad
       |\operatorname{Tr} DK|\le \epsilon+C k\sqrt N s^{1/8}.
       \qquad}                                                       \tag{2}
$$
若只考虑 $s=0$，可以去掉 (1)，只需双交换子的联合界。

特别地，任给 $\eta>0$，有自伴 $K_{\bar A}$ 支于 $BC$、$K_{\bar B}$ 支于 $AC$，使
$$
 \begin{split}
   \|P(K-K_{\bar A}-K_{\bar B})P\|&\le \epsilon+\eta,\\
       \max(\|K_{\bar A}\|,\|K_{\bar B}\|)&\le C'k^8 N^4\eta^{-7}.
 \end{split}                                                         \tag{3}
$$
取正数标量极大值便有 $Ck\sqrt N s^{1/8}\le\eta+C'k^8 N^4\eta^{-7}s$。在 $P$ 上半径 $\epsilon+\eta$ 的自伴球，加上两份局部自伴球压缩后的和为超弱紧凸集，支撑函数恰为上式右边相应的迹范数和。对实部迹类作分离，(2) 排除严格分离，得到 (3)。

## 精确边缘

取 $D=\sum_i d_i|\psi_i\rangle\langle\psi_i|$，$\psi_i\in P\mathcal H$ 正交。在辅助空间 $Z$ 加一个正交标号 $i$，令
$$
       \Psi=\sum_i\sqrt{|d_i|}\,\psi_i\otimes e_i,\qquad
       \Xi=J\Psi,\qquad Je_i=\operatorname{sgn}(d_i)e_i .
$$
下文 $A,B,C$ 上的算子在标号上均取恒等。对 $X$ 位于 $A$、$Y$ 位于 $B$、$Z_0$ 位于辅助系统，双交换子在 $\Xi,\Psi$ 上读成
$$
  \langle\Xi,K L\Psi\rangle+\langle\Xi,L K\Psi\rangle
            -\lambda_1(L)-\lambda_2(L),\qquad L=X Y Z_0,             \tag{4}
$$
其中
$$
    \lambda_1(XYZ_0)=\langle\Xi,X K Y Z_0\Psi\rangle,\qquad
    \lambda_2(XYZ_0)=\langle\Xi,Y K X Z_0\Psi\rangle.
$$
(4) 在所有 $ABZ$ 收缩上的模至多为 $\epsilon$。

设 $s=0$。令 $\Pi$ 为所有 $(1_{ABZ}\otimes W_C)\Psi$ 的闭复张成的投影。它属于 $\mathcal B_{ABZ}$，并且 $\Pi\Psi=\Psi$。对所有作用在 $B$ 上的 $Y$ 有 $\Pi Y\Xi=0$，因为与 $W_C\Psi$ 的配对就是 $\operatorname{Tr}D W_C^*Y$。同理 $\Pi X\Xi=0$，特别 $\Pi\Xi=0$。在有限维时将 $L=\Pi$ 代入 (4)，第一项正是 $\operatorname{Tr} DK$，第二项为零。第一份交叉项也为零，理由是其迹类矩阵右端的支撑在 $AZ$ 上 $\Xi$ 的边缘支撑内，张量 $B$ 上恒等；而 $\Pi$ 与此投影正交。具体地，若 $E\in\mathcal B_{AZ}$ 是该支撑的补，$E\Xi=0$，则对任意 $L$ 将 $E$ 并入左侧 $X Z_0$ 即有 $\lambda_1(E L)=0$。$\Pi$ 的像包含在 $E$ 的像中，因为该边缘支撑张量恒等的像恰为 $\mathcal B_{BC}\Xi$ 的闭线性包，和 $\mathcal B_C\Psi$ 正交。第二份交叉项用 $A,B$ 对换。因此 (2) 在 $s=0$ 成立。

无限维而未给出 (1) 时，(4) 的两个交叉项之和有正规延拓，各项可先作用在**迹类测试**上。确实，取 $L=|u\rangle\langle v|$，定义
$$
        Q_{B e,d}=\sum_{a,i}\Xi_{a B e i}\overline{u_{a d i}},
        \qquad
        S_{A f,c}=\sum_{b,j}\Psi_{A b f j}\overline{v_{c b j}}.
$$
$e,f$ 是 $C$ 上标号，大写 $A,B$ 在下标中也作基标号。$Q,S$ 分别从 $B$ 到 $BC$、从 $A$ 到 $AC$，迹范数至多 $\|\Xi\|\|u\|$、$\|\Psi\|\|v\|$，由两份 Hilbert–Schmidt 矩阵相乘即得。第一交叉项是
$$
             \sum_{c,B,e,A,d,f}
                   \overline{Q_{B e,d}}K_{c B e,A d f}S_{A f,c}.
$$
绝对值至多 $k\|Q\|_1\|S\|_1$，只需对两份奇异值展开逐项应用算子范数。$u$ 位于 $\Pi$ 内时 $Q=0$。第二交叉项同理。故在有限秩子投影 $\Pi_n\uparrow\Pi$ 上仍有交叉项为零，先用有限张量逼近各秩一向量即可。对两项之和再用正规性得结论。

## 近似边缘的两个检验

现给定 (1)。先说明为何只须在一侧展开。将
$\beta(X)=P'XP'$ 视为 $P'\mathcal H$ 上的映射。存在 $A$ 上的正规态 $\omega$ 使
$$
                     0\le_{\rm cp}\beta
                          \le_{\rm cp} N\omega(\cdot)I .
$$
确实，对正矩阵 $[X_{ij}]$ 及一个正规泛函 $f$，将其迹类矩阵按奇异值分成向量泛函之和。于是可选质量为 $\|f\|$ 的两个正泛函 $f_1,f_2$，使 $[f(X_{ij})]$ 作为非对角块，两对角块为 $[f_1(X_{ij})],[f_2(X_{ij})]$ 的二乘二分块矩阵正。将非对角块张量 $T_\nu$，对角块各张量 $\|T_\nu\|I$ 后此性质保持。逐项相加、测试两个分量互为相反数的向量，即得上述支配，正泛函取两对角所用泛函的半和再归一。

用 $\omega$ 在一份额外 $A_0 A_1$ 上的纯化 $\zeta$，$A_0$ 是 $A$ 的拷贝，记 $V\xi=\zeta\otimes\xi$。有 $0\le D_0\le NI$ 作用于 $A_1\otimes P'\mathcal H$，满足
$$
               \beta(X)=V^*(X_{A_0}\otimes D_0)V .
$$
具体地，在 $\sum_i X_i V\xi_i$ 上用
$\sum_{i,j}\langle\xi_i,\beta(X_i^*X_j)\xi_j\rangle$
作二次型。上述支配保证它介于零和 $N$ 倍原范数平方之间。代表算子与 $A_0$ 上全部矩阵对易，在闭包外补零即得。下文也将 $D_0$ 在 $P'$ 正交补上补零，$V$ 仍按原公式作用于任意向量。

对 $L\in\mathcal B_{ABZ}$，以 $\widetilde L$ 表将 $A$ 换成 $A_0$ 后的同一算子。则
$$
   \lambda_1(L)=\langle V\Xi,D_0 K\,\widetilde L V\Psi\rangle,\qquad
   \lambda_2(L)=\langle V\Xi,\widetilde L K D_0 V\Psi\rangle .
$$
对简单张量第一式先在 $X$ 的两侧加 $P'$，用上面的表示。此时 $X_{A_0}$ 可以越过物理的 $K$ 和 $Y$。第二式同理。故两者都给正规泛函。对 $E\in\mathcal B_{AZ}$，第一式用于 $EL$ 时 $D_0$ 与 $\widetilde E$ 交换，且
$$
  \|D_0^{1/2}\widetilde E^* V\Xi\|^2
      =\langle\Xi,(\beta\otimes\operatorname{id})(EE^*)\Xi\rangle
      =\|E^*\Xi\|^2 .
$$
第二式用于 $FL$，$F\in\mathcal B_{BZ}$，直接用 $\|D_0V\Psi\|\le\sqrt N$。记 $\lambda_i(L)=\operatorname{Tr} T_i' L$，得到
$$
       \|T_1' E\|_1\le k\sqrt N\|E^*\Xi\|,\qquad
       \|T_2' F\|_1\le k\sqrt N\|F^*\Xi\|.                           \tag{5}
$$

以下 $s\le1$，$k>0$，其它情形由范数界即可。对正迹类 $R,Q$ 写
$\mathrm{F}(R,Q)=\|\sqrt R\sqrt Q\|_1$。未必归一。有投影 $E$ 使
$$
        \operatorname{Tr} R(1-E)+\operatorname{Tr} QE
          \le\mathrm F(R,Q).
$$
取 $R-Q$ 的正谱投影，左侧为
$(\operatorname{Tr}(R+Q)-\|R-Q\|_1)/2$，用[平方根迹不等式](../action/recovery.md#同时搬动一组向量)即得。

令 $R,Q_0$ 分别为 $\Psi,\Xi$ 在 $ABZ$ 上的约化。它们的 $AZ$ 边缘保真度等于
$\|\operatorname{Tr}_{AZ}|\Psi\rangle\langle\Xi|\|_1
=\|\operatorname{Tr}_A D\|_1$，
由两个纯化矩阵的极分解即可。取上述检验于 $AZ$，得投影 $E$ 满足
$$
         \|(1-E)\Psi\|^2+\|E\Xi\|^2\le s .
$$
同样在 $BZ$ 上有投影 $F$。二者无需对易。记 $Q_i=|T_i'|/(k\sqrt N)$，则 $\operatorname{Tr}Q_i\le1$。由 (5) 和极分解，
$$
       \operatorname{Tr}Q_1 E\le\sqrt s,\qquad
       \operatorname{Tr}Q_2 F\le\sqrt s.
$$
以 $E+(1-E)$ 插入 $\sqrt R\sqrt{Q_1}$ 中，分项用 Hilbert–Schmidt 不等式，得
$$
    \mathrm F(R,Q_1)\le s^{1/4}+\sqrt s .
$$
$Q_2$ 用 $F$ 得同一界。$Q_0$ 可直接用 $\mathrm F(R,Q_0)=\|\operatorname{Tr}_{AB}D\|_1\le s$。

对 $Q=Q_0+Q_1+Q_2$，
$\mathrm F(R,Q)\le\sum_i\mathrm F(R,Q_i)$，
因为前者是以 $\sqrt R\sqrt{Q_i}$ 为块的行矩阵的迹范数。于是存在同一 $ABZ$ 投影 $\Pi$ 满足
$$
              \|(1-\Pi)\Psi\|^2+\operatorname{Tr} Q\Pi
                             \le C s^{1/4}.
$$
在 (4) 取 $L=\Pi$。第一项与 $\operatorname{Tr} DK$ 相差至多 $k\|(1-\Pi)\Psi\|$，第二项至多 $k\|\Pi\Xi\|$。两个交叉项各至多
$$
       \|T_i'\Pi\|_1
             \le \sqrt{\|T_i'\|_1\operatorname{Tr} |T_i'|\Pi}
             \le C k\sqrt N s^{1/8}.
$$
合并得 (2)。这里保留了两端共享的纯化指标，并未把两份同时纯化得到的局部酉当成彼此对易。

## 用于原格时的量词

可在能量截断 $K=h(H)-h(\infty)$、$H=-\log A$ 上使用 (2)，取 $h$ 在低端为恒等，在固定高能以上恒常。于是 $P'$ 只需一个固定原始能带。取 $A$ 为充分小内方窗、$B$ 为大方窗外的任意子因子时，[联合双交换](../intersect/joint.md#结论)恰给出这样的 $K$ 与 $\epsilon=e^{-cR}$。对 $A$ 所在的固定物理盒，[低能压缩的次指数展开](../action/rank.md#无一致压强时的次指数版本)及[整层转向](../intersect/amplify.md#一块的坐标)可供 (1) 使用；具体地，在[逐层展开](../intersect/amplify.md#从算子范数到完全有界范数)中，秩乘以算子范数的界已经控制 Auerbach 分解的系数范数和。以充分大的固定倍数 $L_0$ 的物理格长为第一截点，使后续各差的核范数之和在撤去两份低能热隙后仍指数小。首项压缩 $P' Q_{L_0}(X) P'$ 直接取该页 (3) 的 $e^{o(R)}$ 项，系数范数乘对应算子范数至多二。若只知 $N=e^{o(R)}$、$\epsilon=e^{-cR}$，(3) 允许以很小的固定指数增长代价换取严格的指数精度，或以次指数代价换取任意预设的固定负幂误差。这尚未给出[圆盘判据](disk.md)所需的多片加和及部分和能带增长。
