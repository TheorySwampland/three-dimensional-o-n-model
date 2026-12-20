# 任意维球面转移的半层对数与局部竖向移位

取有限最大度至多四的正方格子图 $\Lambda$ 作横层。各点自旋为 $S^{N-1}$ 上的单位向量，$2\le N<\infty$，先验取均匀概率。以 $v>0$ 记竖向强度，$C$ 为单点核 $\exp(v x\cdot y)$ 的张量积。层内势和两个切面为
$$
 B=\sum_{e=ij}J_e V_e,\qquad V_e=x_i\cdot x_j,\qquad
 T=e^{B/2}Ce^{B/2},\qquad G=C^{1/2}e^B C^{1/2},\qquad K=-\log G .
$$
允许 $|J_e|\le b$。$T$ 和 $G$ 单射，未经首值归一。以下为研究推导，尚待复核。

## 算子范数的结论

令 $\nu=N/2-1$，$\lambda_l=\Gamma(N/2)(2/v)^\nu I_{\nu+l}(v)$，$l\ge0$，并置
$$
  k_l=\log(\lambda_{l+1}/\lambda_l),\qquad
  L_2=\left(\frac{4k_0^2}{N-1}
                      +2\sum_{l\ge0}|k_{l+1}-k_l|^2\right)^{1/2},
  \qquad L_*=\tfrac\pi2 L_2 .
$$
$L_*<\infty$。若
$$
                         b L_*<\log(3/2),                            \tag{1}
$$
则对所有横键 $e$，$\Gamma_B(V_e)=-\partial_{J_e}K$ 是范数至多一的有界算子，同时有
$$
 \boxed{\quad
 \big\|\Gamma_B(V_e)-\Gamma_{B|_{\Lambda'}}(V_e)\otimes I\big\|
                       \le C_{N,v,b} e^{-\mu r}
 \quad}                                                             \tag{2}
$$
只要 $\Lambda'\subset\Lambda$ 包含距 $e$ 至多 $r$ 的全部点。这里 $\mu>0$ 与横层大小无关。因而
$$
 K=-\log C-\sum_e J_e\int_0^1\Gamma_{tB}(V_e)\,dt                     \tag{3}
$$
的每一横键项都有一致的指数局部逼近。第一项为非有界的各点动能之和，不需要在 (2) 中截掉原模型的高球谐。特别地，固定任意 $N$ 后，各向同性 $v=b$ 的充分小正参数满足 (1)。尚未把 (1) 覆盖到各向同性临界点。

这里沿用[半层变分](../ward/flux/dual.md)以及[圆周转子的两个切面](../ising-iii/plateau/rotor.md)。圆周上可用一阶谐波作酉移位。一般球面上单个坐标乘子不酉，以下用一个有限 Clifford 空间把所有坐标合成一次酉共轭，并使竖向变分沿一个与该竖向转移对易的算子进行。

## 单点放大

取有限维自伴矩阵 $\gamma_1,\ldots,\gamma_N$，满足
$\gamma_i\gamma_j+\gamma_j\gamma_i=2\delta_{ij}I$。例如可在复外代数上用第 $i$ 个基向量的外乘加其伴随。整个横层只另加**同一个**有限维空间。对一颗球面自旋 $x$，记
$$
 P=\sum_a x_a\gamma_a,\qquad
 D=\sum_{a<b}\gamma_a\gamma_b(x_a\partial_b-x_b\partial_a)
                           -c,\qquad c=(N-1)/2 .
$$
$P=P^*=P^{-1}$。$D$ 在有限球谐和上对称，因为每个转动向量场与相应 Clifford 矩阵均反自伴且对易。记 $\mathcal D= \sum_a\gamma_a\partial_a$，$X=\sum_a x_a\gamma_a$，$E=\sum_a x_a\partial_a$，暂在欧氏空间多项式上计算。则
$$
    D+c=X\mathcal D-E,\qquad
    \mathcal D\,X+X\mathcal D=N+2E,\qquad
    (\mathcal D)^2=\Delta .
$$
每个 $l$ 次齐次调和多项式 $f$ 可唯一写为 $f=g+Xh$，其中 $\mathcal D\,g=\mathcal D\,h=0$，$g,h$ 次数分别为 $l,l-1$。对 $l\ge1$ 取 $h=\mathcal D\,f/(N+2l-2)$ 即可，$l=0$ 时只留 $g$。限制到球面后，对每个这样的 $l$ 次 $g$，在 $g,Pg$ 两个空间上有
$$
 \begin{array}{c|cc}
          &g&Pg\\ \hline
 D        &-l-c&l+c\\
 C_x      &\lambda_l&\lambda_{l+1}
 \end{array}
$$
这里 $C_x$ 是单点核。表中 $Pg$ 是 $l+1$ 次球谐，因为 $\Delta(Xg)=2\mathcal D\,g=0$。上述分解与球谐完备性也给出 $D$ 的自伴闭包，后文用同一符号表示。核本征值可直接由球面矩验证。将指数展开，对 $l$ 次调和张量的 $l$ 个指标全部跨接到指数的指标，其余 $2j$ 个指标内部配对，得到
$$
    \lambda_l=\sum_{j\ge0}
       \frac{\Gamma(N/2)(v/2)^{l+2j}}{j!\,\Gamma(N/2+l+j)} .
$$

因而 $PD=-DP$，且
$$
            P(\log C_x)P-\log C_x=k(D),\qquad
      k(-l-c)=k_l,\quad k(l+c)=-k_l .                               \tag{4}
$$
将 $k$ 在两个最内谱点之间按间距一的格子线性补齐。全格差分的 $\ell^2$ 范数正是 $L_2$。确实，写
$$
 \log\lambda_l=l\log(v/2)+\log\Gamma(N/2)-\log\Gamma(N/2+l)+d_l,
 \qquad 0\le d_l\le (v^2/4)/(N/2+l).
$$
余项界用单点级数逐项比较指数函数即可。由此 $k_l=O_{v,N}(\log(2+l))$，$k_{l+1}-k_l=O_{v,N}(1/(1+l))$。当 $v\le1$ 时后一常数可与 $v$ 无关，故 $L_*=O_N(1+|\log v|)$。

## 一个离散的交换子估计

若 $D+c$ 的谱在整数上，$k$ 的一步差分 $\delta_n=k(n+1-c)-k(n-c)$ 平方可和，$U$ 有界且 $[D,U]$ 有界，则
$$
                   \|[k(D),U]\|\le \tfrac\pi2\|\delta\|_2
                                             \|[D,U]\|.             \tag{5}
$$
先看有限谱向量的配对。取 $F(\theta)=\sum_n\delta_n e^{-\mathrm i n\theta}$，有
$$
 [k(D),U]=\int_{-\pi}^{\pi}
      F(\theta)\frac{[e^{\mathrm i\theta(D+c)},U]}
                      {e^{\mathrm i\theta}-1}\frac{d\theta}{2\pi}.
$$
逐谱点这是有限等比和。分子由积分导数至多 $|\theta|\|[D,U]\|$，用 $|\theta|/|e^{\mathrm i\theta}-1|\le\pi/2$ 与 Parseval 即得 (5)。后文先对有界 $k$ 应用，不需要把右侧理解成两个非有界乘积各自的延拓。

## 两个切面上的微分

先将每个单点 $\log C_x$ 的高次本征值截成有界序列，仍保持上表中的相邻移位关系。此时两个转移有有界逆。记
$$
       e^{B/2} C^{1/2}=T^{1/2}Q,\quad
       \mathcal R=e^s\operatorname{Ad}_T,\quad
       M_s=(1-\mathcal R)(1+\mathcal R)^{-1},\quad
       N_s=\operatorname{sech}\!\left((s+\operatorname{ad}\log T)/2\right).
$$
$s\in\mathbb R$，$\operatorname{Ad}_A(F)=AFA^{-1}$，$\operatorname{ad}A(F)=[A,F]$。将单个横键 $W=V_e$ 固定，置
$$
        Y=M_s(W),\qquad U=Q^* N_s(W)Q .
$$
$N_s(F)=\int \operatorname{sech}(\pi t)e^{\mathrm i st}
 T^{\mathrm i t}F T^{-\mathrm i t}dt$ 在算子范数下是收缩。由有界正逆，$(1+\mathcal R)^{-1}$ 存在，例如解 $e^s T X+X T=F T$ 可用两个指数半群积分。还可用
$$
          U=e^{s/2}\operatorname{Ad}_{C^{1/2}e^{B/2}}(W+Y).          \tag{6}
$$
这些关系见[同一背景的切面变换](../ising-iii/plateau/flow.md#同时使用两个切面)，有界可逆的无限维情形可由谱阶梯函数在范数下逼近。

对实乘子 $A$，横向 $B\mapsto B+tA$ 时有
$$
                  \partial_t U|_0=\tfrac12 Q^*N_s([A,Y])Q .          \tag{7}
$$
对有界自伴 $F$ 与当前竖向 $C$ 对易，竖向 $C\mapsto C e^{tF}$ 时有
$$
                  \partial_t Y|_0=-\tfrac12 N_s(Q[F,U]Q^*) .         \tag{8}
$$
这两式只用了 $[A,W]=[A,B]=0$ 及 $[F,C]=0$，证明见[竖向与横向变分](../ising-iii/plateau/rotor.md)。特别 (7) 允许矩阵值的 $A$ 与 $W,B$ 对易。对选定点 $i$，若 $D_i$ 与当前竖向 $C$ 对易，则还有
$$
 [D_i,U]
   =Q^*N_s\!\left([D_i,W]+\tfrac12 [[D_i,B],Y]\right)Q .            \tag{9}
$$
这里 $B,W$ 都是标量乘子，故其与 $D_i$ 的交换子是有界矩阵乘子，且与两个原乘子对易。具体地，用 $e^{itD_i}$ 同时共轭各因子，竖向因子不变，在 $t=0$ 作强导数并除以 $\mathrm i$。对 $B,W$，强导数由有界交换子的积分式得到。其余因子可用 (6) 及 Sylvester 逆的差公式，或在 $(1+\mathcal R)Y=(1-\mathcal R)W$ 中取差商。共轭后 $(1+\mathcal R)^{-1}$ 局部一致有界，作用到强收敛且范数有界的差商上时，两个指数半群有共同可积界。$W$ 自身变化给 $Q^* N_s([D_i,W])Q$，$B$ 变化正是 (7)。这也证明了 $[D_i,U]$ 的型有界。下文使用的竖向变形仅在选定点 $i$ 进行，不要求它同时与别的 $D_j$ 对易。

## 在单点转动竖向谱

回到截断后的标量竖向核，按 (4) 记对应的差分常数为 $L$，即 (5) 的 $\tfrac\pi2\|\delta\|_2$。同一辅助空间上写 $P_i=\sum_a x_i^a\gamma_a$，$a_i=\|[P_i,Y]\|$。在点 $i$ 沿
$$
             C(t)= C e^{t k(D_i)},\qquad 0\le t\le1
$$
变形，记 $Y(t),U(t)$。由 (4)，$C(1)=P_iCP_i$，且 $P_i C(t)P_i=C(1-t)$。由于 $P_i$ 与标量 $W,B$ 对易，
$$
       Y(1)=P_iY(0)P_i,\qquad
       r(t):=\|[D_i,U(t)]\|=r(1-t).
$$
这条路径中 $Y(t)$ 通常不再是辅助空间上的标量，以下只在 $t=0$ 同时用到不同点的 $a_j$。

置 $d_i=\sum_{j\sim i}|J_{ij}|$。由 (5)、(8)、(9)，
$$
 \begin{aligned}
 \|Y'(t)\|&\le\tfrac L2 r(t),\\
 r(t)&\le \mathbf1_{\{i\in e\}}+
    \tfrac12\sum_{j\sim i}|J_{ij}|(a_i+a_j)
                       +d_i\|Y(t)-Y(0)\|.
 \end{aligned}                                                       \tag{10}
$$
确实对每个 $j$ 有
$$
 V_{ij}=\tfrac12(P_iP_j+P_jP_i),\qquad
 [D_i,V_{ij}]=\tfrac12(P_iP_j-P_jP_i).
$$
后者的范数至多一，它与 $Y(0)$ 的交换子至多 $a_i+a_j$。对 $Y(t)-Y(0)$ 只用 $\|[D_i,B]\|\le d_i$。这避免了把不同点不对易的辅助矩阵当成独立张量因子。

在 $0\le t\le1/2$ 用 Gronwall，再用 $r(t)=r(1-t)$ 及 $a_i=\|Y(1)-Y(0)\|$ 得
$$
 a_i\le \frac{2(e^{d_iL/4}-1)}{d_i}
           \left[\mathbf1_{\{i\in e\}}
                     +\tfrac12\sum_{j\sim i}|J_{ij}|(a_i+a_j)\right].
                                                                    \tag{11}
$$
$d_i=0$ 时前因子取 $L/2$。右边含全部 $a$ 的部分至多
$2(e^{bL}-1)\max_{j=i\text{ 或 }j\sim i}a_j$。在该系数小于一时，先取全层最大值得统一上界，再以距 $e$ 至少 $r$ 的最大值递推，得到指数尾。这个证明不要求对所有带 Clifford 的背景再次使用 (11)。

由 (7)，对于任一横键 $f=ij$，
$$
                      \|\partial_{J_f}U\|\le(a_i+a_j)/2 .
$$
同时[半层变分](../ward/flux/dual.md)及谱卷积给
$$
 \Gamma_B(W)=\tfrac14\int_{\mathbb R}\operatorname{sech}(s/2)U_s\,ds .
$$
这里 $U_s$ 记前述 $U$ 对谱参数的依赖。这个积分式由两个双曲正割的卷积直接得到，见[圆周转子式 (12)](../ising-iii/plateau/rotor.md#对数变分与极限)。由于指数尾一致于 $s$，故 $\partial_{J_f}\Gamma_B(V_e)$ 在有限截断下有同样的尾界。逐条将 $\Lambda'$ 与其余部分之间的横键置零，费用为指数尾乘各距离的边数，后者是多项式增长。断开后 $G$ 张量分解，横键对数变分就在单个分支上计算。这证明截断版 (2)。

## 去掉截断

在 $l\le m$ 保留 $\log\lambda_l$，从第 $m$ 步开始把相邻斜率由 $k_{m-1}$ 在 $m$ 步中线性降到零，以后取零斜率。由前述级数，$m$ 充分大时 $k_{m-1}<0$，改动后的本征值都不超过 $\lambda_m$。斜率差平方和的新尾至多 $C\log^2(m)/m$，原尾也趋零，故 $L\to L_*$，(1) 下收缩常数可以一致取为小于一。

固定有限横层后 $C_m\to C$、$G_m\to G$ 依算子范数。由[半层变分 (3)](../ward/flux/dual.md#保幺映射与有限改变)，$\Gamma_{B,m}(W)\to\Gamma_B(W)$ 强收敛。具体地，令 $X_m=e^{B/2}C_m^{1/2}$，则 $\xi\mapsto [r\mapsto X_m(G_m+rI)^{-1}\xi]$ 是到 $L^2(dr)$ 向量空间的等距嵌入。它在紧正区间上按算子范数收敛，故全域先弱收敛再由等距性强收敛。伴随先在紧支函数上强收敛，再按一致有界性得到一般情形。把乘 $W$ 的算子夹在嵌入和伴随之间即得上述极限。于是 (2) 成立。式 (3) 及范数至多一来自同一保幺变分，无需对非有界对数直接取范数极限。
