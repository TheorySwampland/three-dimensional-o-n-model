# 只排除零维温度集的局部磁投影

本文改进[一荷秩一结论](rank.md)的温度范围，并加强其中的逐点误差。在行列式的一端同时使用单点和任意固定模板，可将整张相关矩阵的偏差直接用温度积分控制。无需再假设最近邻热容有限。

## 结论

在三维最近邻零场铁磁 XY 的自由立方盒极限中，设 $\beta_\chi<\beta_m$。沿用[一荷秩一](rank.md)的 $c(p),G,X_R$ 等记号。在 $[\beta_\chi,\beta_m]$ 上有一个 Hausdorff 维数为零的例外集。在其外同时有以下结论。

* 对总荷为一的每个固定整数荷 $p$，存在常数 $0<a_p<\infty$，原点单位荷的常数为一。对任意两个这样的 $p,q$，
$$
 \boxed{\quad
 \frac1{X_R}\sum_{x\in Q_R} G(x)
     \left|\frac{c(p-\tau_x q)}{G(x)}-a_p a_q\right|^2
                   \longrightarrow0 .
 \quad}                                                            \tag{1}
$$
* 每个实有界局部 Borel 读数 $F$ 都有与尺度无关的两个实系数 $u_F,v_F$，使得对任意 $1\le k<\infty$，
$$
 \boxed{\quad
 \sup_{|b_x|\le1}
 \left\|\frac1{\sqrt{R^3 X_R}}\sum_{x\in Q_R} b_x
       (F\circ\tau_x-\mu_\beta F-u_F X_x-v_F Y_x)\right\|_k
 \longrightarrow0 .
 \quad}                                                            \tag{2}
$$
* 当 $\beta<\beta_m$ 时，齐次正场的一荷比也有同一极限，$M_p(h)/M(h)\to a_p$。

另外在该区间 Lebesgue 几乎处处，对任意固定 $\epsilon>0$ 有更强的全方向估计
$$
 \boxed{\quad
       c(p-\tau_x q)-a_p a_q G(x)
            = O_{\beta,p,q,\epsilon}((1+|x|_\infty)^{-2+\epsilon}) .
 \quad}                                                            \tag{3}
$$
特别地 (3) 可以直接代替此前的平方可和误差。这里只是温度例外集的缩小。零维集仍可含某个指定的端点，尚未由此解决端点的投影或两个阈值的比较。

## 一端是单点与模板的混合

先在一个闭温区 $[a,b]\subseteq[\beta_\chi,\beta_m]$ 上证明，允许采用整个区间，设 $a<b$。本节的 $p,p'$ 总荷均为一，$d=p-p'$ 是一条有向近邻键。设 $q$ 是任意固定一荷，记
$$
    r(x)=\frac{c(p-x)}{c(p'-x)},\qquad
    r_q(y)=\frac{c(p-\tau_y q)}{c(p'-\tau_y q)}.
$$
所有模板固定后，分母分子都分别与 $G(x)$ 或 $G(y)$ 双向一致可比，由[有限移荷](../infrared/sharpness/charge.md#移动有限个单位荷)。在[行列式 (3)](rank.md#两对任意一荷)的右端使用 $x,\tau_y q$，得
$$
 \begin{aligned}
 G(x) G(y)|r(x)-r_q(y)|^2
     &\le C \operatorname{Cov}(C_d,C_{x-\tau_y q}),\\
 V_R&=\frac1{X_R^2}
     \sum_{x,y\in Q_R}G(x)G(y)|r(x)-r_q(y)|^2 .
 \end{aligned}                                                       \tag{4}
$$
这里的同号荷因子至多为 $C G(x)G(y)$，只需分别将两端局部模板归并，再用四腿配对。

对 $x-y$ 分组，再把 $x$ 平移到原点，每个固定差值只需对 $d$ 的一批不同平移求协方差。写
$$
                  T_R=\sum_{w\in Q_{2R}} c(0-\tau_w q).
$$
由 $T_R\asymp X_{2R}\asymp X_R$ 和协方差非负，得到
$$
 \boxed{\qquad
      \int_a^b V_R\,d\beta\le C/X_R(a),\qquad
      \int_a^b X_R V_R\,d\beta\le C\log(2R).
 \qquad}                                                            \tag{5}
$$
具体地，(4) 右侧求和的上界是在所有近邻键上对 $T_R$ 的温度响应之和。先把分母换成常数倍的 $T_R^2$ 或 $T_R$，在大有限盒上分别积分 $-1/T_R$ 或 $\log T_R$ 的导数，随后用 Fatou。下端 $T_R(a)$ 在自由极限与 $X_R(a)$ 可比，上端至多 $|Q_{2R}|$。整个温区有 $X_R\ge cR$，只需[首次越界](../infrared/scale.md)。

## 坏温度的区间数

在 $[a,b]$ 上 $V_R$ 的总变差至多 $C\log(2R)$。为说明这一点，可以把 (4) 的平方展开。每项的被加函数形如
$$
 X_R^{-2}G(x)G(y)\,r(x)^{j}r_q(y)^{2-j},\qquad j=0,1,2 .
$$
其中每个相关读数都是非负不减函数。对温度分划的相邻两点，只需在两个算术和之间逐项更换因子。以下给出处理分母的细节。

记 $P_x=G(x)/X_R$，$x\in Q_R$。对 $s<t$，
$$
 \sum_x |P_x(t)-P_x(s)|
 \le 2\frac{X_R(t)-X_R(s)}{X_R(t)}
 \le 2\log(X_R(t)/X_R(s)).
$$
记 $A_x,B_x$ 为 $r(x)$ 的分子分母，则
$$
 G_t(x)|r_t(x)-r_s(x)|
 \le C[A_x(t)-A_x(s)+B_x(t)-B_x(s)]
$$
由先用 $B_x(t)$ 作共同分母和比值有界即得。设 $A=\sum A_x,B=\sum B_x$，二者均与 $X_R$ 可比，故
$$
 \sum_x P_x(t)|r_t(x)-r_s(x)|
 \le C\big[\log(A(t)/A(s))+\log(B(t)/B(s))\big] .
$$
$r_q$ 的估计完全相同。各比值有界，于是由 $V_R$ 定义先改权重再改被积函数，沿任意温度分划求和得到所需总变差界。不必假设所有这些读数对温度可微。

置 $R=2^j$，$\eta=j^{-6}$。把 $V_R>\eta$ 的温度按下列等价关系分组。两点间的整个闭区间上 $V_R>\eta/2$ 时归在一起。若有 $N$ 组，从每组取一点按顺序排列，相邻代表点间必有降到 $\eta/2$ 的点。故 $N\le1+Cj/\eta$。每组凸包的长度至多是 $V_R>\eta/2$ 的总长度，由 (5) 至多 $C 2^{-j}/\eta$。退化单点也可用该长度的区间覆盖。对每个 $\alpha>0$，
$$
        \sum_{j\ge1}(1+Cj^7)(Cj^6 2^{-j})^\alpha<\infty .
$$
故除一个 Hausdorff 维数为零的温度集外，终有 $V_{2^j}\le j^{-6}$。模板及路径可数，可用同一例外集。

## 确定比值

记 $\overline r_j=\sum_{x\in Q_{2^j}}P_x r(x)$，权重用相应半径。先在 (4) 令 $q$ 为原点的单位荷。则小盒和大盒的方差界以及 $X_{2R}\le C X_R$ 给
$$
 \sum_{x\in Q_{2^j}}P_x |r(x)-\overline r_j|^2\le C j^{-6},
 \qquad |\overline r_j-\overline r_{j+1}|\le C j^{-3}.
$$
这给出一个严格正的极限 $\lambda_{p,p'}$。再对任意固定 $q$ 用 (4)，先在 $x$ 上作 Jensen，则
$$
                \sum_{y\in Q_{2^j}} P_y
                        |r_q(y)-\lambda_{p,p'}|^2\longrightarrow0 .
$$
把从 $\delta_0$ 到 $p$ 的一条路径分成相差近邻的若干步，定义 $a_p$ 为各相邻比值极限的乘积。先在 $q=\delta_0$ 时相乘，由各比值双向有界，误差在相同加权二范数中趋零，故 $a_p$ 不依赖路径。再对任意 $q$ 使用相同路径，并用 $c(0-\tau_x q)=c(q-(-x))$ 及 $G(-x)=G(x)$。得到 (1)，非二进半径由 $X_{2R}\le C X_R$ 补齐。

对每个一荷三角多项式，(1) 与 Cauchy–Schwarz 给出减去相应自旋倍数后，自配对的绝对值在 $Q_R$ 上求和为 $o(X_R)$。这足以让[一荷局部读数逼近](rank.md#任意有界局部读数)的论证原样成立。其高阶插值只使用[局部荷行和界](local.md)的 $q=1$ 情形。对剩余读数，先按共同旋转 $\pi$ 的奇偶分解。奇部减去总荷 $\pm1$ 后可用同一行和界的 $q=3$ 情形。偶部使用[自旋反号偶的平方和界](even.md)。因 $G(x)\to0$ 且 $X_R\to\infty$，$\sum_{Q_{2R}}G(x)^2=o(X_R)$，故两者在全部有限阶范数中消失。这证明 (2)。这里不使用几乎每温度的中性白噪声输入。

## 更好的逐点余项

在 Lebesgue 几乎每个温度，用 (5) 的第二式和 Borel–Cantelli 得 $X_{2^j} V_{2^j}\le C_\beta j^3$。于是上一节各平均的一步变化至多 $C j^{3/2}/\sqrt{X_{2^j}}$。对 $i\ge j$ 求尾，在 $i\le4j$ 用盒和单调性，其余用 $X_{2^i}\gtrsim 2^i$ 及 $X_{2^j}\lesssim2^{2j}$。得到
$$
 \sum_{x\in Q_{2^j}}G(x)
      \left|c(p-\tau_x q)/G(x)-a_pa_q\right|^2\le C_{\beta,p,q}(1+j)^5.
$$
其中仍只使用有限乘积的比值有界。写 $f(x)$ 为 (3) 左端，则 $R=2^j$ 时
$$
          \sum_{R/2\le|x|_\infty\le4R}|f(x)|^2
              \le C R^{-1}(1+j)^5 .
$$
在 $R\le|x|_\infty\le2R$ 的一个小固定比例邻域中，任意固定 $l$ 阶纯轴差分为 $O_l(R^{-1-l})$。依据为[联合谱锥下的差分](rank.md#平方可和误差)，两端有限支撑读数的镜像平方范数分别是 $O(R^{-1})$，在空带中对乘子留出 $l$ 阶即可。这里对原读数和 $G$ 分别取差分。

取 $m=\lfloor R^{1-\delta}\rfloor$，$0<\delta<1$。沿三个轴依次用长度 $m$ 的有符号平均，系数模至多 $C_l/m$，总和一，一至 $l-1$ 阶矩为零。其存在性由 $[0,1]$ 上前 $l$ 个单项式的可逆 Gram 矩阵作 Riemann 逼近即得。平均误差至多 $C_l m^l R^{-1-l}$，平均量至多 $C_l m^{-3/2}R^{-1/2}(1+j)^{5/2}$。给定 $\epsilon>0$ 先取 $3\delta/2<\epsilon$，再取 $l\delta>1$，即得 (3)。

## 同一个系数的正场辨认

取 $[a,b]\subseteq[\beta_\chi,\beta_m)$。对相邻模板 $p,p'$ 使用[场腿标记 (7)](marked.md#在双角展开中标记一条指定场腿)，其中 $B_p(R)=\sum_{x\in Q_R}c(p-x)$。取 $h=h_n=2^{-n}$，$R=\lceil h^{-1/5}\rceil$。由[五次方上界](field.md)在 $\beta\le b$ 一致有 $M\lesssim h^{1/5}$。又 $X_R\gtrsim R$，$H_0\le M^2$，故 (7) 的方括号至多 $C h^{1/5}$。用[温度预算](../lee/pressure.md#压强预算)，
$$
 \int_a^b
 \left|\frac{M_p(h)}{M_{p'}(h)}-\frac{B_p(R)}{B_{p'}(R)}\right|^2 d\beta
               \le C (1+n) h^{1/5}.
$$
相乘得到 $M_p/M$ 与 $B_p(R)/X_R$ 的同样估计。后者由 (1) 趋于 $a_p$。上式同样适用于 $h_n/2\le h\le h_n$，可保持 $R$ 不动。

把该场强区间以乘法比至多 $1+1/n$ 的网格划分，共 $O(n)$ 个点。在每个网格点，$M_p/M$ 和 $B_p(R)/X_R$ 均为正不减函数之比，比值有一致界，分母的对数变化至多 $C(1+n)$，磁化一项只需 $M\gtrsim h$。故两比值之差的平方对温度的总变差至多 $C(1+n)$。像 (5) 后那样取门槛 $n^{-6}$，全部网格点的坏集由多项式个数的指数短区间覆盖，例外上极限集仍为零维。极限因此在全部这些网格点上一致。相邻网格点间，$M_p$ 不减且 $M$ 之比至多 $1+1/n$，故可以夹逼去掉网格。对温区可数穷竭即得正场断言。

## 仍缺的输入

要把 (1) 延伸到某个指定温度，足以在该温度对每一对相邻模板及任意 $q$ 证明 $\sum_j\sqrt{V_{2^j}}<\infty$。只用单端比值的收敛还不能确定两端同时改动后的系数。(4)–(5) 通过混合两种远端把这两件事同时控制，但仍允许零维温度集上出现异常。
