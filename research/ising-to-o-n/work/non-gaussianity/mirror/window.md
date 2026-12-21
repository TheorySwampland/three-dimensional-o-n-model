# 有限的镜面窗口和带噪薄层

取[非线性镜面预测](../../large-charge/predictgap.md)的三维临界 XY 自由态、固定非负光滑正时间窗 $w$、$Z_R(f)$ 和 $U=U_R=Z_R(w)$。用 $\Pi_k$ 表示时间 $-k$ 的整层，$P_k$ 表示给定时间不超过 $-k$ 的自旋的条件期望，$P=P_0$。对真自旋或带噪记录 $Y$ 写 $T_Y U=\mathbb E[U\mid Y]$。额外噪声都独立于格点态。

## 结论

令 $R\ge1$，$0\le h\le k\le R$ 为整数，$M\ge M_0(w)$，取
$$
 D(k,h,M)=\{x=(x_1,x'):\ |x_1+k|\le h,\ |x'|_\infty\le \lfloor MR\rfloor\}.
$$
若 $Y$ 给出 $D(k,0,M)$ 的真自旋，则
$$
 \boxed{\quad\|PU-T_Y U\|_2^2\le C(k/R+1/M).\quad}                    \tag{1}
$$
若 $Y$ 只给出 $D(k,h,M)$ 中各点的 $\sqrt t\,s_x+Z_x$，$Z_x$ 为独立标准二维高斯，$t\ge0$，则
$$
 \boxed{\quad\|PU-T_Y U\|_2^2
       \le C\big(k/R+1/M+\exp[-c(2h+1)\min(t,1)]\big).\quad}         \tag{2}
$$
常数只依赖于模型与 $w$。任一估计都允许加入其它由过去及独立噪声生成的记录。这里可以在所有大尺度使用同一对常数，无需任何放大比或高斯极限假设。

## 反射差

$\vartheta_k$ 表示相对 $\Pi_k$ 的反射，$U'=\vartheta_k U$。由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，$P_k U$ 只读 $\Pi_k$，有
$$
 \|P_k U\|_2^2=\mathbb E[\bar U U'],\qquad
 0\le\|PU\|_2^2-\|P_k U\|_2^2\le Ck/R .                              \tag{3}
$$
最后一项把关于零面和关于 $-k$ 面的反射窗相减。系数差在乘归一化前至多为 $Ck/R$，支在固定倍数的 $Q_R$ 内。用[两尺度估计 (1)](../../infrared/scale.md)的 $X_{CR}\lesssim_C X_R$ 求和即得，且 $\|U\|_2\le C$。

上述两种记录在反射下至多置换坐标，于是 $\|T_Y U\|_2=\|T_Y U'\|_2$。又因 $Y$ 只用过去和噪声，$T_Y U=T_Y(PU)$。所以
$$
 \begin{aligned}
 \|PU-T_Y U\|_2^2
 &=\|PU\|_2^2-\|T_Y U\|_2^2\\
 &\le Ck/R+\operatorname{Re}\mathbb E\big[
          \overline{(U-T_Y U)}(U'-T_Y U')\big].
 \end{aligned}                                                       \tag{4}
$$
带噪薄层并不要求在反射下逐样本固定。此处只对两个条件均值用了 Cauchy–Schwarz。

## 穿过窗口与绕开窗口

先固定 $R,k,h,M$，在充分大的有限自由盒上估计 (4) 最后一项。记 $b_x=w(x/R)/\sqrt{R^3 X_R}$，$b'_x=b_{\vartheta_k x}$。取边长 $2\lfloor MR\rfloor$ 的立方体，中心为 $(-k,0,0)$，六个格点面分别为 $S_i$。增大 $M_0$ 使两个源均在立方体内部，距每个面至少 $MR/2$。

对每对端点 $x,y$ 分别在 $b,b'$ 的支撑中，用[同号预测 (1)–(2)](../../continuity/predict-ward.md)及[带噪开路 (2)](../../continuity/noisy-path.md)。两实分量相加后，平均条件协方差实部的绝对值至多为 $G_{xy}^{\rm box}$ 乘普通标记路径上的平均存活权。触及 $S_i$ 的部分把权放大到一。余下的路经过 $D(k,0,M)$，且在 $D(k,h,M)$ 中至少访问 $2h+1$ 个不同的点。精确情形这部分权为零。带噪情形按[每个走过的点](../../continuity/noisy-path.md#每个走过的点)先给定离散路，再对各点最后一次的参数积分，得到 $\exp[-c(2h+1)\min(t,1)]$ 上界。

同号预测的另一方向把 $G_{xy}^{\rm box}\Pr_{xy}(\gamma\cap S_i\ne\varnothing)$ 控制在给定 $S_i$ 的真自旋所作的两端预测的实内积之下。乘 $b_x b'_y\ge0$ 求和。写 $T_i$ 为给定 $S_i$ 的条件期望，$a$ 为上述零或指数项，则有限盒中有
$$
 \left|\operatorname{Re}\mathbb E
     \big[\overline{(U-T_Y U)}(U'-T_Y U')\big]\right|
 \le a\,\mathbb E[\bar U U']
            +\sum_{i=1}^6\|T_i U\|_2\|T_i U'\|_2 .                  \tag{5}
$$
只用一份有限盒内的路径律。没有令这个盒同时关于七个面反射对称。

(5) 可传到自由态。固定有限窗上自旋边缘密度依 Gibbs 更新为一族等度连续、有一致正下界的函数，弱收敛给一致收敛。加入相同观测核后密度比的一致界仍保留，故有限窗上有界测试的条件均值内积也收敛。这里固定 $R$，只需测试有界，无须一致于 $R$ 的密度界。

最后在无限态把 $S_i$ 扩为所在整面，$T_i U$ 的范数只会增大。按相应方向用 (3) 的第一式，平方范数由 $U$ 和它关于这个远面的镜像作内积控制。两窗距离至少 $MR$，故[滑动红外界 (1)](../../infrared/scale.md)给
$$
 \|T_i U\|_2^2\le C\frac{R^3}{X_R}\frac{X_R}{R^2(MR)}\le C/M .
$$
$U'$ 同理。由 (4)–(5) 得 (1)–(2)。

## 在线性预测差上的应用

取[相邻放大比条件 (1)](../../large-charge/predictgap.md)的半径。该文的 $F_R$ 满足 $\|F_R\|_2\le C$、与过去全部自旋及其共轭正交，并且 $\operatorname{Re}\mathbb E[\bar F_R PU]\ge\epsilon/2$。因此有固定 $\delta>0$、$M,A<\infty$ 和 $c_0>0$，只给出
$$
       -\delta R\le x_1\le0,\qquad |x'|_\infty\le MR,\qquad
                         Y_x=\sqrt{A/R}\,s_x+Z_x                      \tag{6}
$$
就有 $\operatorname{Re}\mathbb E[\bar F_R T_Y U]\ge c_0$。确实可先取 $\delta$ 小、$M$ 大，再取 $k=h=\lfloor\delta R/2\rfloor$ 和 $A$ 充分大，应用 (2)。由 $F_R$ 的正交性，(6) 中所有记录的任意线性组合及其均方极限与 $F_R$ 的内积仍为零。

因而在[平方泡图比较失败的序列 (3)](../../large-charge/positiveobstacle.md)上，只要能证明每个固定窗口、每个固定 $A$ 的此种非线性增益趋零，就能排除失败。给出的单点精度 $A/R$ 趋零。整个薄层含 $O(R^3)$ 个点，不能仅从有限个磁窗的联合高斯极限推出这一步。
