# 保球零次中标量项的极限

**固定共形聚点上的推导，待复核。** 取[相对四形式的分次 (3)](cartan.md#保球子群的四个分量)。从三次标准扭曲中的一枚标量输入出发，依次用二次及一次的解。追至最后一次横向导数时，得到一个不随推进消失的临界项。以下给出该项的精确极限，只对这条来源计算。其余来源未计入，没有据单独这一项断言零次余项不为零。

## 约定

用[三次扭曲](../screening/green.md#约定与输入)的 $H,K,B_i,L_a$，横向方向取 $L_0=-D,\ L_i=C_i$，其中 $0\le a\le3,\ 1\le i\le3$。真场作用记 $V_h$。$o=e_0$ 是双曲面模型 $\mathbb H^3$ 的原点。令
$$
    a_r=\exp(rB_3),\qquad x=k a_r o=(\cosh r,n\sinh r),
                    \qquad n=k e_3 .
$$
$x$ 的体积元 $dV(x)=\sinh^2 r\,dr\,dS(n)$，单位二球面的面积为 $4\pi$。$h_x=k a_r$，以下出现 $V_{h_x}$ 时，其右端对绕第三轴的转动不变，或连同所列角系数一起取平均。对点 $p=(1,e_3)$ 置
$$
              L_p=L_0+L_3,\qquad L_-=L_0-L_3 .
$$

取 $K$ 不变的居中真场偶标量 $g$，及一枚测试 $\psi$。先要求 $g$ 和所需有限阶生成元导数的[小帽常数](../screening/boost.md#小帽代价)在 $L^u$ 里为 $O(P)$，$\psi$ 的相应常数在 $L^{u'}$ 里为 $O(1)$，$1/u+1/u'=1$。在配对中只使用
$$
          |\langle W,V_h F\rangle|
                         \le CP e^{-\alpha r(h)},\qquad
               1<\alpha<3/2,\qquad r(h)=d(o,h o),                 \tag{1}
$$
其中 $W,F$ 为 $\psi,g$ 及固定阶导数，容许紧转动。$\langle\, ,\,\rangle$ 在实真场上是普通期望的双线性配对。由[偶部矩阵元](../screening/boost.md#小帽代价)得此式。还可仅假设 (1) 及所用的微分换序。

这也包括[球外点态 (4)](cartan.md#球外点态的记号)在南极的读数和固定阶位置导数，若 $g$ 来自严格较小北球的光滑读数。事实上 $T F$ 在双曲距离 $r$ 处是 $O(P e^{-3r})$，固定阶双曲单位导数同阶，由[光滑换元 (5)–(6)](cartan.md#球外点态的记号)即可。左端在南极作导数时，保球移动将此处的双曲单位标架仍送到单位标架。横向微分也只是在取值点的一组固定光滑微分算子。此时把 $\langle L_a\psi,F\rangle$ 理解成 $-\langle\psi,L_a F\rangle$，不要求点态本身为普通随机变量。

## 从三次到零次

置 $G(r)=e^{-2r}/(4\pi\sinh r)$，以 $R_3$ 表相应的[标量 Green 算子](../screening/green.md#解最高次)。令
$$
                        u_0=R_3 g,\qquad w=R_3^2g .
$$
把三次的标量原函数写成 $\beta_{i,0}=B_i u_0,\ \beta_{i,j}=\delta_{ij}u_0$，第一指标是推进二形式取对偶，横向指标是协指标。令 $X$ 为对 $d_M\beta$ 的[二次对称解 (3)](../sampling/scalar.md#二次右逆的这一部分)，其实矩阵主项为
$$
       X^0_{ia}=\tfrac12(B_i L_a+B_a L_i)u_0
                      +\delta_{ia}\left(L_0 u_0
                                  -\tfrac12\sum_j B_j L_j u_0\right),
                           \qquad 1\le i,a\le3 .
$$
实矩阵装入横向的两枚空间位，按 $\frac12\epsilon_{ajl}F_{jl}$ 对偶，虚矩阵装入 $F_{0a}$。将三枚横向输入的形式写为
$\iota_b(e^0\wedge e^1\wedge e^2\wedge e^3)$，$b$ 为标准**向量**。在此次选择下，$d_M X^0$ 给出的时间和空间分量分别为
$$
           t_i=-\sum_a L_a X^0_{ia},\qquad
                     q_{ia}= L_0 X^0_{ia}.
$$
用全 $d_M X$ 给出 $t_i,q_{ia}$ 时，再加上修正 $X-X^0$ 的贡献。令
$$
 \begin{aligned}
       f&=\operatorname{tr} q-\sum_i B_i t_i,\qquad v=R_3 f,\\
       b_0&=v,\qquad b_i=t_i-B_i v,\qquad
                             \mathcal D(g)=\sum_{a=0}^3 L_a b_a .
 \end{aligned}                                                       \tag{2}
$$
这就是[一次扭曲 (1)](../screening/codazzi.md#先解迹)在这条来源上的解及其最后一次横向微分。对全形式减去 $d\beta$，二次会出现 $-d_M\beta$，故减的二次原函数中出现 $-X$，一次相应出现 $+d_M X$。最终减去一次原函数的外微分时，零次中的该项为 $-\mathcal D(g)$。这里不含有限维括号 $c$ 的贡献。

按矩阵元意义有
$$
 \boxed{\quad
      \lim_{t\to\infty}\langle\psi,V_{a_t}\mathcal D(g)\rangle
         =-\frac1{8\pi}\int_{\mathbb H^3}
            \frac{\langle L_p^3\psi,V_{h_x}g\rangle}
                                 {(x_0-x_3)^3}\,dV(x).
       \quad}                                                       \tag{3}
$$
积分绝对收敛。收敛误差为 $O(Pe^{-ct})$，$c>0$ 可只依赖 $\alpha$。矩阵元通过下文的绝对积分或对测试微分定义，不保证 $\mathcal D(g)$ 本身有强矩。

## 远核的计算

为明确余项的意义，对 $r>1$ 的积分总用 $dV(x)$ 作底量。若核为 $O((1+r)^C e^{-\nu r})$，称它有指数 $\nu$。以下只用 $\nu=1,2,3$。允许乘有限阶转动矩阵的积，真场输入为 $g$ 的固定阶导数。远端径向及角向的所需固定阶导数也遵守同一上界。近端可取紧支有限变差的卷积及有限次输入微分。由[推进平均 (5)](../screening/green.md#横向两次的矩阵元)，对 $r(h)=t$ 有
$$
 \int_K e^{-\alpha r(h k a_r)}\,dk
            \le C e^{-2\min(t,r)} e^{-\alpha|t-r|}.
$$
故以 (1) 配对后，指数一的核在左乘 $V_h$ 下给 $O(P(1+t)^C e^{-t})$，指数至少二给 $O(P e^{-\alpha t})$。这只须将 $r<t$ 和 $r>t$ 两段分别积分。对后一种，再在左边加一枚横向导数时，将它转到测试上并付 $\operatorname{Ad}_h$ 的 $O(e^t)$，仍给 $O(P e^{-(\alpha-1)t})$。

任意固定阶 $\mathfrak h$ 导数保持远核的指数，见[远核的转动及径向导数](../sampling/scalar.md#径向核的转动)。更具体地，对不依赖右角变量的标量极坐标核 $A(r,n)$，左边的 $B_i$ 给
$$
        -n_i\partial_r A
           -\coth r\,(\nabla_{S^2} n_i)\cdot\nabla_{S^2} A .
                                                                    \tag{4}
$$
确实在双曲面空间坐标 $x'=n\sinh r$，移动变量的向量场为 $x_0\partial_{x'_i}$，换元取负号。若极坐标标架的右端输入只对绕第三轴的转动不变，标架自身的微分另有 $O(1/\sinh r)$ 的右转动，因而多一个指数。可以把 $h_x$ 补成 $k a_r k'$ 直接用所引角速度公式。所有积分先对有限径向段作光滑截断。求导时截断带的项仍由同样的上盖估计，随截断外移在所述矩阵元中消失。

记 $\lambda=e^r/2$。在远核中将 $L_a$ 移到输入上时，[首项 (6)](../screening/green.md#横向两次的矩阵元)给
$$
         \operatorname{Ad}_{h_x^{-1}}L_a=\lambda\ell_a(n)L_-+O(1),
                          \qquad \ell(n)=(1,-n).
$$
令 $A_j$ 在远端代表核 $\lambda^jG(r)$，输入为 $L_-^j g$，可另乘所列角系数。近端一律加相同的光滑切除，只产生上述紧支余项。以 $\simeq$ 表示两端之差多一个指数，或只有紧支余项。

由 $-G'/G=3+O(e^{-2r})$ 及 $[B_i,L_a]=\delta_{ia}L_0$ 在空间指标上成立，
$$
 \begin{aligned}
         L_0u_0&\simeq A_1,\qquad
         B_i L_a u_0\simeq(\delta_{ia}-3n_i n_a) A_1,\\
          X^0_{ia}&\simeq(2\delta_{ia}-3n_i n_a) A_1,\\
       t_i&\simeq -n_i A_2,\qquad
       q_{ia}\simeq(2\delta_{ia}-3n_i n_a) A_2 .
 \end{aligned}                                                       \tag{5}
$$
这里的 $A_1,A_2$ 指数分别为二和一。修正 $X-X^0$ 经一次横向导数后仍有指数二。确实它由 $\operatorname{curl}_B(Lw)$ 施有限个 $\mathfrak h$ 导数得到，而[旋度的首项抵消 (4)](../sampling/scalar.md#径向核的转动)给这份旋度指数三，$w$ 的核多出的径向一次幂已允许。因此 (5) 最后一行已含修正。

$A_2$ 核的径向对数导数为 $-1+O(e^{-2r})$，由 (4)
$$
       B_i A_2\simeq n_i A_2,\qquad
       \sum_i B_i(n_i A_2)\simeq - A_2 .
$$
于是 $f\simeq 2 A_2$，而 $(3-\sum B_i^2)(A_2/2)\simeq2 A_2$。故在矩阵元中
$$
                v=\tfrac12 A_2+E,\qquad
            b_i=-\tfrac32 n_i A_2+E_i,                              \tag{6}
$$
其中 $E,E_i$ 及固定阶 $\mathfrak h$ 导数在 (1) 下有 $O(Pe^{-\alpha t})$ 的上界。确实对 $f-(3-\sum B_i^2)(A_2/2)$ 取 $R_3$，以指数二的估计和同一角平均，外层核有指数三，所得仍为 $O(Pe^{-\alpha t})$。外层 $\mathfrak h$ 导数可在远处转给核。对 $A_2$ 使用 $R_3(3-\sum B_i^2)=1$ 时，可在半径 $R$ 取光滑截断，用 Green 恒等式。边沿处核含体积为 $O(e^{-R})$，而 $A_2$ 的矩阵元及其固定阶 $\mathfrak h$ 导数在该处有界，故边沿在取极限时消失。这里卷积的两端都作用于 $K$ 不变标量。

(6) 的误差再作最后一枚 $L$ 时按首段估计给 $O(P e^{-(\alpha-1)t})$。余下的 $L_0$ 给 $1/2$，三枚 $L_i$ 合计给 $3/2$，均指 $\lambda^3G$ 前的系数。由于
$$
              2\lambda^3G(r)=\tfrac1{8\pi}+O(e^{-2r}),
$$
且 $L$ 的角展开余项有指数一，得到
$$
    \langle\psi,V_{a_t}\mathcal D(g)\rangle
       =\tfrac1{8\pi}
          \int_{\mathbb H^3}\langle\psi,
                     V_{a_t h_x}L_-^3 g\rangle\,dV(x)
                              +O(Pe^{-ct}).                         \tag{7}
$$
这一步的常核本身不可直接按 (1) 估计。对固定 $t$，先移最后一枚导数到测试上，或在常核中用
$\operatorname{Ad}_{h_x}L_-=e^{-r}(L_0-\sum_i n_i L_i)$
把三枚导数移出，均给绝对可积上盖。故可按统一截断取矩阵元的极限。

## 把推进端移到无穷远

在 (7) 中换元 $x\gets a_t x$，再将三枚横向导数移到测试上。记 $o_t=a_t o$，$d_t=d(x,o_t)$。相应的横向向量为
$$
       v_t(x)=x-\nabla_x d_t
              =\frac{o_t-e^{-d_t}x}{\sinh d_t}.
$$
第一式因 $k a_r(e_0-e_3)=x-\partial_r x$ 在原变量下成立，换元后梯度就是以 $o_t$ 为中心的径向单位向量。$v$ 置下标于 $L$ 表示以其四个坐标作线性组合。$g$ 转动不变，换元后其标架可重选为 $h_x$。因此变换后的积分为
$$
                 -\int_{\mathbb H^3}
                        \langle L_{v_t(x)}^3\psi,V_{h_x}g\rangle\,dV(x).
$$
固定 $x$ 时 $v_t(x)\to p/(x_0-x_3)$。

在 $x=(\cosh s,m\sinh s)$ 处，转移导数前后分别用 (1)，被积函数至多
$$
              CP e^{-\alpha s}\min(1,e^{3(t-d_t)}).
$$
确实未移导数时只需吸收一枚右转动，移导数后 $|v_t|\le C e^{t-d_t}$，可由原标架的 $e^{-d_t}(e_0-n)$ 直接得到。$\cosh d_t=\cosh t\cosh s-m_3\sinh t\sinh s$，故对 $m$ 作角平均，
$$
          \int_{S^2}\min(1,e^{3(t-d_t)})\,dS(m)
                  \le C\int_0^2\min(1,C e^{-3s}v^{-3})\,dv
                  \le C e^{-s}.
$$
乘体积后得到 $CP e^{-(\alpha-1)s}$，故可取极限。若先限于 $s\le \delta t$，$0<\delta<1$ 固定充分小，则由 $d_t\ge t-s$ 及上述双曲余弦式，$v_t-p/(x_0-x_3)$ 的误差为 $O(e^{-2t+Cs})$。在此段直接用 (1) 及体积上界，在余段用可积尾，即得 (3) 的指数误差。


## 检测常数等于一枚赤道值

对[圆度量记号 (4)](cartan.md#球外点态的记号)的南极 $p_{\rm S}=(-1,0,0,0)$，用 $\psi=Z^{\rm round}(p_{\rm S})$。若 $g$ 支在 $B_{1/4}$ 且有前述矩，对任意赤道点 $y_*$ 有
$$
             \boxed{\quad
      \lim_{t\to\infty}\langle\psi,V_{a_t}\mathcal D(g)\rangle
                  =-U g(y_*).
             \quad}                                                 \tag{8}
$$
$U g$ 沿赤道不变，因为 $g$ 是转动标量。

确实把物理球面 $y=(y_0,y_1,y_2,y_3)$ 换到坐标
$$
        z=(y_1,y_2)/(1-y_3),\qquad \eta=y_0/(1-y_3) .
$$
南极是 $(0,-1)$，北半球是 $\eta>0$。长度因子为 $2/(1+|z|^2+\eta^2)$，在南极等于一。用 $L_0=-D$ 和 $L_3=C_3$ 微分，$L_p=L_0+L_3$ 在此图上恰为 $\partial_\eta$ 的运动。具体地，它在四维圆坐标上给 $\dot y_0=1-y_0^2-y_3,\ \dot y_3=y_0(1-y_3),\ \dot y_j=-y_0y_j$ 于 $j=1,2$。令
$$
            W(z,u)=\langle Z^{\rm flat}(z,-u)g\rangle,\qquad u\ge0.
$$
由 $g$ 的支撑，$W$ 光滑至 $u=0$。保球群在北半球和南半球的双曲空间各自作用。在北半球的半空间坐标中 $x$ 对应 $(z_0,s)$，
$$
      z_0=(x_1,x_2)/(x_0-x_3),\qquad
          s=1/(x_0-x_3),\qquad
                        dV(x)=s^{-3}\,dz_0\,ds .
$$
重选 $h_x$ 为 $(z,\eta)\mapsto(z_0+s z,s\eta)$。它把北极送到 $(z_0,s)$，只相差右端转动，对本标量允许这样重选。于是
$$
         \langle L_p^3\psi,V_{h_x}g\rangle
                     =-s^{-6}\partial_u^3 W(-z_0/s,1/s) .
$$
这里三次微分作用在测试上，因 $\eta=-u$ 给负号。代入 (3)，换 $z=-z_0/s,\ u=1/s$，得到
$$
 \frac1{8\pi}\int_{\mathbb R^2}\!\int_0^\infty
                             u^2\partial_u^3 W(z,u)\,du\,dz
          =-\frac1{4\pi}\int_{\mathbb R^2}W(z,0)\,dz
          =-U g(y_*).
$$
分部积分及换序可用 (5) 的光滑圆密度上界，这里指[球外上界](cartan.md#球外点态的记号)。确实第 $j$ 个平直导数是 $O(P(1+|z|+u)^{-6-j})$。末步用了 $\int_{\mathbb R^2}(2/(1+|z|^2))^3dz=4\pi$。


## 在原四形式上的取值

取[去掉旋转的相对四形式](cartan.md#相对四形式) $\gamma$。用 $\gamma_3(B_1,B_2,B_3;\cdot)$ 对偶所得标准向量 $f=(f_0,f_i)$，即
$$
     f_0=-\gamma(B_1,B_2,B_3,L_0),\qquad
          f_i=\gamma(B_1,B_2,B_3,L_i).
$$
此时三次原函数的输入是 $g=f_0-\sum_i B_i f_i$。有
$$
                \boxed{\quad U g(y_*)
                      =-2^{-3}J(\gamma(\xi))+O(e^{-cN}).\quad}       \tag{9}
$$
因此 (8) 在这个测试上会把原本要排除的数读回来。

证明时先取 $y_*=(0,0,0,1)$。由转动等变，$U f_i$ 在赤道为 $A y_i$。球面上 $B_i$ 的速度为 $e_i-y_i y$，切于赤道，圆散度为 $-3y_i$。故[密度的导数 (6)](cartan.md#球外点态的记号)给
$$
       U\left(\sum_i B_i f_i\right)(y_*)
                         =-2A+3A=U f_3(y_*).
$$
记 $M_i$ 为绕第 $i$ 轴的正向转动。由相对性，$U g(y_*)$ 恰为 $-U(\gamma(\zeta))(y_*)$，其中
$$
       \zeta=(B_1-M_2)\wedge(B_2+M_1)\wedge B_3
                                               \wedge(L_0+L_3).
$$
取 $k=\exp(\pi C_3/2)$，则 $ky_*=p_{\rm S}$。$k$ 在球面四维坐标上把 $e_0$ 送到 $e_3$，把 $e_3$ 送到 $-e_0$，其余不动。因此 $\operatorname{Ad}_k$ 把 $\zeta$ 的四枚输入依次送到 $P_1,P_2,D,P_3$，外积为 $\xi$。

最后沿 $k_\tau=\exp(\tau C_3)$，$0\le\tau\le\pi/2$，将 $\gamma$ 作群上的右平移拉回。首尾之差等于一份外微分加上由 $d\gamma$ 积分所得的小量，这是沿路积分 Cartan 公式。两者只用紧集内的群作用与固定槽收缩。沿途 $k_\tau^{-1}p_{\rm S}$ 位于闭南半球，离原支撑有固定间隙。因此全部系数仍在同一有界欧氏球内，$J$ 可用固定代表，且外微分在 $\xi$ 上的 $J$ 为零。结合 $U F(p_{\rm S})=2^{-3}J(F)$ 和圆转动保长度，即得 (9)。

这里没有使用单独的球外密度例子。即使输入为真场读数且在真场中近闭，以上**单条来源在球外单点**仍给 (9)。若要由其余分量的下降排除这一临界项，还需真场中的额外约束。
