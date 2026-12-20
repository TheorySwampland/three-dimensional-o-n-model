# 每个指定温度上的一荷渐近秩一

取三维最近邻铁磁 XY 的自由立方盒极限，指数为 $\beta\sum_{\langle x,y\rangle}\cos(\theta_x-\theta_y)$，$z_x=e^{\mathrm i\theta_x}$。写 $x$ 同时表示该点一单位正荷，$Z_p=e^{\mathrm i p\cdot\theta}$，$c(p)=\mu Z_p$，$G(x)=c(0-x)$，$X_R=\sum_{x\in Q_R}G(x)$，$Q_R=\{x:|x|_\infty\le R\}$。所有整数荷表均为有限支撑。以下为研究推导，尚待复核。

## 结论

对**每个**指定的 $\beta_\chi\le\beta\le\beta_m$，包括两阈值重合时的临界点，存在一列按总荷一的整数表 $p$ 编号的实数 $0<a_p<\infty$，使
$$
 \boxed{\qquad
        \lim_{|b|_\infty\to\infty}
        \frac{c(p-\tau_b q)}{G(b)}=a_p a_q,\qquad
        \lim_{h\downarrow0}\frac{\mu_h Z_p}{M(h)}=a_p .
 \qquad}                                                             \tag{1}
$$
$p,q$ 为任意固定一荷表，$\tau_b$ 是平移，$\mu_h$ 为指数中加齐次纵场 $h>0$ 的自由极限，$M(h)=\mu_h z_0$。$a_0=1$，系数不随平移或立方对称而变。正场部分使用[零磁化](../continuity/onset.md)与[平移不变态](../continuity/state.md)的研究推导，首个零场极限不需要正场选择。

于是对任意有界实局部 Borel 读数 $F$，存在唯一实数 $u_F,v_F$ 使对每个 $1\le k<\infty$ 都有
$$
 \boxed{\quad
 \sup_{|b_x|\le1}\left\|
   \frac{\sum_{x\in Q_R} b_x
    [F\circ\tau_x-\mu F-u_F\cos\theta_x-v_F\sin\theta_x]}
        {\sqrt{R^3 X_R}}\right\|_k\longrightarrow0 .
 \quad}                                                             \tag{2}
$$
相对于[几乎处处的误差估计](exception.md)，这里取回了全部指定温度和所有空间方向，未得到同样的误差速率。证明不用能量可和、磁四点高斯性、荷二与普通二点的相对大小，也不用[有界端点下的双端比较](../large-charge/tworemote.md)的纯幂假设。

关键是在[背景开迹](../switch/background.md)的两访上界中保留两种顺序的几何平均。对尺度相差很大的两壳，代价较低的一个顺序会使主项的系数趋于一。许多壳因此给出常数恰为一的极限下界。最后预留一半局部键，按其全部流量展开原始单点等式，迫使每一项都达到下界。

## 二点的固定平移和好壳

下文用 $|x|=|x|_\infty$。由[自由态红外估计](../infrared/sharpness/extension.md)及[反射下界 (4)](../os/reflection.md)有
$$
 c(1+|x|)^{-2}\le G(x)\le C(1+|x|)^{-1},\qquad
 X_{2R}\le C X_R .
$$
存在无穷列半径 $r\to\infty$，对 $A_r=Q_r\setminus Q_{\lfloor r/2\rfloor}$，$m_r=\sum_{z\in A_r}G(z)$，有
$$
           G(z)\asymp X_r/r^3\ (z\in A_r),\qquad m_r\asymp X_r .     \tag{3}
$$
实际上该处的半径满足 $X_s/X_r\le C(s/r)^{3/2}$ 对 $s\le r$ 成立，按[固定倍率](record.md#纪录上的固定倍率)即得。

另有对每个固定 $u$，
$$
                    G(b+u)/G(b)\longrightarrow 1 .                   \tag{4}
$$
记 $g(n)=G(n e_1)$。在 $|b|=n$ 的一个最大坐标取时间轴，对单自旋的联合转移谱用[谱锥 (1)](../ward/flux/cone.md)，一步法向或切向差分的乘子在 $n-O(1)$ 层转移后，均至多 $C n^{-1}e^{-\lfloor n/2\rfloor E}$。故左边分子的平移差至多 $C_u n^{-1}g(\lfloor n/2\rfloor)$。若 $X_n/n^2\to0$，这是 $o(n^{-2})$，足以推出 (4)。否则由[滑动红外界](../infrared/scale.md)有 $X_n\asymp n^2$，此时所有大半径都有 (3)，平移差 $O_u(n^{-2})$，而分母至少为 $c/n$。还将用到固定平移在全空间的两边比较，由 $G(b+u)\ge G(u)G(b)$ 及其反向即可。

## 固定局部更改下的短程项

若 $A,B$ 是两个整数荷表，按带符号的单位腿列出，重复点仍作不同标签。在任意有限零场铁磁图上，若两团净荷相反且非零，则
$$
        0\le c(A+B)\le\sum_{i\in A,j\in B}G_{ij}.
                                                                    \tag{5}
$$
若两团都中性，则
$$
 |c(A+B)-c(A)c(B)|
 \le \sum_{\substack{i,i'\in A,\ i\ne i'\\ j,j'\in B,\ j\ne j'}}
                   G_{ij}G_{i'j'} .                                 \tag{6}
$$
这里 $G_{ij}$ 是该图两点。为证 (5)，将这份流和真空叠加，在差方向均匀配对，必有一条跨组配对。按端点枚举，反向这一条开迹得到 $G_{ij}$ 乘剩余源矩，后者至多一，见[逐腿交换 (3)](../large-charge/dipole.md)。对 (6)，若没有跨组，则反转 $B$ 内的全部配对，代价至多 $c(A)c(B)$，不枚举内配对。若有跨组，抽出一条后余下两团净荷相反且非零，再用 (5)。这证明上侧。下侧由 $c(A+B)+c(A-B)\ge 2c(A)c(B)$ 对 $-B$ 使用上侧即得。

取两组固定有限边集 $L,T$，各自可以为空，置
$$
 W_L=\tfrac{\beta}{2}\sum_{e\in L} C_e,\qquad
 W_T=\tfrac{\beta}{2}\sum_{e\in T} C_e,\qquad C_{ij}=\cos(\theta_i-\theta_j).
$$
上标 $L,T,LT_b$ 分别表示把 $L$、$T$、$L\cup(b+T)$ 上的耦合降为 $\beta/2$，两组平移后不交时使用最后一种记号。更改只用乘 $e^{-W_L}$ 等并重新归一，固定更改后的矩仍由大自由盒穷竭得到。所有有限零总荷矩严格正，因为耦合仍正，有限连通子图保留一组所需流，其余边可用 Ginibre 放大。

在 (5)、(6) 将固定局部荷乘以 $e^{-W_L}$ 或平移后的对应项，只须对局部因子作 Fourier 展开后取绝对值。系数绝对值乘任意固定次的腿数多项式仍可和，直接按指数级数估计。由此在更改前的 $G$ 下也能估计更改后的余项。特别，取固定一荷 $P,Q$，记
$$
 D_L=c^L(P-0)>0,\quad D_T=c^T(Q-0)>0,\quad
 F_L(z)=c^L(P-z),\quad F_T(z)=c^T(Q-z).
$$
有 $0\le F_L(z)\le C_P G(z)$，也可直接在削弱图用 (5) 和二点单调性。一般地对支撑在固定两团中的一荷 $P,Q$，
$$
       0\le c^{LT_b}(P-\tau_b Q)
         \le C\,\|P\|_1\|Q\|_1 G(b),                               \tag{7}
$$
常数只看两团支撑与温度。

取背景
$$
 U_b=P-0-\tau_b(Q-0),\qquad
 K_{ij}=\frac{c^{LT_b}(U_b+i-j)}{c^{LT_b}(U_b)} .
$$
先固定 $z,w$，令 $|b|\to\infty$，有
$$
 \begin{aligned}
 c^{LT_b}(U_b)&=D_LD_T+O(G(b)^2),\\
 K_{0z}&\longrightarrow F_L(z)/D_L,\\
 K_{zw}&\longrightarrow G(w-z)+O(G(z)G(w)),\\
 K_{zb}&=F_T(z-b)/D_T+O\big(G(z)G(b)+G(b)^2\big).
 \end{aligned}                                                       \tag{8}
$$
第三行表示极限存在，与所写主项之差有该上界。各 $O$ 常数可依赖两端固定资料，与中间点无关。前两行由两团中性因子化得出，第二行把固定 $z$ 放在左团。第三行先让右团分离，再对左团和 $z-w$ 用 (6)。最后一行把 $Z_{P-0}e^{-W_L}$ 作为左侧中性团，右团为 $Z_{z-\tau_b Q}e^{-\tau_b W_T}$。在 (6) 的两条跨团腿中至多一条能接到 $z$，另一条必到 $b$ 附近。分母是非零常数加 $O(G(b)^2)$，故余项如上。以下单端情形总是取 $T=\varnothing,Q=0$，此时 $D_T=1,F_T=G$。

## 保留顺序的二访界

在任意边权、背景下采用[背景开迹 (1)](../switch/background.md)的 $K$ 和正测度 $M_{ij}$。写 $I_z$ 表示开迹访问 $z$，包括端点。于是 $M_{ij}(1)=K_{ij}$，$M_{ij}(I_z)=K_{iz}K_{zj}$。有
$$
 \boxed{\quad
 M_{ij}(I_z I_w)
 \le \left(
   \sqrt{K_{iz}K_{zw}K_{wj}}+\sqrt{K_{iw}K_{wz}K_{zj}}
                         \right)^2 .
 \quad}                                                             \tag{9}
$$
对 $z\ne w$，在该文证明中取避点集 $\{w\}$，沿用其中单位向量 $e$ 和两个向量 $u,v$。令 $a=K_{iz},d=K_{zj},\ l=K_{iw}K_{wz},t=K_{zw}K_{wj}$。避点公式给
$$
 M_{ij}(I_z I_w)=ad-\langle u,v\rangle,\qquad
 \langle u,e\rangle\ge a-l,\quad \langle v,e\rangle\ge d-t,\quad
 \|u-ae\|^2\le 2al,\quad \|v-de\|^2\le 2dt.
$$
在 $ae,de$ 处展开内积，右侧上界为 $at+dl+2\sqrt{aldt}$，即 (9)。$z=w$ 由一访即可。下文只对有限个壳应用矩不等式，先在大有限图上作 Cauchy–Schwarz，再将所有 $K$ 的表达式取自由极限，不需要无限图上开迹事件的收敛。

## 多壳下界的系数

在 (3) 的壳中抽取子列使
$$
                 m_r^{-1}\sum_{z\in A_r} F_L(z)\longrightarrow H_L .  \tag{10}
$$
可以对可数个固定资料同时选取。先假设已有
$$
                F_T(z)/G(z)\longrightarrow H_T ,
$$
在单端情形这只是 $H_T=1$。下面证明
$$
 \liminf_{|b|\to\infty} \frac{c^{LT_b}(P-\tau_b Q)}{G(b)}
                                \ge H_L H_T .                       \tag{11}
$$
令 $\mathcal M=M_{0b}/G(b)$，$V_r=m_r^{-1}\sum_{z\in A_r}I_z$，$d=H_L H_T/(D_LD_T)$。由 (4)、(8)，固定 $z$ 时先令 $|b|\to\infty$ 有
$$
 K_{zb}/G(b)=H_T/D_T+O(G(z))+o_b(1).
$$
于是
$$
 \lim_{r\to\infty}\limsup_{|b|\to\infty}|\mathcal M V_r-d|=0,\qquad
 \limsup_{|b|\to\infty}\mathcal M V_r^2\le C .
                                                                    \tag{12}
$$
第二式用 (9) 放大成两项之和的两倍，再由
$\sum_{w\in A_r}G(w-z)\le X_{2r}\lesssim m_r$，以及 $F_L(z)\le C G(z)$，$K_{wb}/G(b)$ 的有界性，估计 (8) 中的主项和余项。这里及下文的二阶矩上极限均可直接读为以 (9) 代入所得的上界。

在不同壳上，先固定 $r$，再取 $s$ 远大于 $r$。有
$$
       \limsup_{r\to\infty}\limsup_{s\to\infty}
       \limsup_{|b|\to\infty}\mathcal M(V_r V_s)\le d .              \tag{13}
$$
确实，以 $z\in A_r,w\in A_s$ 代入 (9)。由 (4)、(8)，取 $b$ 的极限后，
$$
           K_{zw}/G(w)=1+O(G(z))+o_s(1)
$$
对有限个 $z$ 一致，$K_{wz}$ 同样成立。第一种顺序 $K_{0z}K_{zw}K_{wb}/G(b)$ 在两壳求和除以 $m_r m_s$ 后，依次令 $s,r$ 趋于无穷，主项为 $d$，因为 $\sum_{w\in A_s}G(w)/m_s=1$，内壳用 (10)。反序 $K_{0w}K_{wz}K_{zb}/G(b)$ 求和后至多为
$$
         C\frac{|A_r|}{m_r}\,
                        \frac{\sum_{w\in A_s}G(w)^2}{m_s},
$$
在固定 $r$ 时随 $s\to\infty$ 消失。两项的几何平均用 Cauchy–Schwarz 也消失。这正是 (9) 不预先放大系数的用途。

给定 $\epsilon>0$ 及正整数 $k$，依次选出 $k$ 个壳，使 (12) 第一式和 (13) 的最内层上极限对于所有所选壳或壳对，分别至多为 $\epsilon$ 和 $d+\epsilon$。这是有限次选择，每次都可以把下一个壳放到足够远处。令 $V$ 是所选 $V_r$ 的算术平均，则
$$
 \liminf_{|b|\to\infty}\mathcal M(1)\ge
                   \frac{(d-\epsilon)_+^2}{d+\epsilon+C/k} .
$$
先令 $k\to\infty$ 再令 $\epsilon\downarrow0$，得到下界 $d$，在 $d=0$ 时直接由非负性成立。代入 (8) 第一行即得 (11)。

## 预留的键迫使所有下界取等

对固定连通边集 $L$ 包含原点的情形，把预留的另一半边权写成
$$
       e^{W_L}=\sum_u w_L(u) Z_u,\qquad
       B_L=\mu(e^{-W_L}) .
$$
求和遍历支撑在该边集顶点上的中性荷。每个 $w_L(u)$ 严格正，因可沿边集内路径实现 $u$。这些系数乘任意固定次的 $\|u\|_1$ 都可和。$T$ 同样处理。记 $P_u=0+u$，以 $H_L(P_u)$ 表示 (10) 的相应极限。严格区分这里的原点单位荷 $0$ 和零荷表 $u=0_{\rm tab}$。

先取单端。还原边权给出逐点等式
$$
          1=B_L \sum_u w_L(u)\frac{c^L(P_u-b)}{G(b)} .                \tag{14}
$$
在 $b\in A_r$ 用权 $G(b)/m_r$ 平均，再令 $r$ 沿选定的壳趋于无穷，由 (7) 可逐项取极限。于是
$$
                    1=B_L\sum_u w_L(u) H_L(P_u).
$$
由 (11)，(14) 右侧每个比值的下极限至少是相应的 $H_L(P_u)$。系数全部严格正，故每个比值实际收敛到这个值。否则沿一项严格超出的序列，对其余非负项用 Fatou 就违反等式。特别，所有右端资料 $T,Q$ 也有相应的单端极限，只须选连通 $T$ 容纳 $Q$ 和原点。

再在两端还原边权。记 $Q_v=0+v$，则
$$
       1=\mu(e^{-W_L-\tau_b W_T})
       \sum_{u,v}w_L(u)w_T(v)\,
         \frac{c^{LT_b}(P_u-\tau_b Q_v)}{G(b)} .
$$
外因子趋于 $B_L B_T$，而由 (11) 各项下界 $H_L(P_u)H_T(Q_v)$ 的加权总和恰为 $1/(B_L B_T)$。同样得到每一项达到其下界。对任意固定 $p,q$，选两端连通边集分别容纳它们和原点，再把上面的 $P_u,Q_v$ 换成 $p+u,q+v$，左端相应为 $c(p-\tau_b q)/G(b)$。由 (7) 可逐项取极限。单端展开也可这样做，因而
$$
     a_p:=\lim_{|b|\to\infty}\frac{c(p-b)}{G(b)}
            =B_L\sum_u w_L(u)H_L(p+u),\qquad
     \lim_{|b|\to\infty}\frac{c(p-\tau_b q)}{G(b)}=a_p a_q .
$$
由[有限移荷](../embedding/energy.md#有界电荷的局部换位)得 $a_p>0$。平移不变性用 (4)，立方对称直接得到。注意 (10) 的抽取只用来构造下界，最终结论对**全部** $b$ 趋远成立。

## 正场的一端

以共同鬼点 $g$ 承接齐次场，在这个图上把 $c_h^L(P-g)$ 写作 $\mu_h^L Z_P$。由[零磁化](../continuity/onset.md)有 $M(h)\to0$。平移不变的零场 Gibbs 态唯一，故 $\mu_h\to\mu$ 于所有固定连续局部读数，乘以 $e^{-W_L}$ 后也成立。取背景 $U=P-0$，令 $K_{ij}=c_h^L(U+i-j)/c_h^L(U)$。于是固定 $z,w$ 时
$$
 \begin{aligned}
 K_{0z}&\longrightarrow F_L(z)/D_L,\qquad
 K_{zw}\longrightarrow G(w-z)+O(G(z)G(w)),\\
 K_{zg}/M(h)&=1+O(G(z))+o_h(1).
 \end{aligned}
$$
最后一行在未削弱正场图对中性因子 $Z_{P-0}e^{-W_L}$ 和 $z-g$ 用 (6)。一根跨团腿付 $M(h)$，另一根付物理点积 $G_h(z-i)\to G(z-i)$，其中 $i$ 在固定左团内。除以分母 $\mu_h(Z_{P-0}e^{-W_L})$，其极限为正。于是 (12)–(13) 的证明逐项适用，将 $b$ 换成 $g$，归一 $G(b)$ 换成 $M(h)$，内层极限换成 $h\downarrow0$。得到
$$
           \liminf_{h\downarrow0}\frac{\mu_h^L Z_P}{M(h)}\ge H_L(P).
$$
在 (14) 对正场做相同展开，外因子 $\mu_h(e^{-W_L})\to B_L$，每个比值至多为 $\|P_u\|_1$，由 (5) 将鬼点单列一团并用单调性即可。故下界逐项取等，再换回原始边权即得 (1) 的正场部分。

## 局部读数的两点与磁窗

更具体地，对支撑在两个固定有限集中的有界实局部 Borel 读数 $F,H$，存在实系数 $u_F,v_F,u_H,v_H$，使
$$
       \frac{\operatorname{Cov}_\mu(F,H\circ\tau_b)}{G(b)}
       \longrightarrow \frac12(u_Fu_H+v_Fv_H) .                       \tag{15}
$$
收敛对这两个支撑上的上确界单位球一致。先取三角多项式，把其总荷一部分写成 $\sum_p f_p Z_p$，置
$$
          u_F-\mathrm i v_F=2\sum_p f_p a_p .
$$
总荷负一部分为其共轭。两边总荷必须相反，荷一部分用 (1)。两个中性项的中心化配对由 (6) 是 $O(G(b)^2)$。若绝对总荷至少二，抽出一次跨组配对后仍有非零总荷，再用 (5)，也是 $O(G(b)^2)$。同一证明容许绝对可和并带任意固定次腿数矩的 Fourier 系列。这里 $a_p\le C\|p\|_1$ 只依赖固定支撑，由 (5) 即得。

对 Borel 读数，在各自支撑上作一次零场 Gibbs 条件更新，记作 $\gamma F,\gamma H$。两支撑平移到足够远时，给定外部角，两个内区的条件律独立，故 (15) 左侧不变。更新后只读各自外邻，任意固定阶导数由支撑和上确界控制，因为只需对有限个边的条件积分求导。因而两边的 Fourier 尾连同所需多项式矩一致趋零。取更新后的系数即得 (15)，它们不依赖更新区域，可分别用远点的 $X_b=\cos\theta_b,Y_b=\sin\theta_b$ 检验。对这两个单点读数系数分别是 $(1,0),(0,1)$。

令 $U=F-\mu F-u_F X_0-v_F Y_0$。(15) 给出 $\sum_{b\in Q_{2R}}|\mu(U\,U\circ\tau_b)|=o(X_R)$，因 $X_R\to\infty$ 且 $X_{2R}\lesssim X_R$。这证明 (2) 的二阶结论。把 $U$ 分成自旋整体反号的奇部与偶部。奇部用[局部荷的行和](local.md)中 $q=1$ 的版本，偶部用[自旋反号偶的行和](even.md)，知归一化后的全部有限阶范数一致有界。插值即得 (2)。用全一权、零场旋转不变性和磁窗二阶矩下界可见系数唯一。

这排除了[指定温度检验](record.md)中没有任何局部磁投影子列的分支。那里的能量及两荷小量是充分条件，不能从本页的结论反推这些小量。尤其本文没有由 (1) 推出 $\beta_\chi=\beta_m$ 或磁场非高斯性。
