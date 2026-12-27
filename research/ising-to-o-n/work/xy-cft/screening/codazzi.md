# 三维双曲空间中只测横向无迹的一次扭曲

**S59，有限距离估计，待复核。** 接[三次扭曲的约定](green.md#约定与输入)，$H=SO_0(3,1)$，$K=SO(3)$。在一次标准扭曲中将闭合问题降到双曲空间上的 Codazzi 方程。只需两个指定的横向分量具有严格高于 $e^{-t}$ 的矩阵元衰减。其余分量只用趋零。下文也给出球外单点的精确情形。

## 先解迹

写相对一形式为 $\theta_i=(t_i,q_{ij})$，首指标 $i$ 是推进方向，括号内是标准**向量**的时间和空间分量，生成元依[推进和转动](../sampling/twist.md#球外函数)。系数为真场函数，作用生成元也用 $B_i$ 表。给定一个 $K$ 不变的标量系数 $v$，置
$$
 \begin{aligned}
  f&=\operatorname{tr}q-\sum_iB_i t_i,\qquad
           g=f-(3-\sum_i B_i^2)v,\\
  b&=(v,t_j-B_jv),\\
  S_{ij}&=q_{ij}-B_i t_j+B_i B_j v-\delta_{ij}v.
 \end{aligned}                                                       \tag{1}
$$
$b$ 是相对零形式。由扭曲微分在第 $i$ 行是 $B_i$ 加标准矩阵作用，$\theta-db$ 恰为 $(0,S_{ij})$，$\operatorname{tr}S=g$。因而
$$
 \begin{aligned}
             S_{ji}-S_{ij}&=(d\theta)_{ij,0},\\
         B_i S_{jk}-B_j S_{ik}&=(d\theta)_{ij,k}.
 \end{aligned}                                                       \tag{2}
$$

对普通光滑系数可直接用[最高次 Green 核 (1)](green.md#解最高次)取 $v=R_3 f$ 使 $g=0$。后文的估计也允许 $v$ 仅为近似解。若 $\theta$ 有 $A_u$ 型的多项式上界，$v$ 和 $b$ 具[该页 (3)–(4)](green.md#径向截断的矩)中允许一次横向导数的界。这里 $A_u$ 指[小帽常数](boost.md#小帽代价)。

## 只看两项

给定一个能与下面所有变量配对的测试 $\psi$，写 $\lambda(F)=E[\psi F]$。允许一般线性泛函，只须出现的群轨道在配对后具有所用光滑性，导数和括号相容。对 $T\ge2$，设 $\epsilon$ 上盖所有 $r(h)\le T$ 时
$$
            \left|\lambda(U_h D_h g)\right|,\qquad
            \left|\lambda(U_h D_h d\theta)\right|
$$
的各分量，其中 $D_h$ 表固定基上的至多四阶 $\mathfrak h$ 导数。记
$$
 \begin{aligned}
    A_T&=\sup_{k\in K}\left(
       |\lambda(U_{k a_T}(q_{11}-q_{22}))|
           +|\lambda(U_{k a_T}(q_{12}+q_{21}))|\right),\\
    D_T&=\sup_{k\in K}\max_{1\le i,j\le2}
                   |\lambda(U_k B_i U_{a_T} b_j)|.
 \end{aligned}
$$
这里 $a_T$ 始终沿第三轴。则有绝对常数
$$
   \boxed{\qquad
      \max_{i,j}|\lambda(S_{ij})|\le
           C e^T A_T+C D_T+C e^{C T}\epsilon .
       \qquad}                                                     \tag{3}
$$

在前两项中只对 $A_T$ 要求比 $e^{-T}$ 更快。$D_T$ 可把一阶导数转给对偶测试。若命题对每个所需的固定测试都成立，取 $T$ 为 $N$ 的充分小倍数，$A_T\le C N^C e^{-(1+c)T},\,D_T\le C N^C e^{-cT}$，$\epsilon\le C e^{-cN}$ 即得到这些测试下的指数小量。

## 双曲空间上近似的 Codazzi 方程

用双曲面 $x_0^2-|x_{\rm sp}|^2=1$ 的正叶，$o=e_0$。在半径 $T$ 的球内置
$$
        Q_{h o}(h e_i,h e_j)=\lambda(U_h S_{ij}) .
$$
因 $K$ 等变性，此定义与标架选择无关。在标架随推进平行移动时，协变导数正是将 $B_i$ 施于 $S$ 再取配对，故 (2) 给出迹、反对称部分和 Codazzi 差
$\nabla_i Q_{jk}-\nabla_j Q_{ik}$ 及其至多四阶导数的 $C\epsilon$ 界。

以下给一个标量 $F$ 使
$$
         \operatorname{Hess} F-F\,g_{\mathbb H}=Q+O_{C^1}(e^{CT}\epsilon),
                  \qquad F(o)=0,\quad \nabla F(o)=0 .              \tag{4}
$$
将双曲面嵌入平直 Minkowski 空间。置 $A(X)=Q(X,\cdot)^\sharp$，视为取值在固定四维向量空间的普通一形式。环境导数公式为
$\partial_X Y=\nabla_X Y+g_{\mathbb H}(X,Y)x$。
因而 $dA$ 的切向项为 Codazzi 差，法向项为 $Q(Y,X)-Q(X,Y)$。
沿从 $o$ 发出的测地线积分 $A$ 得向量函数 $V$。普通径向同伦给
$\partial V=A+O_{C^2}(e^{CT}\epsilon)$。
例如用空间坐标 $x_{\rm sp}$，该球是一只半径 $\sinh T$ 的欧氏球，径向积分误差只含 $dA$，坐标变换和标架至多三个导数在此范围只损失 $e^{CT}$。取 $F(x)=\langle V(x),x\rangle$。因 $A(X)$ 与 $x$ 正交，得 $dF(X)=\langle V,X\rangle$ 加同阶误差。再微分一次正是 (4)，原点一阶为零也可由径向积分直接看出。

## 二阶球谐

取欧氏对称无迹单位矩阵 $Z$，$Y(n)=n^\top Z n$，$n\in S^2$。令
$$
         H(t)=\frac{\int_{S^2}F(\cosh t,\sinh t\, n)Y(n)\,dn}
                           {\int_{S^2}Y^2\,dn}.
$$
由 (4) 的迹和原点展开，
$$
 \begin{aligned}
  H''+2\coth t\,H'-(3+6/\sinh^2 t)H
                                      &=O(e^{CT}\epsilon\min(1,t)),\\
          H(t)&=\tfrac12 H''(0)t^2+O_F(t^3),\\
          H''(0)&=Q_o:Z+O(e^{CT}\epsilon).
 \end{aligned}                                                      \tag{5}
$$
首行在零端用右侧的一阶界及 $Y$ 的零均值。末行用
$\int(n^\top C n)Y/\int Y^2=C:Z$
对任意矩阵 $C$ 成立，这可直接由二球面的四阶矩验证。

正则齐次解取
$$
           H_0(t)=\frac{5}{2\sinh^3 t}\int_0^t\sinh^4 s\,ds .
$$
直接代入有 $H_0''(0)=1$，$H_0(t)\asymp e^t$ 于 $t\ge1$。把 (5) 首行乘以 $\sinh^2 t\, H_0(t)$，左边为
$(\sinh^2 t\, H_0^2 (H/H_0)')'$。从零积分两次，得到
$$
     |Q_o:Z|\le C e^{-T}|H(T)|+C e^{CT}\epsilon .                  \tag{6}
$$
零端可积，因为右端积分前为 $O(e^{CT}\epsilon\, t^5)$，积分后除以 $\sinh^2t\,H_0^2$ 仍有界。

只用 $Q$ 在半径 $T$ 上的横向无迹部分即可读 $H(T)$。事实上单位二球面上
$Y_2=\operatorname{Hess}_{S^2}Y+3Y g_{S^2}$ 无迹，$\operatorname{div}Y_2=-2\nabla Y$，故
$$
         \int_{S^2}\operatorname{Hess}_{S^2} F:Y_2=12\int_{S^2}FY .
$$
双曲 Hessian 按单位切向标架取横向分量时，除去纯迹项即为 $\sinh^{-2}T$ 乘普通二球面 Hessian 的无迹部分。与 (4) 合用，$|H(T)|$ 至多为
$$
        C e^{2T}\left[
             \sup_k\big\{|\lambda(U_{k a_T}(S_{11}-S_{22}))|
                    +|\lambda(U_{k a_T}(S_{12}+S_{21}))|\big\}
                        +e^{CT}\epsilon\right].
$$

最后对 $i=1,2$ 置 $N_i=[B_3,B_i]$。由推进括号，
$$
     U_{a_T}B_i=\frac1{\cosh T}B_i U_{a_T}
                             +\tanh T\,U_{a_T}N_i .
$$
$b_j$ 是按 $K$ 等变的向量，故当 $i,j\le2$ 时 $N_i b_j=\delta_{ij} b_3$。在 $S_{ij}=q_{ij}-B_i b_j-\delta_{ij}v$ 的横向无迹部分，这一项全消，剩下的导数项多得 $1/\cosh T$。代回 (6)，再由 (1)–(2) 控迹和反对称项即得 (3)。

若系数只取[球外标量函数](../sampling/twist.md#球外函数)，且 (2) 右侧和 $g$ 都为零，则 $S=0$ 无需无穷远界。事实上在双曲面的空间坐标 $y=x_{\rm sp}$ 上 $B_i=-\sqrt{1+|y|^2}\,\partial_i$。故 $S$ 对称且逐列为普通闭一形式，进而是欧氏 Hessian。迹为零使相应的势调和。由 $K$ 等变可将势按 $K$ 平均而不改 Hessian，所得光滑径向调和函数为常数。只做这一投影不能排除到最后一次仍有的常数，见[球外模的障碍](../sampling/twist.md#仅用球外插入的障碍)。

## 标量 Green 核传过两次横向导数

对[三次解 (2)](green.md#解最高次)中只含 $u_0=R_3 g_0$ 的部分，用[二次对称解 (3)](../sampling/scalar.md#二次右逆的这一部分)，其中 $w=R_3^2 g_0$。对那里的 $X$ 再取一次横向外微分，以 Lorentz 度量和取向将 $\Lambda^3\mathfrak m^*$ 认同为标准模，作为 (1) 的输入 $(t_i,q_{ij})$ 的一部分。此处只计算这一来源的矩阵元，不将它单独当成闭一形式。设 $g_0$ 及所需固定阶导数的[小帽常数](boost.md#小帽代价)为 $O(P)$。则对 $A_{u'}(\psi)$ 有限的测试，
$$
 \begin{aligned}
   |\lambda(U_h D_h q)|+|\lambda(U_h D_h t)|
                            &\le C P A_{u'}(\psi)e^{-r(h)},\\
                     A_T&\le C P A_{u'}(\psi)e^{-2\Delta T}.
 \end{aligned}                                                       \tag{7}
$$
确实，该二次解分成
$$
        X^0_{ia}=\tfrac12 (B_i L_a+B_a L_i)u_0
              +\delta_{ia}\left(L_0 u_0-\tfrac12\sum_j B_jL_j u_0\right)
$$
及由 $\operatorname{curl}_B(Lw)$ 作固定次保球微分得到的修正项。修正项再加一枚横向导数仍能用[旋度后的估计](green.md#横向两次的矩阵元)给 $e^{-2\Delta r(h)}$。
$X^0$ 对应的空间矩阵是 $-L_0 X^0$ 至多差一个取向号，其时间分量为 $\pm\sum_a L_a X^0_{ia}$。两者都在[两枚横向导数 (4)](green.md#横向两次的矩阵元)内，空间矩阵的所取两项还可用[横向无迹 (7)](green.md#无迹横向分量)。变换 $k$ 只旋转外测试的小帽常数。这证明 (7)。

若在 (1) 中相应地对这份输入的 $f$ 取 $v=R_3 f$，在矩阵元中仍有
$$
              |\lambda(U_h D_h v)|
                           \le C P A_{u'}(\psi)e^{-r(h)} .
$$
此处可先取全体有限截断，再把 $R_3$ 写成径向核。对远核使用 (7) 第一行，角积分直接在
$\cosh(T-r)+(1+n_3)\sinh T\sinh r$ 的倒数上计算，代价不超过 $C(1+\min(T,r))e^{-(T+r)}$，其中 $T=r(h)$。按 $O(e^{-r})$ 的径向密度求和得结论，近核只用 (7) 的固定阶导数。若 $\psi$ 的一阶保球导数也有该小帽界，把 (3) 的 $D_T$ 中那一阶导数转给 $\psi$，即有
$$
          D_T\le C P e^{-T}
                   \left(A_{u'}(\psi)+\sum_{Y} A_{u'}(Y\psi)\right),
$$
其中 $Y$ 跑遍保球代数的固定基。这只处理所述标量来源；(2) 的闭合误差要求在合并所有来源以后使用。
