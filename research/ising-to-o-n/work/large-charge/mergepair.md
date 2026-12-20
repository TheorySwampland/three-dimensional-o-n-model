# 把多层物理矩递推到任意高阶预测

在[四层预测](crossingfour.md)的可逆 Markov 链中，下面把时间指数的门槛从 $3/4$ 提到任意 $\gamma<1$。代价是使用更多彼此分离的层。证明对 Walsh 变换后的链也适用，不要求条件 FKG 或平移不变性。最后应用于任意有限分量三维球面模型，把[荷二指数二分](tensorgap.md)中较快的一支从 $\Delta_-\ge7/4$ 压到 $\Delta_-=2$。

## 命题

在概率空间上设 $P$ 为可逆 Markov 转移，二范数谱在 $[0,1]$。写 $L=I-P$，$L_l=I-P^l$，无下标的范数用平稳概率。给定偶数 $p\ge4$，令
$$
 b=\frac p{p-1},\quad d=\frac12-\frac1p,\quad 0\le\gamma<1/b .
$$
取实观测 $q$。一个 $i$ 层读数指
$$
 Q_i=qP^{u_1}\big(qP^{u_2}(\cdots P^{u_{i-1}}q)\big)
$$
（$Q_1=q$）。给定正整数 $N_0$，设 $A(t)>0$ 满足 $A(t)\le C_0(s/t)^\gamma A(s)$，$1\le t\le s\le N_0$。若
$$
 \|q\|_p\le C_0 A(1),\qquad
 \|P^t Q_{p/2}\|_2\le C_0 A(t)^{p/2}
 \quad(1\le t\le N_0,\ u_j\ge t),
 \tag{1}
$$
则
$$
 \boxed{\quad \|P^t Q_i\|_{p/i}\le C A(t)^i
 \quad(1\le i\le p/2,\ 1\le t\le N_0,\ u_j\ge t).\quad}
 \tag{2}
$$
常数只依赖 $p,\gamma,C_0$。平方 (1) 的第二个范数就是在同一直线上放 $p$ 个观测的物理矩，中间间隔 $2t$，两边的间隔互为镜像。无须树状分叉上的矩估计。

证明要把 $Q_i$ 右边的 $i-1$ 层保持为一个慢函数 $F$，每次只把最靠近切面的一层 $q$ 移过去。直接平方 $Q_i$ 会产生分叉。以下的加权估计让一条支路在切面上作为测试函数出现，可以继续使用真正的单链矩。

## 时间估计

以下令 $R\ge1$ 为整数，时间常数按 $R$ 计。取可积 $U\ge1$，满足
$$
 \int U\le C,\qquad PU\le (1+1/R)U .
 \tag{3}
$$
写 $\|D\|_{v,w}=(\int w|D|^v)^{1/v}$。对于 $1<v<\infty$，$0\le e<1$，
$$
 \|P^n\|_{v,U^e}\le \exp(n/(vR)),\qquad
 \|LP^n\|_{v,U^e}\le C_v'/(n+1),\qquad 0\le n\le R ,
 \tag{4}
$$
常数也可依赖 $e$。首式由 Jensen 和可逆性直接得到。

给出第二式的细节。令 $S(z)=\exp(-zL)$。固定充分小的 $0<\theta<1$，使
$1/v=(1-\theta)/v_0+\theta/2$，$1<v_0<\infty$，
$e_0=e v_0/(v(1-\theta))<1$。在 $v_0,U^{e_0}$ 上，$S(t)$ 对 $0\le t\le2R$ 一致有界，由 Poisson 级数及第一式。在无权二范数上 $\Re z\ge0$ 时收缩。在带 $0\le\Re\zeta\le1$ 上取
$$
 z(\zeta)=t(1+\mathrm i c\tan(\pi\zeta/8)),\qquad |c|\le1/2,\qquad 0<t\le R.
$$
左界取值实且在 $[0,2R]$，整个带映入右半平面。对 $S(z(\zeta))$ 用带权复插值，得到 $S(t(1+\mathrm i c\tan(\pi\theta/8)))$ 在 $v,U^e$ 上一致有界。这里可直接对
$U^{e_0(1-\zeta)/v_0}S(z(\zeta))U^{-e_0(1-\zeta)/v_0}$ 用无权三线插值，先测在 $U$ 有界的集合上支撑的简单函数，再用稠密性。Cauchy 公式给 $\|LS(t)\|_{v,U^e}\le C/t$ 对 $0<t\le R/2$ 成立，较大时间用半群性。另一方面 $\|P^n-S(n)\|_2\le C/n$ 是标量谱比较。与 $v_0,U^{e_0}$ 的常数界插值得 $\|P^n-S(n)\|_{v,U^e}\le C n^{-\theta}$。令 $j=\lfloor n/2\rfloor$，用
$$
 LP^n=P^{n-j}LS(j)+(LP^{n-j})(P^j-S(j))
$$
从小到大归纳即得 (4)。确实，在乘上 $n$ 后，右侧后项关于较小指标的系数为 $O(n^{-\theta})$。取 $e=0$ 并迭代，得到无权的任意固定阶 $\|L^k P^n\|_v\le C_{v,k}/(1+n)^k$，无权时可任取 $R$。

称 $V$ 是次数 $c\in(0,1)$ 的慢函数，如果
$$
 \|V\|_{1/c}+R\|LV\|_{1/c}+R^2\|L^2 V\|_{1/c}\le C .
$$
对固定有限个这样的慢函数（次数可各不相同）可共同选取 (3) 的 $U$，使
$$
 |V|+R|LV|\le C U^c .
 \tag{5}
$$
事实上设 $B_R=(I+RL)^{-1}$，其为 $P^j$ 的几何概率平均，系数 $(1+R)^{-1}(R/(1+R))^j$。取
$$
 U=1+B_R\sum_V\big(|(I+RL)V|^{1/c}+|(I+RL)RLV|^{1/c}\big).
$$
由 Jensen 得 (5)，(3) 来自预解式。换 $V$ 为 $P^jV$，$j\le R$，仍有相同的 (5)，因为 $P^j U\le \mathrm e U$。次数零的常数一也允许。以下所有常数可依赖固定的慢函数界。

## 慢函数作乘子

写 $(X,Y)$ 为相隔 $l$ 步的平稳对，$\delta D=D(Y)-D(X)$，$A_*=U(X)+U(Y)$，$1\le l\le R$。由 (5) 得
$$
 \mathbb E A_*^{1-2c}|\delta V|^2\le C l/R .                         \tag{6}
$$
当 $c\ge1/2$，用 $|V(X)|+|V(Y)|\le C A_*^c$，再对 $V$ 与 $|V|^{1/c-2}V$ 用 Dirichlet 形式即可。所用标量不等式是
$(x-y)(|x|^{r-2}x-|y|^{r-2}y)\ge c_r(|x|+|y|)^{r-2}(x-y)^2$，$r>1$，直接积分导数可见。当 $c<1/2$，用 $w=U^{1-2c}$。有 $L_l w\ge-C(l/R)w$，故
$$
 \mathbb E w(X)|\delta V|^2=2\langle wV,L_l V\rangle-\langle V^2,L_l w\rangle\le C l/R .
$$
交换 $X,Y$ 即可。由于几何平均及乘积估计只涉及总次数至多一的量，以下积分均可用 Hölder 证明有限，负幂遇零的加权差平方在两值皆零时取零。

若 $V,W$ 次数分别为 $c,e'$ 且 $c+e'+j=1/b$，$j\ge0$，则
$$
 \|U^j L_l(VW)\|_b\le C (l/R)^{1/b}.                                \tag{7}
$$
对只差分一个因子的项用 (5) 即得 $Cl/R$。交叉项用 Jensen 以及
$$
 U(X)^{jb}|\delta V\delta W|^b
 \le C A_*^{(1-2c)/2+(1-2e')/2}|\delta V\delta W| ,
$$
这里把每个差的 $b-1$ 次幂用 $C A_*^{c(b-1)},C A_*^{e'(b-1)}$ 控制，再用 (6) 及 Cauchy–Schwarz。

以下用到第一层观测的界
$$
 \|P^s q\|_p\le C (R/(1+s))^\gamma\qquad(0\le s\le R).
 \tag{8}
$$
对满足 (5) 的 $V$，$0\le c<1/b$，有
$$
 \boxed{\qquad \|U^{-c}P^s(qV)\|_p\le C(R/(1+s))^\gamma
          \qquad(0\le s\le R).\qquad}                               \tag{9}
$$
这一步的重点是把全部短时间奇性留给单独的 $q$。$s\le1$ 由 (5)、(8) 及对偶 (4) 可见。以下 $c>0$，$s\ge2$。取测试 $D$ 满足 $\|U^c D\|_b\le1$。对 $n\in[s/2,s]$ 写 $D_n=P^n D$，则 (4) 给 $\|U^c D_n\|_b+s\|U^c LD_n\|_b\le C$。若 $V'$ 是 $V$ 或其至多 $R$ 步的转移，声称
$$
 \mathbb E|\delta V'\delta D_n|^b\le C l/s\quad(1\le l\le s).
 \tag{10}
$$

置 $a=c(2-b)$，取充分小的常数 $\varepsilon>0$，定义
$$
 w=U^{cb}-\varepsilon U^{-a}(V')^2\asymp U^{cb}.
$$
函数 $(u,x)\mapsto u^{-a}x^2$ 的 Hessian 二次型至少为 $c_a u^{-a}(dx)^2$，由配方和 $0<a<1$ 得到。因此沿两点的线段积分 Taylor 余项，结合 $u^{cb}$ 的凹性得到
$$
 L_l w(X)\ge - C(l/R)U(X)^{cb}
        +c'\mathbb E[A_*^{-a}|\delta V'|^2\mid X].
$$
的确，$w$ 对 $u$ 的偏导非负且至多 $C U^{cb-1}$，对 $x$ 的偏导绝对值至多 $C U^{c(b-1)}$，用 $L_lU\ge-C(l/R)U$ 及 (5) 控制两项。写 $B_*=|D_n(X)|+|D_n(Y)|$，对 $|x|^b$ 用带有 $c_b B_*^{b-2}|\delta D_n|^2$ 余项的凸性式，乘 $w(X)$ 并取期望。于是
$$
 c_b\mathbb E w(X) B_*^{b-2}|\delta D_n|^2
 \le b\langle w |D_n|^{b-2}D_n,L_l D_n\rangle
                       -\langle |D_n|^b,L_l w\rangle .
$$
右侧第一项绝对值至多 $C l/s$，第二项代入 $L_lw$ 下界。交换 $X,Y$ 得
$$
 \mathbb E\left[A_*^{cb}B_*^{b-2}|\delta D_n|^2+
         A_*^{-a}B_*^b |\delta V'|^2\right]\le C l/s .
$$
将第一被积项取 $b/2$ 次幂，第二项取 $1-b/2$ 次幂，相乘后再用 $|\delta V'|\le C A_*^c$，即控制 $|\delta V'\delta D_n|^b$，证明 (10)。

考察
$$
 I_j=\langle P^j q,(P^{s-j}D)V\rangle,\qquad 0\le j\le\lfloor s/2\rfloor .
$$
一次 $j\to j+l$ 的增量等于 $P^j q(X)$ 乘
$\delta V D_{s-j-l}(Y)$ 的期望。先将 $D_{s-j-l}(Y)$ 写成在 $X$ 的值加差，前项用 (5) 的 $L_l V$，后项用 (10)。因此
$$
 |I_{j+l}-I_j|\le C(R/(1+j))^\gamma(l/s)^{1/b}.
$$
由零走到一，其后加倍，末步截短。因 $\gamma<1/b$，求和连同最后一个 $I_j$ 至多为 $C(R/s)^\gamma$。对 $D$ 取上确界即得 (9)。

## 从最大失控阶数开始

反设 (2) 不成立。在一列反例中写
$$
 M=\max_{1\le i\le p/2}\ \sup_{t,Q_i:\ u_j\ge t}
         \|P^t Q_i\|_{p/i}^{1/i}/A(t)\longrightarrow\infty .
$$
这里 $1\le t\le N_0$。上确界对每个例子有限，由普通 Hölder 和 Markov 收缩即可。选取最大的 $i$ 使本阶上确界与 $M$ 的比值沿子列有正下界。由 (1)，$i<p/2$。取实现此下界一半的时间 $R$ 与相应的 $Q_i$。由 $\|Q_i\|_{p/i}\le\|q\|_p^i$ 与 $A(1)/A(R)\le C R^\gamma$ 有 $R\to\infty$。此后把 $q$ 除以 $M A(R)$，各 $Q_j$ 同步重算。于是 (8) 成立，且
$$
 \begin{gathered}
 f_t=P^t Q_i=P^t(qF),\qquad \|f_R\|_{p/i}\ge c_0>0,\qquad
 F=P^{u_1}Q_{i-1}\quad(i>1),\qquad F=1\quad(i=1),\\
 \sup_{\eta R\le t\le R,\ Q_{i+1}:\ u_j\ge t}
                 \|P^t Q_{i+1}\|_{p/(i+1)}\longrightarrow0
                    \qquad(0<\eta<1\text{ 固定}).
 \end{gathered} \tag{11}
$$
$F$ 是次数 $c=(i-1)/p$ 的慢函数。确实，将最前的传播拆出 $\lfloor R/2\rfloor$，对其余部分用 $M$ 定义，对拆出部分用 (4)。同理 $f_t$ 在 $t\ge\eta R$ 是次数 $i/p$ 的慢函数，常数可依赖 $\eta$。

取 $r=p/(p-2i)>1$。置 $h=B_{\lambda R}^2 |f_R|^{p/i-2}$，$\lambda>0$ 为充分小的固定数。由预解式 $h$ 是次数 $1/r$ 的非负慢函数，
$$
 (I+\lambda R L)h\ge0,\qquad \int h f_R^2\ge c_1>0 .               \tag{12}
$$
后式因为 $\|P^j f_R-f_R\|_{p/i}\le Cj/R$，用 Jensen 得
$\int h f_R^2\ge\int |f_R|^{p/i-2}(B_{\lambda R}^2 f_R)^2$，再用几何时间均值 $2\lambda R$ 和 (11)。下文取 (5) 的 $U$ 覆盖 $F,h$。于是 (9) 给
$$
 \|U^{-c}f_t\|_p+\|f_t\|_{p/i}\le C (R/(1+t))^\gamma
               \qquad(0\le t\le R).
 \tag{13}
$$
第二个范数用普通 Hölder 得到。再由无权 (4) 分半时间，任意固定 $m$ 有
$\|L^m f_t\|_{p/i}\le C_m t^{-m}(R/t)^\gamma$，$1\le t\le R$。

### 与单条物理链接合

先证对固定 $0<\eta<1$，
$$
 \sup_{\eta R\le t\le R}|\langle f_0,h f_t\rangle|\longrightarrow0.
 \tag{14}
$$
此处 $f_0=qF$。用 $V=f_t$ 作为 (9) 的慢乘子，另将其加入 (5) 的 $U$，代价可依赖 $\eta$。由 (7)，以 $h,F$ 为两因子，$j=i/p$，有
$$
 |\langle P^s(q f_t), L_l(hF)\rangle|
       \le C_\eta (R/(1+s))^\gamma (l/R)^{1/b}.
$$
故可将 $q f_t$ 传播 $\lfloor\varepsilon R\rfloor$ 步，配 $hF$ 的积分所付误差至多 $C_\eta\varepsilon^{1/b-\gamma}$，仍由加倍求和得出。取 $0<\varepsilon<\eta$。因为 $q f_t=q P^t Q_i$ **本身就是一条 $i+1$ 层链**，传播后的积分由 (11) 及 $\|hF\|_{p/(p-i-1)}\le C$ 趋零。送 $\varepsilon\downarrow0$ 即得 (14)。

## 带权短时间幂次的改善

写 $\|D\|_h^2=\int hD^2$。对每个固定 $0<x\le1$，下文的上极限先让该列反例趋向无穷。若对所有 $x$ 有
$$
 \limsup\ \sup_{xR\le t\le R}\|f_t\|_h\le C x^{-\beta},             \tag{15}
$$
其中 $0\le\beta\le\gamma$，则对任意固定 $\zeta>0$，
$$
 \limsup\ \sup_{xR\le t\le R}R\|Lf_t\|_h
                                  \le C_\zeta x^{-1-\beta-\zeta}.
 \tag{16}
$$
给一个不要求 $L^2(h)$ 解析性的证明。取固定大整数 $m$。在 $t,t-H,\ldots,t-(m-1)H$ 插值一阶后向或前向差分，$H=\lfloor c_m x^{1+\zeta}R\rfloor$。具体地，用这些节点的次数 $m-1$ Lagrange 多项式之值，在 $t+1$ 与 $t$ 相减，各系数为 $O_m(1/H)$。余项的 $h$ 范数至多
$C_m H^{m-1}\sup_{t-(m-1)H\le n\le t}\|L^m f_n\|_h$。这可从左端节点做离散 Newton 展开，前 $m$ 项精确消去，各节点余项为 $O(H^m)$ 倍最高差分，末端一步之差为 $O(H^{m-1})$ 倍。取 $c_m$ 小使所有节点至少 $xR/2$，用 (13) 后的高阶差分界和 $\|D\|_h\le C\|D\|_{p/i}$，得到 (16)，只须 $m\zeta>\gamma-\beta$。固定 $x$ 后 $H$ 最终为正，不涉及 $x$ 随列趋零。

取 $t_0\in[xR,R]$，把
$$
 D_s=\langle f_s,h f_{t_0-s}\rangle
$$
从 $s=0$ 推到 $\lfloor t_0/2\rfloor$。对一步 $s\to s+l$，写 $G=f_{t_0-s-l}$。则
$$
 D_{s+l}-D_s=\mathbb E f_s(X)\delta h\delta G
                     -\langle f_s G,L_l h\rangle .                  \tag{17}
$$
设 $H_*=h(X)+h(Y)$，$A_*=U(X)+U(Y)$。关键的两项能量为
$$
 \begin{aligned}
 \mathbb E H_*|\delta G|^2
   &\le C(l/R)x^{-1-2\beta-\zeta},\\
 \mathbb E A_*^{2(i-1)/(p-2)} H_*^{p/(p-2)-2}|\delta h|^2
   &\le C l/R .
 \end{aligned}                                                       \tag{18}
$$
这里第一式对各固定 $x$、一切足够大的列指标成立，常数独立于 $x$。的确，左边一半等于
$2\langle h G,L_l G\rangle-\langle G^2,L_l h\rangle$。由 (12)
$L_l h\ge-C_\lambda(l/R)h$，第一项用 (15)、(16) 及望远镜。对第二式，置 $w=U^{2(i-1)/(p-2)}$，$B=p/(p-2)$。有 $L_l w\ge-C(l/R)w$，又 $2(i-1)/(p-2)+B/r=1$。对 $h^B$ 用凸性余项，左侧至多常数倍的
$$
 B\langle w h^{B-1},L_l h\rangle-\langle h^B,L_l w\rangle\le C l/R
$$
（当 $i=1$ 时 $w=1$）。这里用 (5) 控制 $h,L_l h$。

由 $|\delta h|\le H_*$，有
$$
 U(X)^{cb}|\delta h\delta G|^b
 \le (H_*|\delta G|^2)^{b/2}
 \big(A_*^{2(i-1)/(p-2)}H_*^{B-2}|\delta h|^2\big)^{1-b/2}.
$$
结合 (13)、(18) 及 Hölder，(17) 给出
$$
 |D_{s+l}-D_s|
 \le C(R/(1+s))^\gamma\left[
       (l/R)^{1/b}x^{-1/2-\beta-\zeta/2}+(l/R)x^{-\gamma}\right].
 \tag{19}
$$
末项直接用无权的三个范数。取 $t_0$ 本身的尺度 $x=t_0/R$ 时，可先将 $x$ 分组在固定的二进区间内，以左端代替，故估计对 $t_0/R$ 有固定正下界时一致。加倍求和至一半时间，任一前缀的总误差至多
$$
 C\big(x^{d-\beta-\gamma-\zeta/2}+x^{1-2\gamma}\big)
           \quad (x\le t_0/R\le 2x).                              \tag{20}
$$
结合同一尺度上一致的 (14)，取 $t_0=2t$（$t>R/2$ 直接用 (13)），即把 (15) 的 $\beta$ 换为
$$
 \max\{0,(\beta+\gamma-d+\zeta/2)/2,\gamma-1/2\}.
$$
初始 $\beta=\gamma$ 由 (13) 给出。因为 $\gamma<1/b=1/2+d$，可取充分小的固定 $\zeta$ 并迭代有限次，得到某个 $\beta<1/2$。可将该 $\beta$ 稍微增大至同时满足 $2\beta\ge\beta+\gamma-d+\zeta/2$ 和 $\beta\ge\gamma-1/2$。于是 (14)、(20) 也给
$$
 \limsup\ \sup_{s,t\ge0:\ xR\le s+t\le R}
       |\langle f_s,h f_t\rangle|\le C x^{-2\beta}\quad(0<x\le1).
 \tag{21}
$$
为覆盖所有 $s$，若 $s\le t$，从零走到 $s$ 时截短最后一步，若 $s>t$ 则交换。

## 预解式收尾

设 $m=\lfloor\varepsilon R\rfloor$，$0<\varepsilon<1/8$，取固定充分小的 $0<\lambda'\le\lambda$，写 $v=B_{\lambda'R}f_m$。由非负性和
$2vLv-L(v^2)\ge0$，
$$
 2\langle h f_m,v\rangle
 \ge\langle v^2,2h+\lambda' R Lh\rangle\ge\|v\|_h^2\ge c_2>0 .
 \tag{22}
$$
最后一步由 (12) 有 $\|P^{R-m}v\|_h\le C_\lambda\|v\|_h$，而
$P^{R-m}v=B_{\lambda'R} f_R$ 与 $f_R$ 的 $p/i$ 范数之差至多 $C\lambda'$。常数与 $\varepsilon$ 无关。

另一方面，将 $v$ 的几何级数按 $m+j$ 分组。对 $m+j\le\eta R$，先取 $0<\varepsilon<\eta/2<1/8$ 固定，(21) 及每项权重 $O_{\lambda'}(R^{-1})$ 给这组的上极限至多 $C_{\lambda'}\eta^{1-2\beta}$，因为只需有限个二进组。对 $m+j>\eta R$，有
$$
 \limsup\ \sup_{t\ge\eta R}|\langle f_m,h f_t\rangle|
                         \le C_\eta\varepsilon^{1/b-\gamma}.
$$
确实，(14) 对 $t\ge\eta R$ 同样成立，其证明只用到 $f_t$ 的慢函数界及 (11) 的内部间隔下界。将 (17) 从零推至 $m$，取 $t_0=t+m$，此时 (18) 的第一式由 $G$ 的慢函数界直接得到，求和给上式。先送 $\varepsilon\downarrow0$，再送 $\eta\downarrow0$，与 (22) 矛盾。命题得证。

## 三维临界球面模型

取[荷二指数二分](tensorgap.md)的同一个三维临界态和全部记号，固定任意有限整数 $N\ge2$。零外场，自旋为单位球面，最近邻铁磁，温度取[周期磁化率端点](../continuity/endpoint.md)，XY 也可取自由磁化率端点。先取该文指定的全空间态。写 $z_x=s_x^1+\mathrm i s_x^2$，$G(x)=\langle z_x\bar z_0\rangle$，$K(x)=\langle z_x^2\bar z_0^2\rangle$，$g(l)=G(le_1), k(l)=K(le_1)$，$X_R=\sum_{|x|_\infty\le R}G(x)$，$a_R=X_R/(2R+1)^3$。

在[反对称磁腿 (1)–(2)](oddchannel.md)及[荷二指数二分 (3)](tensorgap.md)中可将
$$
 0<\sigma<\rho/4\qquad\text{放宽为}\qquad 0<\sigma<\rho/2 .
 \tag{23}
$$
具体地，$R=2^j$，$w_i=2^{3i} k(2^i)$，要求 $X_l/X_R\le C(l/R)^\rho$ 对 $1\le l\le R$ 及 $w_i\le C 2^{\sigma(j-i)}w_j$ 对 $0\le i\le j$，其中 $0<\rho\le2$。后一个局部命题另保留该文的向外控制。

核对各项输入。[荷二逐腿权 (11)](tensorhardy.md) 的两侧级数只需 $\sigma<\rho$。因此写 $B=\sqrt{k(R)}$，每一个双荷端的权在最近距离截断到 $1\le l\le R$ 时至多为 $C B(R/l)^{3/2+\sigma/\rho}$。取任意固定偶数 $p$ 大到 $\gamma=1/2+\sigma/\rho<1-1/p$。对一层上支撑直径不超过 $R$ 的实权 $f$，置 $q=\sum_v f_v\Re(z_{(0,v)}^2)$。在 $p$ 个层间隔至少 $t$ 的层上，每层各放一个这样的 $q$，乘积期望绝对值至多为
$$
 C_p A(t)^p,\qquad A(t)=R B (R/t)^\gamma\|f\|_{\ell^2},
                   \qquad 1\le t\le R .
$$
同层的 $p$ 阶矩用 $t=1$ 也成立。的确，各端指向最近的另一端，用统一全序破平局。横向核为
$C B(R/(t+|v|_\infty))^{3/2+\sigma/\rho}1_{|v|_\infty\le R}$，二范数至多 $C R B(R/t)^\gamma$。逐叶 Cauchy–Schwarz，最后二环用平方核的行和，正是[张量矩的求和证明](tensorhardy.md)。固定更少的层同样成立，奇数个 $q$ 的期望为零。

在[单副本 Walsh 链](oddchannel.md#只在一份自旋上变换符号)中，$q$ 是对角乘子，故层矩恰为原物理柱态的矩。为使用 (1)，固定 $R$ 和 $f$，先对横向偶周期、轴向无限的圆柱取柱宽极限。任意间隔序列可抽子列使每个间隔固定或趋于无穷。由局部收敛，固定间隔的各串均趋向全空间矩，各串之间在极限中分解。对此，第一串是固定支撑的有界局部读数，后一串开始以前已有趋于无穷的时间。用物理柱态的正转移把第一串的中心化边界向量传播此段时间，二范数至多是传播任意固定 $D$ 步后的二范数，其他读数用固定的无穷范数即可。该平方在柱宽极限是第一串与相隔 $2D$ 的镜像串的协方差，送 $D\to\infty$ 后由[端点的尾平凡性](../continuity/endpoint.md)消失。逐串重复即可。这样得到对所有内部间隔一致的 (1)，常数可放大固定倍数，所需柱宽可依赖 $R,f$。零权时直接略去。

应用 (2)，得该 Walsh 链的 $\|P^t q\|_p\le C_p A(t)$。特别地，反对称磁腿文中 (9) 的第一项仍然成立。其余步骤只要固定分离距离的逐腿权与归一化三点均值，因而证明 (23)。在[荷二指数二分](tensorgap.md)的调和极限中也只用固定距离的逐腿权，向外的固定幂次条件不变。这里没有把整条普通开链的几何事件等同于四阶亏损。

由此，若全部二进半径上的普通磁场
$$
 \frac1{R^3\sqrt{a_R}}\sum_u f(u/R) z_u
$$
有非退化圆对称复无质量自由场的二、四点测试矩极限，则
$$
 \boxed{\qquad k(r)=r^{-2+o(1)}\qquad\text{或}\qquad
                  k(r)=r^{-4+o(1)}.\qquad}                        \tag{24}
$$
确实，沿用[该文的纪录选择](tensorgap.md#从局部命题到二分)，现在每个 $0<\sigma<1$ 都可取 $2\sigma<\rho<2$。若某个 $2^{\sigma j}w_j$ 有无穷纪录，得到第一支。否则每个这样的 $\sigma$ 都有 $w_j\le C_\sigma 2^{-\sigma j}$，即 $k(r)\le C_\epsilon r^{-4+\epsilon}$ 对任意 $\epsilon>0$ 成立。

补出最后一支的反向界。由普通二点矩极限，$g(R)\asymp a_R$，$g(cR)\asymp_c a_R$，取整隐含在内，见[同文末节](tensorgap.md)。固定 $a=0,b'=Re_1$，在有限周期盒中从 $a$ 至 $b'$ 的一条普通开链必访问 $R/4\le |x|_\infty\le R/2$ 的至少 $cR$ 个不同点，先固定 $R$ 再取盒宽趋于无穷。以[一访恒等式](universalwire.md)换为三点，
$$
 c R g(R)\le\sum_{R/4\le |x|_\infty\le R/2}
              \langle z_a z_{b'}\bar z_x^2\rangle
 \le C R^3 a_R\sqrt{k(\lfloor c' R\rfloor)} .
$$
上界用[轴点链 (8)](tensorhardy.md) 的证明，辅助半径可固定为 $\lfloor R/8\rfloor$，两根普通腿与标记均相距至少 $R/4$，普通轴值固定倍率比较已具备。这给 $k(r)\ge c r^{-4}$，先在二进尺度再用轴向单调性。于是有 (24)。

两支都尚未排除，特别是第二支的上界与路径长度只差次幂因子。临界性用于端点纯态及[荷二逐腿权](tensorhardy.md)所需的磁二点下界与滑动红外估计。Markov 命题本身无临界假设。
