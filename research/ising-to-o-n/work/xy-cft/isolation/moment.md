# 三阶平移形式的原初投影和整格平均

**条件引理，研究推导待复核。** 接[平移锥公式 (2)](cone.md#三个欧氏顶点)。对其中的平坦整格内区，只需一至三阶的局部形式。先证明三种一次位置矩的原初投影都由形式的相容误差控制，再用[极矢量接触项](vector.md)估计整个平移锥。此处不处理反演格上各窗宽度不同的区域。

## 相容条件

取[等距磁窗](cartan.md#记号和定量式)，格号 $h_i\in\mathbb Z^3$，$u_i=O h_i$。写 $Y_i=X_i+\xi_i$，不作路径改变的独立噪声可随时先积去。参数为根的位置 $x$、窗宽 $r$ 及 $O\in O(3)$。用 $P_a$ 表单位方向的根平移微分，$P_v$ 表向量 $v$ 的平移微分，$D$ 表 $r\partial_r$，$D_B$ 表 $O\mapsto e^{tB}O$ 的微分，$B$ 为反对称矩阵。以下张量在 $x=0,r=1$ 求值。

设 $\gamma_I$ 是局部的 $k$ 形式，$1\le k=|I|\le3$，按格号交错，允许形如
$$
             \gamma_I=\sum_{a_1,\ldots,a_k}
                   g_{I;a_1\ldots a_k}(Y)\,
                   dY_{i_1}^{a_1}\wedge\cdots\wedge dY_{i_k}^{a_k}.
$$
系数不显含路径参数，取同一格平移规则。要求 $\gamma_I$ 内部不变，$\operatorname{diam} I>M$ 时为零，所用表均在组的 $C M$ 邻域内。普通矩及可微性只需允许下文的积分微分和换根。记
$$
             E_I=d\gamma_I-\sum_j\gamma_{jI},\qquad |I|=1,2 .
$$
这只在局部规则上计算。无截断的[整表形式](../exit/stokes.md#分块外微分)有 $E_I=0$。对能量 $\lambda\le4$ 的任意单位原初态 $Z$，用[不随中心改变的读数](cartan.md#记号和定量式) $[\,\cdot\,]_Z$，即平移导数的投影为零，归一伸缩按 $r^\lambda$ 变化。以 $e$ 为下列量对 $Z$、坐标及 $\|B\|\le1$ 的共同上界，
$$
    \sum_{k=1}^2\sum_{\substack{|I|=k\\ h_{i_1}=0}}
          M^{k-1}\int
            |[E_I(D',P_{a_1},\ldots,P_{a_k})]_Z|\,dO ,
                                                                    \tag{1}
$$
其中 $D'=D_B$ 或 $D$，$k=2$ 只取 $D_B$。噪声先积分。下文只要求内部不变的 $Z$，其正能量严格大于一。

## 换根

定义张量，省略写出的坐标仍不取和，
$$
   T_k^{b_2\ldots b_k}{}_{a_1\ldots a_k}
      =\sum_{h_{i_1}=0,i_2,\ldots,i_k}
          \int \prod_{\nu=2}^k(u_{i_\nu})_{b_\nu}
              [\gamma_I(P_{a_1},\ldots,P_{a_k})]_Z\,dO .
$$
则对 $k=1,2,3$ 都有
$$
                                  |T_k|\le C e.                     \tag{2}
$$
常数只依赖基场。若 $Z$ 是真空，对最后所需的极矢量收缩还可直接用正交对称性。

先取 $k=1$。对 $D'=D_B$ 或 $D$，有
$$
 \begin{aligned}
    L(D')&=\sum_j\int[\gamma_{j0}(D',P_a)]_Z\,dO\\
      &=\begin{cases}
             0,&D'=D_B,\\
             (\lambda-1)T_1{}_a,&D'=D
          \end{cases}
           +O(e).
 \end{aligned}
$$
这是 $\gamma_0$ 的外微分公式，因两生成元与根平移对易，平移导数投影为零。转动由 Haar 平均消失。伸缩时一枚 $P_a$ 在宽 $r$ 时另付 $r^{-1}$。交换两个格号并将新根移到零，若 $D'$ 是转动，绕 $u_j$ 的转动比绕原点少 $P_{B u_j}$，若是伸缩则少 $P_{u_j}$。于是
$$
           2L(D')=-\sum_{c,d} A_{cd}\,T_2^d{}_{ca},
                 \qquad A=B\text{ 或 }\mathrm{Id}.
$$
先取任意反对称 $B$，可知 $T_2^d{}_{ca}$ 在 $d,c$ 对称至 $O(e)$，在 $c,a$ 严格反对称。两种相邻交换交替作六次，回到原排列且变号，遂有 $T_2=O(e)$。再取 $A=\mathrm{Id}$，得 $T_1=O(e)$，此处只用内部不变谱与一有正距。

再对 $T_2$ 作同一转动计算。设
$$
       L_b=\sum_{j,l}\int (u_l)_b
                    [\gamma_{j0l}(D_B,P_a,P_f)]_Z\,dO .
$$
由外微分及 Haar 不变性，
$$
                    L_b=-\sum_c B_{bc}T_2^c{}_{af}+O(e)=O(e).
$$
将 $j,l$ 交换，可把 $(u_l)_b$ 换成 $(u_l-u_j)_b/2$。然后在三个格号上作循环平均，每次把新根移到零。回到同一组空间坐标时，把绕 $u_j,u_l$ 的转动写成 $D_B-P_{B u_j},D_B-P_{B u_l}$，绕原点的三项系数和为零。余下的是
$$
 \begin{aligned}
   6L_b
     &=\sum_{j,l}\int
       [\gamma_{j0l}((u_l)_bP_{B u_j}-(u_j)_bP_{B u_l},P_a,P_f)]_Z\,dO\\
     &=-2\sum_{c,d} B_{cd} T_3^{db}{}_{caf}.
 \end{aligned}
$$
所以 $T_3^{db}{}_{caf}$ 在 $d,c$ 对称至 $O(e)$，在 $c,a$ 严格反对称，仍有 (2)。上述换根只用归一格平移和相容条件，不在重排后的局部盒上套用未经证明的梯度近似。

## 平移锥内区

以 $P_{u_{i_\nu}}$ 填入 $\gamma_I$ 的第二至第 $k$ 槽，第一槽为 $P_a$，定义
$$
          J_{k,a}=\sum_{h_{i_1}=0,i_2,\ldots,i_k}\int
             \gamma_I(P_a,P_{u_{i_2}},\ldots,P_{u_{i_k}})\,dO .
$$
先积分独立噪声。$J_k$ 是极矢量，支于半径 $C_0 M$ 的球。若每个 $\gamma_I$ 在固定单位方向上的各分量普通 $p$ 阶范数至多 $D_0$，$p>2$，则 $\|J_k\|_p\le C M^{4(k-1)}D_0$。其中 $3(k-1)$ 个幂来自格号，另 $k-1$ 个来自速度。由 (2)，缩回单位球后
$$
              \|\pi_{\rm pr}[\mathscr D_{1/(C_0 M)}J_k]\|_{\rm rad}
                     \le C e .
$$
这里只用有限个原初投影，且缩回时各能量的系数乘 $(C_0M)^{-\lambda}$。

在宽 $\epsilon$ 的平坦网格，取顶点 $v_i=x_i=\epsilon O(h_i+w)$，格移 $w$ 均匀。对上述局部规则平移到全格的各组，在[平移锥](cone.md#三个欧氏顶点)上与 $R_F$ 先配对，再作格移与转向平均，记结果为 $\overline B_k$，含因子 $1/k!$。则
$$
 \boxed{\begin{aligned}
     \overline B_k
       &=\frac{\epsilon^{-4}}{k!(k-1)!}
                \int_0^\infty\frac{u^{k-1}}{(1+u)^4}du
             \int y_a\langle J_{k,a;\epsilon,y} R_F\rangle\,dy ,\\
     |\overline B_k|
       &\le C_{\vartheta,p}m^B\omega^{1-\vartheta}
                 \left(D_0 M^{4k+\eta}\epsilon^\eta
                                          +\epsilon^{-4}e\right).
 \end{aligned}}                                                     \tag{3}
$$
取 $C_0 M\epsilon\le1$。具体地，令首格为 $x$，其余中心写成 $x+\epsilon u_{i_\nu}$。平移锥用 $a=u(x+\epsilon h)$，$u\ge0$，$h=\sum_{\nu\ge2}t_\nu u_{i_\nu}$，$t$ 在标准单纯形。像的首格为 $y=(1+u)x+u\epsilon h$。$k-1$ 个切向速度是 $u\epsilon u_{i_\nu}$，沿 $u$ 的速度是 $(y+\epsilon h)/(1+u)$，其中 $h$ 部分在交错积中为零。每枚物理速度付 $\epsilon^{-1}$，格移和整格求和给 $\epsilon^{-3}dx=\epsilon^{-3}(1+u)^{-3}dy$。单纯形体积为 $1/(k-1)!$，而对全体有序元组的求和仍保留 $1/k!$。故得首式。令 $s=C_0M\epsilon$，对缩回单位球的 $J_k$ 用[极矢量一次位置矩](vector.md)，即得次式。

若首格只在 $B_L$，其中 $L\ge C m+C M\epsilon$，删掉的部分可用 $|y|\ge(1+u)L/2$ 和[高能远区](../exit/broad.md#插值与结论)直接估计，至多
$$
          C_{\vartheta,p}m^B\omega^{1-\vartheta}
                      D_0 M^{4(k-1)}\epsilon^{-4}L^{4-b}.
$$
这也给上述换元前所需的绝对可积性。$L=\epsilon^{-1}$ 时可取 $b\ge10$。

在相同平坦球域上，[立体角项](cone.md#三个欧氏顶点)的格移平均为零。固定两个偏移及格方向，$C_{ijk}$ 取遍全部平移空间，故不依赖首格 $x$。把 $x$ 关于两个偏移张成的平面反射，$\Omega_{ijk}$ 改号，$B_L$ 不变；退化偏移取零。这里首格筛选只看半径，另两格随局部规则移动。该消去不自动适用于反演格或对转向不均匀的截断。

因而对这一区域，若 $D_0\le d\epsilon^{-\eta/8}$、$M^{12+\eta}\le\epsilon^{-\eta/4}$，且 (1) 中 $e\le d\epsilon^{4+\eta/2}$，则全部一阶项在除以 $d$ 后有严格的幂次增益。相容误差只需控制至有限个固定原初态的投影。还须从真实预测输入给出这项估计及局部规则替换的误差。
