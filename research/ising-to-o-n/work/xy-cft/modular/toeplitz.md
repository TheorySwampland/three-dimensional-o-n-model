# 低能联合时间位移的 Toeplitz 收缩

**研究推导，待复核。** 取三维最近邻零场 XY，$\beta_\chi$ 下真自由平面，格距 $1/R$。两坐标开矩形 $U,W$ 满足 $\bar U\subset W$，记 $A=U$ 的量子因子，$B=W^c$ 的整个量子因子。以下符号中的 $A,B$ 也表示其 Hilbert 因子。令 $H$ 是原格能量，$P_h=\mathbf1_{H\le h}$。本页给出[联合双交换](../intersect/rectangle.md)以外的范数估计。目标是让一组含**不同频率**的联合位移在实时间上具有接近一的矩阵范数。无需压强余项一致有界。

## 结论

取充分小的固定 $\gamma>0$ 与平滑单调函数 $h_*$，它在零附近为恒等，在某固定 $h_1$ 以上为正的常数 $d_*$。置
$$
      G=\gamma R h_*(H),\qquad P=P_{\lambda},\qquad
      F_Z(t)=P\sum_i Y_i e^{itG} X_i P,\qquad Z=\sum_i X_i\otimes Y_i,
                                                                        \tag{1}
$$
$X_i\in\mathcal B_A,Y_i\in\mathcal B_B$。$F_Z$ 对 $Z$ 有正规完全有界延拓，允许任意辅助空间上的联合输入，原格算子张量恒等。设
$$
       B_Z(t)=e^{-itG}F_Z(t).
$$
对某个 $0<\nu<1$，取固定实 Gevrey 阶 $1/\nu$ 的 $0\le\chi\le1$，支在 $(-\pi,\pi)$ 内且在零附近为一。$h_*$ 亦取此阶。存在固定 $m_0,\lambda,\delta>0$，$M=\lfloor m_0 R\rfloor$，对任意联合收缩 $Z$ 有
$$
 \boxed{\quad
    \left\|\left[
       \int_{-\pi}^{\pi}e^{i(j-k)t}\chi(t) B_Z(t)\,\frac{dt}{2\pi}
                         \right]_{|j|,|k|\le2M}\right\|
                                      \le 1+O(R^{-\delta}).
       \quad}                                                        \tag{2}
$$
可以要求 $\gamma\lambda < m_0/100$。以下参数对任意固定有限组严格矩形可以共同选取。正时间不再用格步计，$t$ 已经吸收固定的物理比例。

## 次指数的幂次

先取任意固定 $h$，使用[矩形的三个留白](../intersect/rectangle.md)及[带联合外部的核展开](../intersect/joint.md#同层乘积的有限余维)。存在固定 $\mu<1$ 使对任意 $a>0$，可取有限秩映射 $Q$，
$$
 \begin{split}
 Q(X)&=\sum_{j=1}^{r}\omega_j(X)X_j,\qquad
       r\le e^{C_a R^\mu},\qquad \|\omega_j\|\le1,\quad\|X_j\|\le2,\\
 \big\|X\mapsto \big(Y\mapsto
          P_h(X-QX) Y P_h\big)\big\|_{\rm nuc}&\le e^{-aR}.           \tag{3}
 \end{split}
$$
核范数按第一变量的正规泛函和第二变量的正规完全有界映射计算。只取 $Y=1$ 亦可。说明第一行的严格幂次。由[柱曲率的幂次](../intersect/stiff.md#单键能量)和[三轴加倍](../../continuity/onset.md)，边长 $k$ 的周期立方图配分扣除体积主项的对数至多 $C k^{1-\delta_0}$，某个 $\delta_0>0$。确实每步压强增量至多 $C k^{-2-\delta_0}$，向大尺度求和即可。按[末截面的热迹](../action/rank.md#任意高的能量)，当 $k$ 是该处允许的二进比例，$n\asymp R$，有
$$
       \log\operatorname{Tr} T^k\le C (n/k)^2 k^{1-\delta_0}
$$
其中 $T$ 是该截面顶谱归一的正转移。取 $k\asymp R^{1-\delta_0/(2+\delta_0)}$。坐标截点为固定倍数 $L_0\asymp R$ 时，低能秩的对数至多
$k L_0/n+C n^2 k^{-1-\delta_0}=O(R^{2/(2+\delta_0)})$。固定次数的矩阵坐标不改变幂次。余项仍用[相邻差展开](../intersect/amplify.md#从算子范数到完全有界范数)求和，允许为每个 $a,h$ 加大 $L_0$ 的固定倍数。故可取 $\mu=2/(2+\delta_0)$。

取 $\mu<\rho<\nu<1$。由[严格嵌套矩形的高斯界](duality.md#矩形)及[改动高能谱 (4)](../energy/frequency.md#改变高能谱)，可取上述 $h_*$ 及固定 $\lambda_2>0,\gamma>0$，$h_*(b)=b$ 对 $0\le b\le 4\lambda_2$，使 $|t|\le\pi$ 时
$$
 \left\|P_{\lambda_2}[X,\beta_t(Y)]P_{\lambda_2}\right\|
       \le C e^{-cR^\nu}\|X\|\,\|Y\|,
          \qquad \beta_t(Y)=e^{-itG}Ye^{itG}.
$$
同样成立于任意固定阶 $t$ 导数和带任意独立外辅助的 $Y$。此式也有核范数界 $C e^{-c'R^\nu}$。事实上把中间 $e^{\pm itG}$ 写为标量和支在 $P_{h_1}$ 的一项。用 (3) 的 $1-Q$ 部分，前者用 $XY$，后者用 $P_{h_1}X P_{h_1}$，两者的尾均指数小。对 $Q$ 的每个坐标用上式，因 $\mu<\nu$ 得结论。这证明 (1) 允许的正规延拓，并有
$$
        \|F_{\cdot}(t)\|_{\rm cb}\le e^{C R^\mu},\qquad
        \|F_Z(t)-e^{itG}F_{Z^*}(t)^*e^{itG}\|
                      \le e^{-cR^\nu}\|Z\|.                          \tag{4}
$$
第一式对全实轴，第二式对 $|t|\le\pi$，亦含一阶导数。将上面的对易式左乘或右乘 $e^{itG}$ 即得第二式。取 $100m_0<\gamma\lambda_2$，再取 $0<\lambda< m_0/(100\gamma)$。

## 将一侧放到额外因子

记 $P'=P_{h_1}$、$P_2=P_{\lambda_2}$。定义
$$
      Y_l=\int\chi(t)e^{ilt}\beta_t(Y)\,\frac{dt}{2\pi},
                                \qquad |l|\le4M .
$$
则每个映射
$$
       X\longmapsto
          \big(Y\longmapsto P_2[P'X P',Y_l]P_2\big)
$$
均有核范数 $O(e^{-cR^\nu})$。上一节已给去掉 $P'$ 的断言。差项之一含
$$
      P_2 X(1-P')Y P_2
          \int\chi(t)e^{it(l+G-\gamma R d_*)}\,\frac{dt}{2\pi}.
$$
首因子由 (3) 的两种读法有核范数 $e^{O(R^\mu)}$。第二因子在 $P_2$ 上由频率间隔及 Gevrey 界有 $O(e^{-cR^\nu})$ 范数。另一项同理。

有一份 $\mathcal H_A$ 上的正规态 $\omega$，令 $\zeta$ 为它在 $A_0 A_1$ 上的纯化，$A_0$ 是 $A$ 的拷贝，$A_1$ 只取最小的纯化空间，$V\xi=\zeta\otimes\xi$。存在正算子 $D$ 作用于 $A_1\otimes\mathcal H$，在 $1-P'$ 上补零，满足
$$
 \begin{gathered}
       P'XP'=V^* D\, X_{A_0} V,\qquad  \|D\|\le e^{C R^\mu},\\
       \big\|Y\longmapsto P_2[D,Y_l]P_2\big\|_{\rm cb}
                                 \le e^{-c R^\nu}.                  \tag{5}
 \end{gathered}
$$
说明如何同时规范所有坐标。取 $X\mapsto P'XP'$ 的展开，其系数范数和乘相应算子范数至多 $e^{C R^\mu}$。再取所有上述交换的展开，先乘 $e^{c_1R^\nu}$，$c_1>0$ 充分小，使其核范数之和不超过一。对每个展开分别按所用系数泛函的迹类矩阵的绝对值及伴随的绝对值、加权相加，再除以该展开的总费用，得到一份质量二的正泛函。最后对这 $O(R)$ 份取等权平均并归一。

对任一展开 $\sum f_j\otimes T_j$，各 $f_j$ 在此纯化中的代表为 $A_1$ 上的矩阵 $D_j$，使 $f_j(X)=\langle\zeta,X D_j\zeta\rangle$。具体地，把 $f_j$ 的矩阵先转置，再在 $\omega$ 对角基中用对应权的逆平方根两侧夹持。零空间不需要取逆。若以 $D_j^+,D_j^-$ 表示两个绝对值的代表，则
$$
   \begin{pmatrix}D_j^+&D_j\\D_j^*&D_j^-\end{pmatrix}\ge0,\qquad
       \sum_j\|T_j\|_{\rm cb}D_j^\pm\le C R\,C_* I ,
$$
$C_*$ 为本展开的总费用。因而 $\sum_j D_j\otimes T_j$ 给出的代表范数至多 $C R C_*$，映射值时在每一级使用相同的分块不等式。可先按有限和的矩阵元计算，再用两项正级数的尾控制弱收敛。代表唯一，因为 $X_{A_0}\zeta$ 的线性包稠密。第一份的代表 $D$ 由完全正性为正，见[纯化证明](balance.md#近似边缘的两个检验)。交换的代表按唯一性正是 $P_2[D,Y_l]P_2$，还原放大即得 (5)。

## 有界频率标号

把 $Z$ 的 $A$ 部分放到 $A_0$ 上，其余仍在物理 $B$ 和原辅助上，得收缩 $\widetilde Z$。再加有限标号 $|j|\le 2M$，取分块矩阵
$$
     T_{jk}=\int e^{i(j-k)t}\chi(t)e^{-itG}\widetilde Z e^{itG}
                                                   \,\frac{dt}{2\pi}.
$$
$T$ 是收缩，因为是单位圆周上收缩值乘子的 Fourier 压缩。由 (5) 对额外的 $A_0$ 也作放大，
$$
                   \|P_2[D,T]P_2\|\le e^{-c R^\nu}.
$$
同理对 $T^*$ 成立。先把 $Z$ 取有限张量，再作有界超弱极限即可。

记 $J_{\rm f}e_j=je_j$。若按
$\mathcal E=G-J_{\rm f}$ 作单位能量格的分解，令 $E_m=\mathbf1_{[m,m+1)}(\mathcal E)$，则
$$
       \|E_m T^{\#} E_n\|
                     \le C(1+M)e^{-c|m-n|^\nu},
                      \qquad T^{\#}=T\text{ 或 }T^* .                \tag{6}
$$
事实上积分中的矩阵是每个分块均为 $\widetilde Z$ 的固定算子在 $\mathcal E$ 下的演化，固定算子范数至多 $4M+1$。提出标量相位 $e^{-it(m-n)}$ 后，两端余下的生成元范数至多一，分部积分即得 (6)。对词长 $l$ 的乘积，(6) 的前因子换成 $(C(1+M))^l$，并可把 $c$ 换成 $c/2$。这是将分块行和、列和按 $e^{c|m-n|^\nu/2}$ 加权，利用 $|\cdot|^\nu$ 的次可加性。

从 $P$ 到 $1-P_2$ 的 $\mathcal E$ 间隔至少为
$\gamma R(\lambda_2-\lambda)-4M$，为固定正比例。因此对所有长度不超过 $2 R^\rho$ 的词 $W$，
$$
                 \|(1-P_2) W P\|\le e^{-c_2 R^\nu}.
$$
这里总计的频率移动只用一次 $4M$，与词长无关。由 (5)，在两端限于 $P$ 时可以在每个这样的词中移动一次 $D$ 穿过所有字母，误差 $O(e^{-c_3R^\nu})$。逐次移动时，交换子两侧都是前缀和后缀；先把它们向 $P_2$ 外的部分舍掉，$\|D\|$ 可由 $\mu<\nu$ 吸收。

## 迭代平方

取 $P$ 内任意两单位向量并用 $V$ 提升为 $\xi,\eta$，含全部标号和辅助。则
$\langle \xi,D\xi\rangle=\langle\eta,D\eta\rangle=1$。记 $W_0=T$，$W_{j+1}=W_j^*W_j$。由 Cauchy 和上节有
$$
 |\langle\xi,D T\eta\rangle|^2
     \le\langle T\eta,D T\eta\rangle
     \le |\langle\eta,D W_1\eta\rangle|+e^{-c_3 R^\nu}.
$$
以后将 $\xi$ 换成 $\eta$，一直用到 $2^j\le R^\rho<2^{j+1}$。末项绝对值至多 $e^{C R^\mu}$。若在每步的上界中以一为下限，误差只需作为 $1+e^{-c_3 R^\nu}$ 的乘法因子，开方后指数之和至多一。于是
$$
                 |\langle\xi,D T\eta\rangle|
                   \le 1+O(R^{\mu-\rho}).
$$
压回 $V$，由 (5) 得 (2) 中 $\beta_t(Y) X$ 换成 $P' X P'\beta_t(Y)$ 的结论。去掉 $P'$ 的误差已在 (5) 前逐频给出，换回次序则用 (4)。两者都可对联合 $Z$ 使用，因正规切片的完全有界范数等于其泛函范数。至多线性多个标号不改变指数小量，得到 (2)。该式只对位移组合的矩阵成立，未将真实格点上不同时间的两个因子当成严格对易。
