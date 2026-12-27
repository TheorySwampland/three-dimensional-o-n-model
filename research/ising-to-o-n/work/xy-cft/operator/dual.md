# 保球标量测试的零化条件与绝对链

**伸缩不动场上的代数约化，待复核。** 接[保球分次](../rayleigh/cartan.md)、[标量端项](../rayleigh/endpoint.md#在原四形式上的取值)和[单点对偶](../screening/dual.md)。本页给出一枚标量测试在局部三形式的外微分上消失的充要条件。它在保球群上的转移只剩四个分量。将相对链换成绝对链以后，可以直接在真场加法方向展开。最后一项只在对偶关系对所有一形式成立时推出消失，梯度测试上的关系本身尚不足用。

## 两个方程

沿用[标准扭曲](../screening/green.md#约定与输入)的 $H=SO_0(3,1)$、$K=SO(3)$、推进 $B_i$、转动 $M_i$ 和标准四方向 $L_a$，其中 $0\le a\le3$。写 $U$ 为真场的保测作用。在[赤道平图](../rayleigh/endpoint.md#检测常数等于一枚赤道值)上 $V(z,s)$ 是 $\eta>0$ 侧的共同伸缩 $s$ 再加切向平移 $z$，$P=L_0+L_3$ 为法向平移。取实线性泛函 $\ell$ 作用在单位开球紧内支的光滑真场测试上，要求能在局部运动下换微分和紧群积分，且
$$
                \ell(V(z,s)F)=s^{-1}\ell(F).
$$
例如可用[双重零频 (3)](../screening/zero.md#正平方)的 $\ell(F)=Q(A,P^2 F)$，或[单点法向二阶 (3)](../screening/dual.md#两枚移位伸缩导数)的 $\ell=\lambda_{-1-\Delta,\varphi}$。前一种限于所需配对收敛的测试。可具体取光滑磁窗读数及其运动导数与紧支群卷积，必要时限于内部反号偶部。先在绕第三轴的转动上平均 $\ell$，这保持上述律，不改它对 $K$ 标量的值。

定义四个泛函
$$
       \mathcal J_0(F)=\int_K\ell(U_k F)\,dk,\qquad
                         \mathcal J_i(F)=\mathcal J_0(B_i F).
$$
对相对 $K$ 的四形式 $\gamma$ 仍取
$$
   f_0=-\gamma(B_1,B_2,B_3,L_0),\qquad
   f_i=\gamma(B_1,B_2,B_3,L_i),\qquad g=f_0-\sum_i B_i f_i .
$$
那么 $\ell(g(d\beta))=0$ 对所有同类的相对三形式 $\beta$ 成立，当且仅当
$$
 \boxed{\quad
  \mathcal J_0(B_i B_j F)=\delta_{ij}\mathcal J_0(F),\qquad
                  \sum_{a=0}^3\mathcal J_a(L_a F)=0
                   \quad\text{对所有 }F .
       \quad}                                                       \tag{1}
$$

确实只有 $\beta_{2,1}$ 与 $\beta_{3,0}$ 会给 $g$。把前者两枚推进依体积元对偶为指标 $i$，横向指标按 Lorentz 度量转成向量，得 $b_{ia}$。按[推进外微分 (2)](../screening/green.md#解最高次)，
$$
        f_0=\sum_i(B_i b_{i0}+b_{ii}),\qquad
                  f_j=\sum_i B_i b_{ij}+b_{j0}.
$$
于是 $g=\sum_i b_{ii}-\sum_{ij} B_j B_i b_{ij}$。对 $\beta_{3,0}$ 取在三枚推进上的值为 $b$，则由[准确项 (1)](period.md#准确项)有 $g=L_0 b+\sum_i B_i L_i b$。这两个收缩公式都与 $K$ 等变，故可先取任意原始张量再对全体输入和系数同时平均。对输出取 $\ell$ 就等于对未平均的公式取 $\mathcal J_0$。把原始张量限在单个分量即得 (1)，反向也成立。

## 四个分量

式 (1) 的第一条等价于
$$
           \mathcal J(U_h F)=h\,\mathcal J(F),\qquad h\in H,          \tag{2}
$$
列向量取标准表示。推进导数正是第一条和定义。转动导数由 $\mathcal J_0$ 不变和
$[M_i,B_j]=\sum_k\epsilon_{ijk}B_k$ 得到。沿各条一参数群解常系数方程即得 (2)。

对绕第三轴平均后的 $\ell$ 还能反推
$$
             \boxed{\quad \ell(F)=\mathcal J_0(F)-\mathcal J_3(F).
                     \quad}                                         \tag{3}
$$
为证，取 $n=k^{-1}e_3\in S^2$，$\ell_n(F)=\ell(U_k F)$ 与所取 $k$ 无关。把 $S^2$ 视为边界，$e_3$ 是平图无穷远。分解 $k h=V(z,s)k'$，先令 $V$ 将基点送到 $kh$ 所得的点即可。于是 $n'=k'^{-1}e_3=h^{-1}n$，$s$ 是 $h^{-1}$ 在 $n$ 处的球面长度倍率，因 $V(z,s)^{-1}$ 在无穷远的倍率为 $s$。在边界上由光线 $(1,n')$ 得
$$
          s=h_{00}+\sum_i h_{0i} n'_i,\qquad dn'=s^2\,dn .
$$
写 $c=h_{00}$、$v_i=h_{0i}$，则 $c^2-|v|^2=1$。由 (2) 的首分量，用球面概率积分，
$$
         c\mathcal J_0(F)+\sum_i v_i\mathcal J_i(F)
          =\mathcal J_0(U_h F)
          =\int_{S^2}(c+v\cdot n')^{-3}\ell_{n'}(F)\,dn'.
$$
右边若用 $\mathcal J_0(F)-\sum_i n'_i\mathcal J_i(F)$ 代替 $\ell_{n'}(F)$ 仍给相同答案。事实上对 $c>|v|$ 先算 $\int(c+v\cdot n')^{-2}dn'=(c^2-|v|^2)^{-1}$，作一阶导数再限到单位双曲面。两者之差与所有球面多项式正交，因为提取 $c^{-3}$ 后可对 $v/c$ 在零点作各阶导数。由连续性处处相同，取 $n'=e_3$ 得 (3)。

## 三维绝对链

定义
$$
  S=B_1\wedge B_2\wedge B_3-
       \sum_{(i,j,k)\ {\rm 循环}} B_i\wedge M_j\wedge M_k,\qquad
   \mathcal C(A)=-\sum_{a=0}^3\mathcal J_a\big(A(S,L_a)\big).
$$
此时 $A$ 允许有转动输入。若 (1) 成立，则
$$
 \boxed{\qquad
   \mathcal C(d\beta)=0,\qquad
   \mathcal C(\kappa\wedge\theta)=0,\qquad
           \mathcal C(\gamma)=\ell(g(\gamma)).
       \qquad}                                                      \tag{4}
$$
第一式不要求 $\beta$ 相对，第二式的 $\kappa$ 是全群的 Killing 三形式，第三式对相对四形式 $\gamma$ 使用。

先以平凡系数计算边界，取 $\partial(X\wedge Y)=-[X,Y]$。由[推进与转动的括号](../sampling/twist.md#球外函数)，第一份三重外积的边界是 $\sum_i M_i\wedge B_i$，而
$$
       \partial(B_i\wedge M_j\wedge M_k)
           =M_j\wedge B_j+M_k\wedge B_k-M_i\wedge B_i
$$
于循环排列成立，故 $\partial S=0$。展开 $\mathcal C(d\beta)$。两枚 $S$ 内的输入相括给零，$L_a$ 的微分项由 (1) 第二式为零。对 $S$ 内一枚 $X$，若 $[X,L_a]=\sum_b X_{ba}L_b$，其微分项和与末枚输入的括号项在同一符号下给
$$
       \sum_a \mathcal J_a(XF_a)
                      -\sum_{a,b}X_{ba}\mathcal J_a(F_b)=0
$$
由 (2)，这里 $F_a$ 是 $\beta$ 在余下输入及 $L_a$ 上的值。

Killing 三形式在三枚推进或一枚推进两枚转动上都为零，有一枚横向和两枚保球输入时也为零。故得第二式。第三式中 $S$ 的含转动项不贡献，用 $\mathcal J_i$ 的定义即可。特别对[去旋转分量的分解](../rayleigh/cartan.md#相对四形式)，可直接在原四形式上取 $\mathcal C$，只需把该页的近闭误差也按这些泛函控制住。

## 向加法方向延伸

设 $A$ 来自真磁场上的普通四形式 $\widetilde A$，如[有限表的乘积公式](mantle.md#局部三形式与换壳)。记 $d_\Phi$ 为加法外微分。使用运动在真场上的速度 $\widehat X$，使 $XF=d_\Phi F(\widehat X)$，这时 $[\widehat X,\widehat Y]=\widehat{[X,Y]}$。记 $\mathscr L_X$ 为该速度在普通一形式上的 Lie 导数，亦即运动拉回的导数。对任一 $k$ 形式 $T$ 置
$$
       T^\flat(X_1,\ldots,X_{k-1})(v)
                    = T(v,\widehat X_1,\ldots,\widehat X_{k-1}) .
$$
则有一形式值的恒等式
$$
             d_\Phi A=(d_\Phi\widetilde A)^\flat+
                          d_{\mathfrak g,\mathscr L}\widetilde A^\flat .
                                                                    \tag{5}
$$
左边是固定各运动输入后对标量系数作加法微分。确实在外微分中把常加法方向 $v$ 排第一，它和运动速度的括号项恰并入
$\mathscr L_X a(v)=\widehat X(a(v))-a([\widehat X,v])$。其余两项分别是首项微分及运动间括号。这一计算只需有限磁窗及普通乘积法则，速度含分布时先同光滑窗配对。

若 $\mathcal J_a$ 有一形式上的线性泛函 $\widehat{\mathcal J}_a$ 满足
$$
 \begin{aligned}
       \widehat{\mathcal J}_a(d_\Phi F)&=\mathcal J_a(F),\\
       \widehat{\mathcal J}_a(\mathscr L_X u)
                &=\sum_b X_{ab}\widehat{\mathcal J}_b(u)
                                      &&(X\in\mathfrak h),\\
                   \sum_a \widehat{\mathcal J}_a(\mathscr L_{L_a}u)&=0 ,
 \end{aligned}                                                       \tag{6}
$$
那么
$$
       \boxed{\qquad
           \mathcal C(A)=-\sum_a \widehat{\mathcal J}_a
                          ((d_\Phi\widetilde A)^\flat(S,L_a)).
        \qquad}                                                      \tag{7}
$$
证明把 (4) 第一式逐字用于一形式系数的模，(5) 的最后一项于是消去。实际只需在 $\widetilde A^\flat$ 所用有限个系数上检验 (6) 后两条。若这两条各有误差，(7) 的误差由这些测试的误差绝对值之和乘固定常数控制。

这一步区分两个要求。对一枚标量测试的梯度用 (1)，并不自动对一般一形式成立 (6)。即使能对所有普通实矩下的加法测试完成提升，闭包中的三形式也未必有[切断法向平移](../screening/point.md#切断法向平移)需要的空间导数上界。本页没有据此断言漂移消失。
