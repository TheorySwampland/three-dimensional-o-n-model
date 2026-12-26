# 两个活动点与一枚额外根的精确公式

**研究推导，待复核。** 在[指定子集](subset.md)中取两根活动腿。若只有一根对应额外根，则两份单臂预报恰有一份改变，改变量由两点直接接合的质量决定。用反号腿还可给出两枚额外根同时存在时的判别式。

## 两臂试验

在[子集公式](subset.md#记号与结论)的联合极限中，$A=\{i,j\}$。记
$$
 \begin{gathered}
  P(b)=L_i(b)L_j(b),\qquad
  A_i(b)=Q_{\{i\}}(0,b)=\lim\frac{V_q(y_i,b)}{V_q(y_i,F)},\\
  R=\lim\frac{W_i W_j}{W_{\{i,j\}}},\qquad
          h=\lim\frac{V_q(y_i,y_j)}{W_{\{i,j\}}}.
 \end{gathered}
$$
$A_j$ 同样定义。$R\ge1$，$0\le h<\infty$，两者紧性见[换接及最高次比较](subset.md#每一对互补表在最高次取等)。$L_i,L_j$ 是两臂都接完时真实终端的预报。$A_i,A_j$ 则是在当前共同图上分别只开一条臂的端窗比。$Q=Q_\varnothing$ 表当前图去掉 $e^{G(a,b)}$ 后的配分。

若额外根恰有一枚，设对应编号为 $j$，即 $C=\{j\}$。写 $d=d_\varnothing>0$。则
$$
 \boxed{\begin{aligned}
       Q(a,b)&=1+d L_j(a)L_j(b),\\
       R&=1+d h,\qquad
            A_i(b)=\frac{L_i(b)+d h L_j(b)}{1+d h},
                     \quad A_j(b)=L_j(b).
 \end{aligned}}                                                     \tag{1}
$$
所以在 $L_i\ne L_j$ 时，若 $A_i=L_i$ 则直接接合比 $h$ 必为零。额外根数为零时总有 $R=1$ 及两份单臂预报不变。

也可在其它来源的两臂试验上使用。固定一列当前有限零场球面图及两根活动点，只需下列局部输入。

* $V_q(F,F)$ 有界，$W_{\{i,j\}}>0$，直接接合比有界。
* 两臂共同接到 $F$ 后的末图，及两点直接接成一条桥后的末图，磁配分的极限皆为 $e^{G(a,b)}$。具体在前一张表按 $W_{\{i,j\}}$ 除过后取末图系数绝对差的一次均值，在后一张表的原始未归一积分中也除以 $W_{\{i,j\}}$。对每一固定次数及受 $F$ 支配的所需磁窗有此收敛即可。
* 两臂的终端比乘积在条件积分下分离成 $L_i(b)L_j(c)$，允许两端各自取所需窗，$L_i(F)=L_j(F)=1$。

事实上这就给出[两套交错](rank.md#末行多项式与最高项)所需的末行及[翻号表 (2)](subset.md#换接和两种号)。各行配分的复紧集界由当前大窗方差有界及根交错给出。翻号表在 $a=b=\sqrt s F$ 上的常数和一次系数有界，由前述输入即可。它由单正腿再作负源偏导，因而它的根与单正腿的根交错。单正腿在 $\sqrt s$ 上为奇式，去掉原点根，翻号表是偶式，故翻号表去掉最大的一枚根参数后，其余根参数和连同指数项由单正腿的相应全和上控。于是翻号表由 $(C+Cs)e^{Cs}$ 上控，常数项趋零时同样有效。若逐图常数恰为零，先把两点以任意小正边连通再取限。其余源由系数正性放大到同窗。此后只用有限图的荷源符号。

## 全部系数

置 $\kappa_i=d_{\{j\}}$ 若 $i\in C$，否则 $\kappa_i=0$，交换 $i,j$ 定义 $\kappa_j$。由[指定子集 (1)](subset.md#记号与结论)，
$$
 \begin{aligned}
    Q_i(a,b)&=A_i(b)+\kappa_j L_j(a)P(b),\\
    Q_j(a,b)&=A_j(b)+\kappa_i L_i(a)P(b),\\
    Q(a,b)&=1+D(a,b)+R\kappa_i\kappa_j P(a)P(b).
 \end{aligned}                                                       \tag{2}
$$
$Q_i=Q_{\{i\}}$，$D$ 为双线性式。末行仅在 $|C|=2$ 时有最高二次项，其系数正由[最高次取等 (5)](subset.md#每一对互补表在最高次取等)给出。

写
$$
                 \lambda_i=1-h\kappa_j,\qquad
                 \lambda_j=1-h\kappa_i.
$$
则
$$
 \boxed{\begin{aligned}
       A_i&=\lambda_i L_i+h\kappa_j L_j,\qquad \lambda_i\ge0,\\
       A_j&=\lambda_j L_j+h\kappa_i L_i,\qquad \lambda_j\ge0,\\
       D(a,b)&=R\left[\kappa_i L_i(a)A_i(b)
                         +\kappa_j L_j(a)A_j(b)\right],\\
   \big|R(1-h\kappa_i-h\kappa_j)-1\big|
                  &\le 2h\sqrt{R\kappa_i\kappa_j}.
 \end{aligned}}                                                      \tag{3}
$$
由 (3) 立刻得到 (1)，此时 $\kappa_i=0$，$d=R\kappa_j$，最后一式右端为零。

为证前两行，翻转第 $j$ 枚荷，在[对数偏导 (3)](subset.md#换接和两种号)取 $a=F,b=\mathrm i v$，$v$ 为任意实窗。翻号表去指数后为 $h+\mathrm i L_i(v)$，而单腿表为 $\mathrm i A_i(v)-\kappa_j P(v)$。于是
$$
                 L_i(v)(A_i(v)-h\kappa_j L_j(v))\ge0 .
$$
两个线性式在所有实窗上乘积非负，后一项必为前一项的非负倍数，取 $v=F$ 即得所求，交换得到另一行。

## 实边界的两份 Rayleigh 不等式

取任意实窗 $u,v$，令 $a=\mathrm i u,b=\mathrm i v$。原配分在这组变量及其它实标签位置的逐项 $\mathrm i$ 旋转后是实稳定极限。于是把任意两根荷分别当作偏导变量 $x,y$，原配分 $J$ 满足
$$
                   J_xJ_y-J J_{xy}\ge0 .
$$
事实上在实稳定多项式逼近上，$J_x/J$ 固定其余实变量后作为 $y$ 的函数在上半平面有非正虚部，故在实轴的正则点导数非正。以乘回分母的形式用连续性及紧集逼近即可。这里取实边界而非规定 $u,v$ 在正锥内。

以下各式已消去共同正因子 $e^{-2G(u,v)}$，并除以两臂质量。设
$$
  B_i(u,v)=A_i(v)-\kappa_j L_j(u)P(v),\qquad
  B_j(u,v)=A_j(v)-\kappa_i L_i(u)P(v),
$$
写 $Q_*=1-D(u,v)+R\kappa_i\kappa_j P(u)P(v)$。两枚都取正荷，由每次偏导多一个 $\mathrm i$，得到
$$
             R B_i(u,v) B_j(u,v)-Q_* P(v)\ge0 .
$$
左侧关于 $u$ 的二次项抵消，剩下的仿射式要在所有 $u$ 上非负，故一次项为零。这就得到 (3) 的双线性公式，先在 $P(v)\ne0$ 上作除法，再用连续性。

再将第二枚换成负荷，得到
$$
             R B_i(u,v) B_j(v,u)+
                     Q_*\big(h-L_j(u)L_i(v)\big)\ge0.
$$
代入刚求得的 $D,A_i,A_j$，取 $u=x F,v=F$ 即化为
$$
               h+\big[R(1-h\kappa_i-h\kappa_j)-1\big]x
                           +R h\kappa_i\kappa_j x^2\ge0 .
$$
$x$ 取遍实数，判别式给出 (3) 最后一行。整个推导不要求 $L_i$ 与 $L_j$ 不同。
