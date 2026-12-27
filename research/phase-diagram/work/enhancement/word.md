# 两张圆周中任意局部中性读数都能由一处半径响应控制

研究推导，待复核。取有限简单图的四分量均匀球面先验，指数为
$$
                \sum_{ij}\left(J_{ij} P_i\cdot P_j
                                   +K_{ij} Q_i\cdot Q_j\right),
        \qquad P_i=r_i e^{\mathrm i\theta_i},\quad
                     Q_i=\sqrt{1-r_i^2}e^{\mathrm i\phi_i}.
$$
最大度有固定上界，所有边的 $J,K$ 在固定正紧区间。记 $a_i=r_i^2$。允许附加非负有界的单点项 $h_i X_i+u_i X_i^2$，其中 $X_i=r_i\cos\theta_i$。每一块可另外有不接触下文局部点集 $D$ 的非负系数[圆周同类项](../anisotropy/replica.md#允许的读数)。

## 结论

固定有限连通点集 $D$ 和 $o\in D$。取
$$
 \begin{aligned}
   F&=\left(\prod_i r_i^{m_i}\right)\cos(q\cdot\theta),\\
   U&=f(a_D)\cos(p\cdot\theta)\cos(b\cdot\phi),
      \qquad |f|\le1,\quad
      \operatorname{supp}p,\operatorname{supp}b\subseteq D,\quad
                 \sum p_i=\sum b_i=0.
 \end{aligned}
$$
三张荷表为整数，$m_i$ 为非负整数。不要求 $F$ 中性。则
$$
 \boxed{\qquad
      |\operatorname{Cov}(F,U)|
          \le C d\left[\log(e/d)\right]^C,\qquad
                 d=\operatorname{Cov}(F,a_o)\ge0 .
       \qquad}                                                      \tag{1}
$$
右端在零处按连续值。常数只再读 $|D|,\|p\|_1,\|b\|_1,\sum_{i\in D}m_i$。允许将 $F$ 的 $D$ 外径向因子改成任意取值于 $[0,1]$ 的逐点非降函数的积。也可将 $F$ 换成第二块的相应测试，此时用 $d=-\operatorname{Cov}(F,a_o)$。特别地，当 $p=b=0$ 时已覆盖不需要光滑性或单调性的全部有界局部半径读数。纯零场主图上，任意两平面各自正交不变的局部多项式均可用有限线性组合处理。

这里不要求格点维数，也不要求中性项和指定点之间有两条路。与单张硬半径圆周的[局部改路](../scalar/plant.md#从固定角表到指定真键)不同，两份半径的局部大小次序允许在真边上同时使用正弦与余弦。下面只改动固定点集中的有限个额外因子。

## 给定无序对后的读数

取两份独立先验，给定各点的无序半径对，按[双副本](../anisotropy/replica.md#逐点展开)引入独立公平号 $\epsilon_i$。第一份取较大半径时为正。令
$$
       r_i=p_i^*+d_i^*\epsilon_i,\qquad
       \sqrt{1-r_i^2}=v_i-w_i\epsilon_i ,
$$
四种系数均非负。双角变换写 $\theta=\alpha+\gamma,\ \theta'=\alpha-\gamma$，第二块用 $\eta,\xi$。式中 $cc$ 指相应荷在该块两张新角上的两个余弦之积，$ss$ 同理。按 $P_e=P_i\cdot P_j,\ Q_e=Q_i\cdot Q_j$，有
$$
 \begin{aligned}
    P_e^+&=(P_e+P_e')/2
       =(p_i^*p_j^*+d_i^*d_j^*\epsilon_i\epsilon_j)\,cc
           -(d_i^*p_j^*\epsilon_i+p_i^*d_j^*\epsilon_j)\,ss,\\
    Q_e^+&=(Q_e+Q_e')/2
       =(v_i v_j+w_iw_j\epsilon_i\epsilon_j)\,cc
           +(w_i v_j\epsilon_i+v_i w_j\epsilon_j)\,ss .
 \end{aligned}                                                      \tag{2}
$$
角荷在每条真边上均为 $i-j$。每个 $cc$ 因子可选择不带号或两端都带号，每个 $ss$ 因子可选择任一端带号。用 $F^-=(F-F')/2$ 和 $(a_o)^-=(a_o-a_o')/2=2p_o^*d_o^*\epsilon_o$。将 $Z^2d/2$ 写成两份指数下插入 $F^-(a_o)^-$ 的未归一积分，$Z$ 为单份配分。展开所有指数并逐项选择 (2) 及 $F^-$ 等项中的单项。符号积分要求每处号次数为偶，两块角积分各为一个实积分的平方，唯一负号来自第一块的 $ss$，实积分非零时其数为偶。故每个留下的项都非负。

左边同样插入 $F^- U^-$。固定 $D$ 内无序对后，函数 $f$ 变为 $|D|$ 个号的函数，其 Walsh 系数的模均至多一。将 $U^-=(U-U')/2$ 展开，可用下述项的和表示。
$$
               c_A\prod_{i\in A}\epsilon_i\ T_s(p) T_t(b),
 \qquad T_0=cc,\quad T_1=ss,\qquad
                |A|\equiv 1+s+t\pmod 2,\qquad |c_A|\le1 .           \tag{3}
$$
确实交换两个副本使全部号反号，并令 $ss$ 反号。下文只须对各项取绝对值。

## 在同一棵树上处理角和号

在 $D$ 中取一棵生成树。对每一个号积分非零的输入项，先保留 $F^-$ 和全部原指数项选出的角因子与号。现在将 (3) 换成一处 $(a_o)^-$ 和有界数目的新增真边因子。

先看两平方中各自被平方的一个实积分。对 $p$，沿树搬运整数荷，写
$$
                  p\cdot\alpha=\sum_{ij\in T} n_{ij}(\alpha_i-\alpha_j),
           \qquad \sum |n_{ij}|\le |D|\|p\|_1.
$$
把余弦或正弦展开为真边余弦和正弦的多项式，次数及绝对系数和有固定上界，正弦数奇偶性为 $s$。对 $b$ 也做相同展开，正弦数奇偶性为 $t$。此外，在第一块每一条树边上乘入
$$
         1=\cos^2(\alpha_i-\alpha_j)+\sin^2(\alpha_i-\alpha_j).
$$
实积分的平方以固定倍数的各项积分平方和上估。于是每个输出项的新增角因子正是 (2) 中若干 $cc,ss$ 的积。所有固定倍数与原 Taylor 次数无关。

按 (2) 给每一份新增真边因子任选号项。单看这些新号及 $(a_o)^-$ 的号，奇次点集的大小模二为 $s+t+1$。与输入要替换的 $A$ 的对称差因此是偶集。每条树边至少有一份新增因子，切换它的两种号项会同时翻转两个端点。沿树即可消去该偶集，角因子完全不变。因而每个上估用的平方都能匹配到右侧一个非负项。单点 $D$ 时两个荷都为零，树边和偶集均为空。

## 半径积分的费用

设 $S$ 包含与 $D$ 相接的边和 $D$ 中的单点项，两块在 $S$ 上的 Taylor 总次数为 $n$。上述新增次数有固定上界。考虑 $i\in D$ 的无序对，把大、小半径写作 $\cos x,\cos y$，其中 $0<x<y<\pi/2$。先验密度为 $2\sin(2x)\sin(2y)$。写 $m=(x+y)/2,\ l=(y-x)/2$，则
$$
      (p_i^*,d_i^*,v_i,w_i)
         =(\cos m\cos l,\ \sin m\sin l,\ \sin m\cos l,\ \cos m\sin l).
$$
将每个 $(x,y)$ 沿直线向同一个固定内点移动
$\delta=1/(n+2)$ 比例。所有这些一元正弦余弦及先验中的两项正弦均为其区间上的非负凹函数。每个因子至少保留原值的 $1-\delta$ 倍，并且至少为 $c\delta$。相应变换的 Jacobian 为 $(1-\delta)^{2|D|}$。

输入和输出共有的原边系数只读 $O(n)$ 个这种因子。$F^-$ 中 $D$ 内的半和、半差也保留常数倍，因为
$$
      (\cos^k x-\cos^k y)/2
        =d_i^* \sum_{j=0}^{k-1}(\cos x)^j(\cos y)^{k-1-j}
               \qquad(k\ge1).
$$
新增的号系数和 $(a_o)^-$ 的系数共只读固定数目的因子。故对 $D$ 内各点的无序对积分后，原项的径向权至多为对应输出的 $C(n+2)^C$ 倍，已用掉 $|c_A|\le1$。这一步允许固定外部无序对，且与角积分无关。

## 对次数求和

可按 (2) 中每条边的四种单项分别展开指数，各自有阶乘分母。新增固定个因子至多再付 $C(n+2)^C$。每种新增单项都来自固定树，新增次数有界，给定输出后可能的原次数表及 (3) 选择数也有固定上界。于是所有 $n\le M$ 的项在除以配分平方后至多贡献
$$
                      C(M+2)^C d .
$$
对 $n>M$ 可直接在**未拆角因子**的指数 Taylor 展开中估尾，保留 $S$ 外整个实权。每个原读数模至多一，$S$ 上指数绝对值有固定上界，删掉 $S$ 后的配分与原配分之比也有固定上界。故余项至多 $C\exp(-M\log M+ C M)$。当 $d=0$ 时送 $M\to\infty$，否则取 $M=\lceil C_0\log(e/d)\rceil$，$C_0$ 充分大。得到 (1)。
