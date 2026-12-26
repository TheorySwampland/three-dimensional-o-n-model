# 任意嵌套矩形的两份线性能量界

**研究推导，待复核。** 取三维最近邻零场 XY 在 $\beta_\chi$ 的真自由整面。用[联合时间位移](toeplitz.md)及[单投影导数](fejer.md)，将[混态二分](balance.md)加强为一个带**两份部分和能量控制**的结论。不要求二进压强平均或既有临界幂律。

## 格点定理

设 $U,W$ 是两个任意固定有界坐标开矩形，$\bar U\subset W$。格距 $1/R$，$H=-\log A$ 是原格能量，$P_l=\mathbf1_{[0,l]}(H)$。存在常数 $\lambda>0,\kappa>0$ 和 $0<\sigma<1$，以及两个真实时间零面有界自伴算子 $K_{\rm in},K_{\rm out}$，满足
$$
 \boxed{\begin{aligned}
     &\operatorname{supp}K_{\rm in}\subset W,\qquad
                \operatorname{supp}K_{\rm out}\subset U^c,\\
     &\|K_{\rm in}\|+\|K_{\rm out}\|\le e^{C R^\sigma},\\
     &\|P_\lambda(H-K_{\rm in}-K_{\rm out})P_\lambda\|
                                  \le e^{-R^\sigma},\\
     &\|P_l K_{\rm in}P_l\|+\|P_l K_{\rm out}P_l\|
                     \le C(l+R^{-\kappa})\qquad(0\le l\le\lambda).
 \end{aligned}}                                                      \tag{1}
$$
更精确地，最后一行可取权 $(H+R^{-\kappa})^{-1/2}$ 在两侧夹持 $P_\lambda K_{\rm in} P_\lambda$ 及 $P_\lambda K_{\rm out}P_\lambda$ 后各有常数范数上界。两份都可以不定号。$\sigma$ 可在[联合位移的幂次](toeplitz.md#次指数的幂次) $\mu,\nu$ 之间任选。任意固定有限组矩形可用共同的 $\lambda,\kappa,\sigma$。尚未将不同区域的二分同时变成同一份可加能量密度。

## 加权的对偶估计

令 $A,B$ 也分别表示量子区域 $U,W^c$ 的 Hilbert 因子，第三因子为余下的 $C$。用前引导数定理的 $P=P_\lambda,G=\gamma R h_*(H), b_R=R^{1-\kappa}$，置 $J=G+b_R$，并令
$$
                    T=\|J^{1/2}D J^{1/2}\|_1 .
$$
这里 $D=D_1+D_2$，$D_i=P D_i P$ 自伴迹类。欲证
$$
 \begin{split}
   |\operatorname{Tr} G D_1|
       \le C T+e^{-2R^\sigma}\sum_i\|D_i\|_1
            +e^{C R^\sigma}
                 \big(\|\operatorname{Tr}_A D_1\|_1+
                            \|\operatorname{Tr}_B D_2\|_1\big).
 \end{split}                                                         \tag{2}
$$
设 $\|D_1\|_1+\|D_2\|_1=1$，两份边缘迹范数之和记为 $s$。只需处理
$s\le e^{-C_0 R^\sigma}$，$C_0$ 可取任意大固定常数。

先构造同一份纯化。记
$$
 S=J^{-1/2}|J^{1/2} D J^{1/2}|J^{-1/2}
                 +\eta (|D_1|+|D_2|),\qquad \eta=e^{-10R^\sigma}.
$$
存在 $P$ 内带同一辅助标号 $Z$ 的向量 $\Psi,\Xi_1,\Xi_2$，写 $\Theta=\Xi_1+\Xi_2$，使
$$
 \begin{aligned}
   &\operatorname{Tr}_Z|\Psi\rangle\langle\Psi|=S,\qquad
     \operatorname{Tr}_Z|\Psi\rangle\langle\Xi_i|=D_i,\qquad
       \|\Xi_i\|\le\eta^{-1/2},\\
   &\|J^{1/2}\Psi\|^2\le T+C R\eta,\qquad
     \|J^{1/2}\Theta\|^2\le T .                                     \tag{3}
 \end{aligned}
$$
把向量看作 Hilbert–Schmidt 矩阵，取 $\Psi=S^{1/2}$，$\Xi_i^*=S^{-1/2}D_i$，其中均在正支撑内取最小范数解。由 $S\ge\eta |D_i|$ 得第三个界。对和的估计，写 $V=J^{1/2} D J^{1/2}$。$S$ 支配 $(J^{-1/2}|V|^{1/2})(J^{-1/2}|V|^{1/2})^*$，故
$S^{-1/2}D J^{1/2}$ 等于一收缩乘 $\operatorname{sgn}(V)|V|^{1/2}$。这些逆号的解释都只需将不等式给出的有界映射从像空间延至闭包，零空间补零。因此 (3) 在无限维及 $D$ 有核时亦成立。

## 两个不同的消去向量

对联合 $ABZ$ 上算子 $L$，令
$$
  \Lambda_1(XY)=P X G Y P,\qquad
  \Lambda_2(XY)=P Y G X P
$$
按矩阵层级延拓。$X,Y$ 依次在 $A,B$ 上，辅助标号线性带入。对 $i=1,2$ 构造正规泛函
$\lambda_i(L)=\langle\Xi_i,\Lambda_i(L)\Psi\rangle$。
取 $E\in\mathcal B_{AZ},F\in\mathcal B_{BZ}$。由[一次纯化的 (5)](balance.md#近似边缘的两个检验)，
$$
       |\lambda_1(E L)|\le e^{C R^\mu}\|\Psi\|\|E^*\Xi_1\|\|L\|,
       \quad
       |\lambda_2(F L)|\le e^{C R^\mu}\|\Psi\|\|F^*\Xi_2\|\|L\|.
                                                                        \tag{4}
$$
确实该处纯化论证只要求两向量都在 $P$ 内，并不使用同一纯化标号上的特殊符号矩阵。对 $G-\gamma R d_* I$ 用[核界 (3)](toeplitz.md#次指数的幂次)于 $P_{h_1}$，标量部分直接有此界。

设 $R_0$ 是 $\Psi$ 在 $ABZ$ 上的约化，$R_i$ 是 $\Xi_i$ 在该处的约化。由 (3)，$R_0,R_1$ 的 $AZ$ 边缘保真度至多 $s$，$R_0,R_2$ 的 $BZ$ 边缘保真度亦至多 $s$。按[两个检验](balance.md#近似边缘的两个检验)的构造，取同一投影 $\Pi$ 使
$$
 \|(1-\Pi)\Psi\|+\|\Pi\Xi_1\|+\|\Pi\Xi_2\|
                   +|\lambda_1(\Pi)|+|\lambda_2(\Pi)|
                           \le e^{C_1 R^\sigma}s^{1/8}.             \tag{5}
$$
为明确尺度，可先分别在 $AZ,BZ$ 上取两个检验，误判质量各至多 $s$。由 (4)，对应泛函的绝对值在各自检验上的质量至多 $e^{C R^\sigma}\sqrt s$。真空向量在此换成 $\Psi$，全部向量和泛函的范数均至多 $e^{C R^\sigma}$。用 $R_1+R_2+|\lambda_1|+|\lambda_2|$ 作为第二份正迹类与 $R_0$ 比较，保真度至多 $e^{C R^\sigma}s^{1/4}$。再取一次共同检验及迹类 Cauchy 即得 (5)，$C_1$ 不依赖 $C_0$。

由[交换子逐阶的实轴界 (4)](toeplitz.md#次指数的幂次)在零点求导，
$$
       P(G\Pi+\Pi G)P=\Lambda_1(\Pi)+\Lambda_2(\Pi)
                                      +O(e^{-cR^\nu}) .
$$
在 $\Xi_1,\Psi$ 间配对，以 (5) 代换，得
$$
   \operatorname{Tr} D_1 G
       =\langle\Theta,\Lambda_2(\Pi)\Psi\rangle
                    +O(e^{C_2 R^\sigma}s^{1/8}+e^{-c'R^\nu}).
$$
这里先消去了第一份交叉项，再将第二份的左向量从 $\Xi_1$ 换成 $\Theta$，误差恰为 $\lambda_2(\Pi)$。对余项用[单投影导数 (1)](fejer.md#断言)。因 $\Lambda_2(\Pi)=D_\Pi$，由 (3)、(5) 得
$$
     |\operatorname{Tr}D_1 G|
       \le C T+C R\eta +C e^{C_3R^\sigma}s^{1/8}+C e^{-c'R^\nu}.
$$
取 $C_0$ 充分大，得 (2)。

## 同时分离

在 $P$ 内的两份自伴算子空间中比较 $(PGP,0)$ 与
$$
       (Z+P K_2 P,\quad Z-P K_1 P),\qquad
         -C P J P\le Z\le C P J P .
$$
$K_1,K_2$ 依次支在 $AC,BC$，范数至多 $e^{C R^\sigma}$。给两个坐标各加半径 $e^{-2R^\sigma}$ 的自伴球。所得超弱紧凸集对 $(D_1,D_2)$ 的支撑函数正是 (2) 右边，故包含所求点。于是 $P K_1 P$ 与 $Z$ 相差至多 $e^{-2R^\sigma}$，$P K_2 P$ 与 $PGP-Z$ 相差同样小。除以 $\gamma R$ 即得 (1) 和带权加强式。该分离只在同一组嵌套矩形上进行。若把内算子继续分解，必须重新控制新的两端和新的能带，不能仅对压缩恒等式逐项取空间偏迹。
