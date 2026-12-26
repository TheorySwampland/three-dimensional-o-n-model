# 有限长管中的反射与两个幂尺度的乘积下界

研究推导，待复核。三维最近邻单位球面铁磁，固定 $N\ge3$ 和 $\beta\in\mathcal D_N$。记零场偶周期极限的点积为 $G(x)$，$g(r)=G(r e_1)$，$Q_R=\{x:|x|_\infty\le R\}$，$X_R=\sum_{Q_R}G$。实半径的格盒自动向下取整。

## 结论

在**每个**充分大的整数 $R$ 上，
$$
 \boxed{\qquad R\,g(R)\,X_{R^{0.9998}}\ge c,
       \qquad X_R\,X_{R^{0.9998}}\ge c R^2 .\qquad}                 \tag{1}
$$
尤其，$X_R\le R^{1.0005}$ 时有更局部的结论
$$
 \boxed{\qquad R\,g(R)
       \sum_{x\in Q_{R^{0.9998}}\setminus Q_{R^{0.990}}}G(x)\ge c .
       \qquad}                                                     \tag{2}
$$
例如当 $X_R\le R^{1.00005}$，按 $g(R)\le C X_R/R^3$，(2) 迫使这个环带的质量至少为 $cR^{0.99995}$，它的外半径仅为 $R^{0.9998}$。这比只在一列未定位尺度上得到严格幂增益多给出位置限制。允许一次大的累积之后较长时间增长缓慢，尚未得到 $X_R\ge cR^{1+\eta}$ 的全尺度结论。

[缓变管场](../anisotropy/gradual.md)取无限长管，需要轴值在更大尺度有足够的衰减。在这里只知目标半径上的读数。改用有限管，管长在窄窗内加权，保留了长时差处所需的反射符号。使用[带内转角](../disorder/gap.md)的弱场办法时，转角处的磁化只须付从该环带到强场区的真实二点尾和。

## 零场输入与选管径

已有序时 $g(R)\ge m_*^2$，可用轴向反射谱及[平移不变态分类](../../input/README.md#哪些温度必须分清)，(1) 直接成立，(2) 的前提最终为空。设无磁化。零场态平移混合，具有坐标整面、半整面和面对角反射正性。以下使用[轴值与盒和](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)、[逐点的尺度比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)及[滑动红外界](../disorder/overlap.md#取零场和正场的几何平均)，
$$
 \begin{split}
   &0\le G(x)\le g(|x|_\infty),\qquad
           c r^{-2}\le g(r)\le C X_r/r^3 ,\\
   &g(s)\le C(r/s)g(r),\qquad
            X_s\le C(s/r)^2 X_r\qquad(s\ge r\ge1).
 \end{split}                                                        \tag{3}
$$
$g$ 本身不增。轴值比较只用单点自配对及空间反射，适用于任意分量数。若 $X_R>R^{1.0005}$，则 $X_{R^{0.9998}}\ge c R^{1.0001}$，故只须在相反情形证明 (2)。

固定以下尺度，整数长度向上取整，
$$
     L=R^{1.052},\qquad D=R^{1.005},\qquad
     R^{0.993}\le n\le R^{0.994}\quad(n\text{ 为二次幂}).
$$
第三坐标为时间，以 $z\in\mathbb Z^2$ 记前两坐标。定义
$$
            q(r)=\sum_{r/10\le j\le D/10}g(j).
$$
存在 $20R\le r\le R^{1.001}$ 使得，置 $B=r^2 q(r)$，有
$$
 \begin{gathered}
        c r\le B,\qquad q(r)\le C Rg(R)\log R,\\
        \sum_{j=1}^{\lfloor D/10\rfloor}G(z,j)\ge c q(r)
                                   \qquad(|z|_\infty\le 5r).
 \end{gathered}                                                     \tag{4}
$$
事实上在该范围 $q(r)\ge c/r$，上界用 (3)。固定充分大的整数 $A$。从 $r=20R$ 开始每次乘 $A$，必有
$$
                        q(Ar)\ge A^{-7/4}q(r).
$$
否则迭代到最后一个 $r\le R^{1.001}$，由起点 $q(20R)\le C R^{-0.9995}\log R$ 得到 $q(r)\le C_A R^{-1.00125}\log R$，矛盾。对 $j\ge Ar/10$ 用[空带二阶差分 (3)](../../../ising-to-o-n/work/continuity/prediction.md#跨空带的微分)及横向的两个坐标反射对称，有
$$
              |G(z,j)-g(j)|\le C (r/j)^2 g(\lfloor c_0 j\rfloor)
                             \qquad(|z|_\infty\le5r).
$$
沿第一个横向坐标从零求和两次，再沿第二个坐标从零求和两次即可。$c_0$ 可取固定的充分小正数。误差总和至多 $C A^{-2}q(r)$，因为 $A$ 足够大，换下标后仍落在求和区间且重数有界。这给出 (4)。

后面还用
$$
                      \sum_{r/10\le j\le 4L}g(j)\le C q(r).           \tag{5}
$$
超出 $D/10$ 的尾部按 (3) 至多是 $C Dg(\lfloor D/10\rfloor)\log R$。反过来在 $q(r)$ 内对 $j\le D/10$ 用同一个尺度比较，得到 $c Dg(\lfloor D/10\rfloor)\log(D/r)$ 的下界，而 $\log(D/r)\ge c\log R$。

## 有限管、场与局部误差

管的横截面为 $|z|_\infty\le 2r$。取
$$
 \begin{aligned}
   \epsilon &= R^{-0.003},&
   \lambda(z)&=\begin{cases}
       0,& |z|_\infty>2r,\\
       \epsilon,&r/2\le|z|_\infty\le 3r/2,\\
       1,&\text{其余},
   \end{cases}\\
    \phi(z)&=\min\{1,\max(0,\,5/2-2|z|_\infty/r)\}.
 \end{aligned}
$$
因此 $\phi$ 的变化处在 $3r/4$ 至 $5r/4$ 间。设 $I_l$ 为上述截面乘 $1,\ldots,l$，管场表为 $u_{z,j}=\lambda(z)\mathbf1_{1\le j\le l}$。在原零场态中加 $t u_i X_i$，$X,Y,Z$ 为三根正交的自旋坐标。写 $K(i,j)=G(j-i)/N$ 为原单轴核，$k_i=(Ku)_i$。

取 $l\le4L$。由 (3)–(5)，若
$$
      S=C_0 X_R R^{0.002}\log R,\qquad
                   M=R^{-0.98},\qquad t=M/S,
$$
则取 $C_0$ 充分大有
$$
 \begin{aligned}
  k_i&\le S\quad(\text{所有 }i),&
      k_i&\le C B\quad(5r/8\le |z_i|_\infty\le11r/8),\\
  \sum_i k_i^{16/5}&\le C L^3 S^{16/5},&
    cR\le S&\le R^{1.00275}\quad(R\text{ 充分大}).                 \tag{6}
 \end{aligned}
$$
具体地，时间差至多 $4r$ 的部分，距测试点 $4r$ 内用 $X_{4r}$，余下至多 $C r^3$ 点各付 $g(4r)$。其余时间差逐层用 $C r^2 g(j)$，其中 $j$ 是时间差绝对值。按 $g$ 不增，可把至多 $4L$ 个不同的时间差值移近，故按 (3) 总和至多 $C X_R (r/R)^2\log R$。第二个上界中，弱场部分至多 $\epsilon S\lesssim B$，强场部分距该点至少 $r/8$，故按层用 $C r^2 g(\max(j,\lfloor r/8\rfloor))$，再用 (5)。其中 $r g(\lfloor r/8\rfloor)\le C q(r)$，只须留 $r/10$ 至 $r/8$ 这一段。对最后的幂和，距原点 $d>10L$ 时 $k_i\le C S L/d$，而 $16/5>3$。

以下取 $L/2\le l\le 3L$。记加场后的横核为 $U_{ij}=\langle Y_iY_j\rangle_l$，纵向均值为 $m_i=\langle X_i\rangle_l$。有
$$
 \begin{gathered}
   0\le m_i\le t k_i,\qquad
      \delta=S M^{6/5}(L/R)^2,\\
  \sum_{i,j\in I_l}(\sqrt{U_{ij}}-\sqrt{K_{ij}})^2
                              \le C |I_l| S\delta\,\epsilon^{-2},\\
  U_{ij}^2\le C K_{ij}^2+E_{ij},\qquad
    E_{ij}\ge0,\qquad
     \sum_{i,j\in I_l}E_{ij}\le C |I_l| M^2 S\delta\,\epsilon^{-2}.
 \end{gathered}                                                     \tag{7}
$$
这是[管内开方差 (2)](../anisotropy/loss.md#在管内收取总损失)与[局部平方误差 (1)](../disorder/probe.md#结论)的带权版本。说明误差里管长的影响。在场 $v u$ 下取
$D_{ij}=U_{ij}-\operatorname{Cov}(X_i,X_j)$、$d_i(v)=\sum_j u_j D_{ij}$。由[平均微分式 (2)](../disorder/average.md#有限图的微分式)，
$$
      \sum_i u_i d_i(v)\le C v^{6/5}\sum_i k_i^{16/5}
                    \le C |I_l| S\delta(v/t)^{6/5}.
$$
沿 $v$ 积分 $d_i(v)/v$ 及用半圆比较，得按 $u_i u_j$ 加权的开方差界。对平方误差，用[混合二阶式 (4)](../disorder/probe.md#混合二阶导数的平方根)，
$$
 |\sqrt{2U_{ij}-D_{ij}}-\sqrt{2K_{ij}}|
             \le C\sqrt S\int_0^t\sqrt{d_i(v)}\,dv=b_i,\qquad
       \sum_i u_i b_i^2\le C |I_l| M^2\delta .
$$
于是 $E_{ij}$ 可取 $C(b_i^2 U_{ij}+D_{ij}^2)$，用 $\sum_j u_j U_{ij}\le k_i$ 及 $D_{ij}\le M^2$。去掉两端权各付 $\epsilon^{-1}$。应用微分式时用[固定支撑的无限图](../disorder/probe.md#固定支撑的无限图)，原核的幂和直接在全格由 (6) 给出，不用有限周期图在全部位置上的一致幂和。

## 管长平均后的反射正性

记
$$
       H_j=\sum_z\lambda(z) X_{z,j},\quad
       Z_l=\left\langle\exp\left(t\sum_{j=1}^l H_j\right)\right\rangle_0,
                  \qquad f(l)=\log Z_l .
$$
反射 Cauchy 给 $Z_l^2\le Z_{l-1} Z_{l+1}$。奇数长度在层间反射，两侧长度相差一。偶数长度过一整层反射，该层的场对分，两侧余下长度相差一。由 Jensen 及沿场均值至多 $v k_i$，
$$
         0\le f(l)\le C t^2 r^2 S l\qquad(0\le l\le4L).
$$
故 $[L/2,3L]$ 上的全部二阶前差分之和至多 $C t^2r^2 S$。可取整数 $m$、$L\le2m\le2L$，以及实数 $b$，使
$$
     |f(l)-f(2m)-b(l-2m)|\le C t^2r^2 S D^2/L=o(1)
                                   \qquad(|l-2m|\le 4D).            \tag{8}
$$
确实将中心区分成 $\gtrsim L/D$ 个不交窗口，选斜率变化最小的，再按窗口宽度积分。小量用 $t^2 S=M^2/S$、$r\le R^{1.001}$ 及 $S\ge cR^{1.002}$，指数至多 $-1.96-1.002+2.002+2.010-1.052=-0.002$。

定义一维表 $p_j$，在 $|j-m|\le D/2$ 等于一，$|j-m|\ge D$ 等于零，中间线性。置
$$
    a_l(j)=p_j p_{l+1-j},\qquad
    \omega_l= D^{-1} e^{-f(2m)-b(l-2m)} Z_l .
$$
只在 $|l-2m|\le3D$ 求和，$\omega_l\asymp D^{-1}$，而 $a_l$ 是 $O(1/D)$-Lipschitz 表。在以下配对中，若补入其它长度，$a_l$ 恒为零。

设 $J_j$ 是由某个实有界单层读数沿时间平移所得，支撑在有限横向集，时间反射不变。则**每个固定时差** $d\ge1$ 都有
$$
     \sum_l\omega_l\sum_j a_l(j)a_l(j+d)
                         \langle J_j J_{j+d}\rangle_l\ge0 .         \tag{9}
$$
将 $Z_l$ 乘回期望，平移使第一层读数在零层。写 $j'=l+1-j-d$，则 $l=j+j'+d-1$。两边的因子恰为
$$
             e^{-bj}p_j p_{j+d},\qquad
             e^{-bj'}p_{j'}p_{j'+d}.
$$
左侧读数连同 $1-j$ 至零层的场组成一个向量，右侧为 $j'$ 所对应向量关于 $d/2$ 的反射。中间 $1$ 至 $d-1$ 层的共同场可并入向量和反射像，遇到固定层时各取一半。对 $j,j'$ 求和后得到反射平方乘正数。这一步适用于有限长度的**加权和**，未把一根有限管内任意两层的相关断言为非负。

## 转角的下界

用[开路旋转 (3)](../disorder/slice.md#两个转动的差)的记号，令 $\mathcal P_l=P_{XY}-P_{ZY}$ 为加场管中的两个角代价之差。它是半正定二次型，由开路上线积分的平方表示。对势 $\Theta(z,j)=\phi(z)a_l(j)$，记 $d\Theta$ 为逐边差，则
$$
        \mathcal P_l(d\Theta)
           =\frac{t^2}2\sum_{i,j\in I_l}
                     u_i u_j(\Theta_i-\Theta_j)^2 U_{ij}.          \tag{10}
$$
这是把转角移到场腿的 Ward 式，亦由每条开路的两端差得到。定义加权总和
$\mathcal W=\sum_l\omega_l\mathcal P_l(d\Theta)$。有
$$
                    \mathcal W\ge c t^2 D r^2 B .                   \tag{11}
$$
事实上在 $|l-2m|\le D/10$ 取第一端时间 $|j-m|\le D/10$，第二端时间为 $j+k$，$1\le k\le D/10$。两端的 $a_l$ 均为一。横向一端在 $|z|_\infty\le r/4$，另一端在 $7r/4\le|z|_\infty\le 2r$。场均为一，$\phi$ 差一。用 $U\ge K/2-(\sqrt U-\sqrt K)^2$ 及 (4)，主项至少 $c t^2 D r^4 q(r)$，误差由 (7) 至多 $C t^2 D r^2 S \eta$，其中
$$
        \eta=(L/D)\delta\,\epsilon^{-2}\le C R^{-0.01625}.
                                                                    \tag{12}
$$
最后指数来自 $1.00275-1.176+0.104+0.047+0.006=-0.01625$。因此 $S\eta=o(B)$。

## 角流上界

将 $d\Theta$ 分成空间表 $a_l(j)d\phi$ 和时间表 $\phi\,d a_l$，两张表的代价之和乘二控制原代价。以下开路计算都可先在大偶环面取有限管，固定 $R,L$ 送体积极限。仅在有限支撑中使用二次型、角流及两次标记的上界，故可先用有限图恒等式再传递这些局部量，不需假设无限开路的构造。两次标记用[三个零向量 (1)](../anisotropy/null.md#指定匹配)，三分量用[两块比较 (3)](../disorder/stiff.md#正场下的两类路径)，其中各场均非负，均值乘积可取两处的实际均值。若两标记的边端为 $i,j$，开路普通边端重数为 $n_i(\gamma)$，则
$$
       \mathbb E_l\sum_\gamma n_i(\gamma)n_j(\gamma)
             \le C M_*^2\sum_{|z|_1,|z'|_1\le1} U_{i+z,j+z'} .      \tag{13}
$$
$M_*$ 是两端及其近邻的纵向均值共同上界。同一副本的项按[两次标记 (4)](../disorder/slice.md#两个转动的差)用横向对角下界吸收。

时间表的每条边至多 $C/D$，至多 $C D r^2$ 个起点，$M_*\le M$，且在每个管点按行有 $\sum_{j\in I_l} U_{ij}\le S/\epsilon$。直接对两次标记取绝对值时，$\phi$ 的支撑及其近邻均在管内。这里为省去 $\epsilon$，改用 (7) 中 $U\le 2K+2(\sqrt U-\sqrt K)^2$，$K$ 在管内**无权**行和仍至多 $S$，由 (6) 的同一证明。故时间表的总代价至多
$$
            C M^2 r^2 S/D=o(t^2 D r^2 B),
$$
因为 $S^3/(D^2 B)\le C R^{3.00825-2.010-1}$。

对空间表取[两张时间帽](../disorder/slice.md#只对一根时间轴开窗)产生的偶权 $W_n(d)$，在 $|d|\le n$ 等于一，处处介于零一。将角流协方差的项拆成 $1-W_n$ 和 $W_n$ 两部分。对 $1-W_n$ 的部分，取
$$
        J_j=\sum_{e\text{ 在 }j\text{ 层}}(d\phi)_e J_e^{XY}
$$
用 (9)，故 $XY$ 的项带负号，可舍去。$ZY$ 角流相关的模至多固定倍的端点间横核平方和，由[完全横向四腿界 (4)](../disorder/stiff.md#正场下的两类路径)。于是这部分至多
$$
             C D\left(S^2 n^{-3}+ M^2 S\eta\right).                \tag{14}
$$
具体地两份梯度乘积至多 $C/r^2$，起点至多 $C r^2 D$ 个。按 (7) 将 $U^2$ 换成 $C K^2$ 的总代价除以 $r^2$ 后是 $O(D M^2 S\eta)$。在 $K^2$ 的逐行求和中，位移的最大模 $s\ge n$。当 $s\le R$ 用 $G\le C X_R s^{-3}$，当 $s\ge R$ 用 $G\le C X_R/(R^2s)$，后者在 $s\le 10r$ 的每壳至多 $C s^2$ 项，其余每壳至多 $C r^2$ 项。所以总和至多 $C X_R^2(n^{-3}+r/R^4)\le C S^2 n^{-3}$。

### 在弱场的环带里扣去常量

设
$$
       J_n=\sum_{\substack{|z|_\infty\le 6r\\ |j|\le12n}}
              \min\left(1,\frac{1+|(z,j)|_\infty}{n}\right)^2 G(z,j).
$$
近处的 $W_n$ 部分连同接触项至多
$$
             C D t^2 B^2\left(\frac{n^2}{S}+J_n+S\eta\right).       \tag{15}
$$
说明对非平稳时间权的用法。设 $b_1,b_2$ 分别是一张半径 $n$ 的三角帽和一张在半径 $2n$ 内等于一、半径 $3n$ 外等于零的线性帽。则 $W_n(j-k)$ 是 $\sum_p b_1(j-p)b_2(k-p)$ 除以 $\sum b_1$。对开路线积分公式极化，近处贡献为每条 $\gamma$ 上两份
$$
                   \int_\gamma b_i(j-p)\,a_l(j)\,d\phi
$$
的乘积，按 $p$ 求和后再除以 $\sum b_1\asymp n$。此处只在空间边取积分。接触项被计入是因为 $W_n(0)=1$。按两个平方和的一半控制乘积。

两份乘子 $b_i(j-p)a_l(j)$ 都是 $O(1/n)$-Lipschitz，故可照[逐路扣去常量 (9)](../disorder/gap.md#在带内扣去常量)。具体地，只计 $|j-p|\le5n$、$5r/8\le|z|_\infty\le11r/8$ 内的普通边端点列 $V_\gamma$ 和场腿数 $H_\gamma$。只需保留 $|p-m|\le 2D$。任取一个列内点 $y$，将势
$$
       \rho_y(x)\,b_i(j-p)a_l(j)\,[\phi(z)-\phi(z_y)]
                   \qquad(x=(z,j))
$$
的逐边差扣去，$\rho_y$ 在距 $y$ 不超过 $n/2$ 时等于一，在 $n$ 外为零，过渡线性。势的模至多 $C n/r$，非零处必靠近变化环带。扣掉的线积分只付端点，余下每步至多 $C r^{-1}\min(1,|x-y|_\infty/n)$，全在所计区域内。对点列 Cauchy 再平均 $y$，得每份平方至多
$$
     \frac C{r^2}\left[n^2 H_\gamma+
               \sum_{x,y\in V_\gamma}\min(1,|x-y|_\infty/n)^2\right].
$$
空列时原积分为零。带内场腿密度至多 $C t^2\epsilon B\le C t^2 B^2/S$，两次标记按 (13) 只付 $M_*=C t B$。对固定两点，允许的 $p$ 至多 $C n$ 个，抵消分母，且两点时差不超过 $10n$。一次 $U$ 换回 $2K$ 的误差用 (7)，第一端至多有 $C D r^2$ 个选择，近邻位移用 $J_n$ 中的 $1+$ 和扩大范围吸收。得到 (15)。

## 合并并按时间窗求和

把 (14) 除以 $D t^2 B^2$，得到的上界是
$$
            C\frac{S^4}{M^2 B^2 n^3}
             +C\frac{S^3\eta}{B^2}
        \le C\big(R^{0.992}+R^{0.992}\big).
$$
确实首个指数为 $4.011+1.96-2-2.979=0.992$，另一个为 $3.00825-0.01625-2=0.992$。在 (15) 中 $n^2/S=O(R^{0.988})$ 且 $S\eta=O(R^{0.987})$。比较 (11)，每个指定的二进 $n$ 都有
$$
              J_n\ge c\,\frac{r^2}{B}
                      =\frac c{q(r)}
                      \ge \frac{c'}{R g(R)\log R}.                  \tag{16}
$$
因为最后的量至少为 $cR^{0.9995}/\log R$，所有小项可以吸收。

在 $J_n$ 内，距零点不超过 $R^{0.990}$ 的部分至多 $C R^{-0.006}X_R$。大于 $R^{0.9998}$ 的部分至多
$$
           C X_R\big(n/R^{0.9998}+n r/R^2\big)=O(R^{0.9955}).
$$
这里按半径 $s$ 的二进壳计数，至多 $C n s^2$ 个点，在 $s\le R$ 与 $s>R$ 分别用 (14) 中的两种零场上界。两部分均可在 (16) 吸收。

对剩下的环带按 $n$ 求和。半径 $s$ 至 $2s$ 的二进壳，单个 $n$ 的贡献至多
$$
              C s^3 g(s)\min(1,n/s)\min(1,s/n)^2.
$$
后两个因子之积按 $n$ 的和有一致上界。为只在环带内求和，下面给出所用的局部平均细节。对任意充分小的固定 $\xi>0$，由[轴值局部平均](../../../ising-to-o-n/work/periodic-threshold/chord.md#一轴向读数和标签链)，
$$
       s^3g(s)\le
             C_\xi\sum_{s/2\le |x|_\infty\le s}G(x)
                      + C\xi\,s^3 g(\lfloor c_0 s\rfloor).
$$
对 $R^{0.991}\le s\le 2R^{0.998}$ 的二进 $s$ 求和，取 $\xi$ 充分小使右端落入同一范围的末项可以吸收。为避免最内几个二进壳的边界项，更直接地，在此求和中保留权
$$
        d_s=\sum_n \min(1,n/s)\min(1,s/n)^2 .
$$
对相差固定倍数的半径此权一致可比，故同一吸收仍可用。外侧 $s>R^{0.998}$ 在上面的尾估计中把 $0.9998$ 改为 $0.998$ 仍是 $O(R^{0.9965})$ 每个 $n$。最内有限倍的 $R^{0.991}$ 以下各壳，权至多 $C R^{-0.004}$，用 $s^3g(s)\le C X_R$ 后连同 $O(\log R)$ 个壳仍为小量。这样按 $n$ 的总和至多是 (2) 中环带质量的固定倍加 $o(1/(R g(R)))$。二进 $n$ 至少有 $c\log R$ 个，(16) 给出 (2)，再用 (3) 得到 (1)。

本论证的下界在更小的幂尺度留下了一项盒和，不能将它换成该尺度半径乘一个有界常数。仍要排除在上式环带内已累积很大质量、随后增长缓慢的可能性。
