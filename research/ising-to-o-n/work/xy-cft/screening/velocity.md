# 仅用球外可见的共形速度不能提升

**S66，固定共形聚点上的阻碍，待复核。** 采用[南极测试](exterior.md)及[绝对链的一形式条件 (6)](../operator/dual.md#向加法方向延伸)。允许一形式的任意线性组合，只要灵敏度由它在十枚共形速度上的取值投到球外后的实矩控制，即不能同时做到延伸梯度读数、保球等变与横向和为零。关键是可用真磁窗从一形式独立读出每个速度方向。以下不要求提升的表示是球外点态的有限次导数。

## 条件和结论

$B$ 为单位球，$K=SO(3)$，$H=SO_0(3,1)$。取一枚实、内部反号为偶的三次标量初级 $Z$，范数一。用[球面积分](exterior.md#球外积分)
$$
        \mathcal J_a(F)=2\int_{S^2} p_a(n)\langle Z(n)F\rangle\,dS(n),
             \qquad p(n)=(1,n).
$$
$B_r$ 均以原点为心。固定 $0<r<R<1$，令 $\Pi_R$ 为预测到 $B_R$ 以外。用 $\mathcal X$ 表由三枚转动 $M_i$、三枚推进 $B_i$ 及四枚横向 $L_a$ 组成的基。采用
$$
      B_i=(P_i-K_i)/2,\qquad L_0=-D,\qquad L_i=B_i+K_i ,
$$
$K_i$ 是特殊共形方向。对内支光滑磁窗多项式 $F,G$ 及有限和 $A=\sum F\delta G$，写
$A(X)=\sum F\,X G$，和[运动一形式](exterior.md#一形式与横向余项)同义。

设 $\widehat{\mathcal J}_a$ 为实线性泛函，要求在所有严格支在 $B_r$ 内的这些输入上
$$
 \begin{aligned}
       \widehat{\mathcal J}_a(\delta F)&=\mathcal J_a(F),\\
       \widehat{\mathcal J}_a(\mathscr L_X A)
           &=\sum_b X_{ab}\widehat{\mathcal J}_b(A)
                                     &&(X\in\mathfrak h),\\
                     \sum_a\widehat{\mathcal J}_a(\mathscr L_{L_a} A)&=0 .
 \end{aligned}                                                       \tag{1}
$$
这里 $\mathfrak h$ 用标准四维矩阵，$B_i e_0=e_i,\ B_i e_j=\delta_{ij}e_0$，$\mathscr L$ 是运动的 Lie 导数。也可只要求内部反号偶部。则**不存在**固定 $C<\infty$ 及 $1<u<\infty$ 使
$$
           |\widehat{\mathcal J}_a(A)|
                    \le C\sum_{X\in\mathcal X}\|\Pi_R A(X)\|_u .     \tag{2}
$$
特别地，不能只拿十个速度值同 $B_R$ 外任意固定组 $L^{u'}$ 变量配对。若允许直接用 $\|A(X)\|_u$，以下还会给一组必须达到的二次量级。

## 分开十个速度方向

以下稠密性在取任何球外投影之前成立。设 $\ell\in\mathfrak g^*$，$F$ 是严格支在 $B_r$ 内的磁窗多项式。对任意有限阶 $u>1$，存在同样内支的一形式 $A_j$，使
$$
 \boxed{\quad
     A_j(X)\ \longrightarrow\ \ell(X)F,\qquad
     (\mathscr L_Y A_j)(X)\ \longrightarrow\,
          \ell(X)YF-\ell([Y,X])F
                    \quad\text{在 }L^u,\quad X,Y\in\mathcal X .
      \quad}                                                        \tag{3}
$$
$F$ 为内部反号偶时可保持该性质。

先只证第一个收敛。取开球 $U$ 闭包在 $B_r$ 内。用第一色的径向非负、积分为一的光滑磁窗 $f$，设
$$
       W_{y,t}=\Phi^1(t^{-3} f((\,\cdot-y)/t)),\qquad
       D_i^{y,t}=t^{1+\Delta}\partial_{y_i}W_{y,t}.
$$
由二点核，$E[D_i^{y,t} D_j^{y,t}]=c\,\delta_{ij}$，$c>0$。正性也可由 $W_{y,t}$ 在大平移后协方差趋零、故不可能在三方向的平移导数都为零看出。对任一共形速度 $\xi_X$，
$$
       t^{1+\Delta} X W_{y,t}
               =\sum_i \xi_X(y)_i D_i^{y,t}+O_{L^v}(t)
                      \qquad(1<v<\infty).
$$
确实在一次微分中去掉常速度后，把窗缩为单位尺度，剩下的速度系数与固定阶导数均有额外因子 $t$，场权项也有这一因子。各阶矩用磁窗的 Wick 上盖。取光滑向量权 $w$ 紧支于 $U$。用
$$
       \frac1c F\int\sum_i w_i(y)D_i^{y,t}\,
                             \delta(t^{1+\Delta}W_{y,t})\,dy         \tag{4}
$$
在 $X$ 上求值。去掉 $F$ 后，极限为常数 $\int w\cdot\xi_X$。事实上两点相距 $d$ 充分大于 $t$ 时，两处中心化的 $D_i D_j$ 协方差至多 $C(t/d)^{2\Delta}$，在两端各向外预测到半径 $d/3$ 用[首层传播](../multiplication/weak.md#固定带以上的预测)即可。其余点对用统一四阶矩，故积分方差趋零。更高矩的一致界和插值给任一固定阶收敛，再乘回 $F$。对固定 $t$，积分可由有限和在各所需矩下逼近。

这些 $\int w\cdot\xi_X$ 给出全部 $\ell$，因为在开集上为零的共形速度多项式必恒为零，且速度表示忠实。所有支撑可取在同一紧内区。为证第二个收敛，对所得一形式序列再以群上恒等附近的光滑质量一核卷积。用
$$
      (V_h A)(X)=U_h A(\operatorname{Ad}_{h^{-1}}X)
$$
及保测性可在卷积后取极限，而一次导数移到卷积核上只付固定代价。先固定核再取极限，最后使核趋于恒等，得到 (3)。每次固定读数和固定核的积分及其一次导数可同时由有限和逼近。这里没有要求 (4) 在不卷积时的生成元导数收敛。

## 横向和强制一个二次项

先只假设 (1) 和将 (2) 右边换为 $\sum_X C\|A(X)\|_u$ 的估计。由 (3) 第一式及连续性，存在唯一的 $\mathfrak g$ 值线性映射 $w_a$，使得
$$
    \ell(w_a(F))=\lim_j\widehat{\mathcal J}_a(A_j),\qquad
    \widehat{\mathcal J}_a(A)=\sum_{X\in\mathcal X}w_a(A(X))^X .
$$
上标 $X$ 表该方向的基系数。第二式把一般速度表拆成十个单独方向，用 (3) 第一式逼近再相加即得。若 (2) 成立则还有 $|w_a(F)|\le C'\|\Pi_R F\|_u$。把 (3) 的两项收敛同时代入 (1)，得到
$$
 \begin{aligned}
       w_a(XF)&=\sum_b X_{ab}w_b(F)+[X,w_a(F)] && (X\in\mathfrak h),\\
       0&=\sum_a\{w_a(L_a F)-[L_a,w_a(F)]\},\\
       \mathcal J_0(F)&=\sum_{X\in\mathcal X}w_0(XF)^X .
 \end{aligned}                                                       \tag{5}
$$

在这些等式中消去 $w_0(L_0 F)^{L_0}$，有
$$
      \boxed{\quad
           \mathcal J_0(F)=\sum_i\big\{
                w_0(K_i F)^{L_i}-w_i(K_i F)^{L_0}\big\}.
            \quad}                                                  \tag{6}
$$
具体地，第一行给
$$
 \begin{aligned}
     w_0(M_i F)^{M_i}&=0,\qquad w_0(B_i F)^{B_i}=w_i(F)^{B_i},\\
     w_0(B_i F)^{L_i}&=w_i(F)^{L_i}+w_0(F)^{L_0}
                                       =w_i(B_i F)^{L_0}.
 \end{aligned}
$$
第一行的括号沿自身的分量为零。还用
$[L_i,w_i(F)]^{L_0}=-w_i(F)^{B_i}$ 及
$[L_0,w_0(F)]^{L_0}=0$。从 (5) 第三行减去第二行的 $L_0$ 分量，用 $L_i=B_i+K_i$ 即得 (6)。这一步不要求 $F$ 本身转动不变。

## 高带试验

取一份固定的光滑磁窗多项式 $F$，支在单位开球内，在径向能量至三的整段投影恰为 $Z$。这由[有限带和真球代表](../oddgain/fixed.md#有限带在真球上的矩)给出，因内球磁窗多项式在径向空间稠密，有限维投影必满。也可只用逐枚窗互离的多项式，径向点词可由这种读数逼近。取内部反号平均不改投影。由[生成元移带 (1)](../stress/radial.md#截能生成元)，每份 $K_i F$ 在至二的整段投影为零，因为 $K_i Z=0$。取 $s>0$ 小，用 $U_s$ 表物理伸缩，则
$$
        \mathcal J_0(U_s F)=8\pi s^3+o(s^3),\qquad
                         K_i U_s F=s U_s K_i F .
$$
第一式用球外点态反演的一阶逼近，同[读根一形式](exterior.md#读根的一形式)的末步，只需在单位球面上用。第二式由 $[D,K_i]=-K_i$。于是 (6) 强制
$$
     \sum_i\left\{w_0(U_s K_i F)^{L_i}
                              -w_i(U_s K_i F)^{L_0}\right\}
                      =8\pi s^2+o(s^2).                             \tag{7}
$$
若 (2) 成立，[高带传播 (2)](../multiplication/weak.md#固定带以上的预测)及二以上的谱隙给某个 $\eta>0$ 使
$$
          |w_a(U_s K_i F)|\le C'\|\Pi_R U_s K_i F\|_u
                                            =O(s^{2+\eta}).
$$
这与 (7) 矛盾。该矛盾只用了固定测试 $F$ 的三份后续读数。若没有球外预测控制，却能从其它输入在这三份上得到 $o(s^2)$，同样排除这种提升。

这里的阻碍以 (1) 对全部内支一形式成立为前提。在一条特定四形式上应用[加法方向 (7)](../operator/dual.md#向加法方向延伸)只需有限个收缩测试。上述论证没有排除依赖这些特定输入的估计，也没有排除读取十个速度之外的扰动。
