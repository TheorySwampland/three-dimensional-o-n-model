# 单圈有向面积的二阶矩与自由域的 Maxwell 项

**条件定理，研究推导待复核。** 取[原格二次型](../bound/wave.md)的温度与标准柱假设，$\beta_\chi/2\le b_R<\beta_\chi$，$\mu_R=R m_{\rm ax}(b_R)\to\mu\in(0,\infty)$。$\Omega\subset\mathbb R^3$ 是有界 Lipschitz 开集，允许有孔。取物理格距 $1/R$，留 $L\Omega$ 内顶点诱导的自由图。对 $F\in C_c^\infty(\mathbb R^3;\mathbb R^3)$ 定义
$$
   LY(F)=\sum_e I_e\int_{e/R} F(x/L)\cdot dx,\qquad
   V_{\Omega,R,L}(F)=\operatorname{Var}(LY(F)).
$$
则有
$$
      \boxed{\qquad
       V_{\Omega,R,L}(F)=L a_{2,R}
          \int_\Omega |\operatorname{curl} F|^2+O_{\Omega,F}(1) .
            \qquad}                                                \tag{1}
$$
$a_{2,R}$ 是全格系数。对大 $R,L$ 一致，测试不必远离边界，亦不要求切向迹为零。全格同样公式已有更小的余项。本页不沿法向截断 $F$，以免额外引入边界旋度。

## 面积分配给访问点

用[无向圈计数](../../../ising-to-o-n/work/lee/circuit.md#单圈与全体)的无偏置计数测度 $\nu_G$。每条圈取任意方向，写
$$
      w_\gamma=\oint_\gamma F(x/L)\cdot dx,\qquad
      S_\gamma=\frac12\oint_\gamma x\times dx .
$$
均用物理坐标。方向反转只改变符号。给定无向圈，各自独立公平定向，故
$$
                        V_G(F)=\int w_\gamma^2\,d\nu_G(\gamma).
$$
把每圈等分给它的每个出发步，在其起点设置标记 $z$，计重数。令 $\nu_G^\bullet$ 为这样扩充的计数测度，每圈标记权的和为一。若 $G\subset G'$，则 $\nu_{G'}$ 在整条留在 $G$ 内的圈上由 $\nu_G$ 上估。这是[抽圈后的配分比](torque.md#短圈和长路可读不同表)对圈外增边不增。本页的图均为诱导图，圈留在内指每根边都留在内。

对一条给定有限圈，取自由耗尽的计数权极限，得 $\nu_\infty$，同样定义带标记的版本。下面按物理直径 $d\le\operatorname{diam}\gamma<2d$ 分档，$d=1,2,4,\ldots$，首档包括更小的圈。对每一只边长 $d$ 的格轴物理盒 $D$，由[直径档二次估计 (5)](../insertion/reach.md#一张慢变表的方差)，有
$$
 \int_{\substack{z\in D\\ \gamma\text{ 属 }d\text{ 档}}}
          \left(\oint_\gamma U\cdot dx\right)^2\,d\nu_G^\bullet
                  \le C d^6 e^{-c d}\,A^2,\qquad
   \sup_{10D}\big(|U|+d|\nabla U|\big)\le A .                     \tag{2}
$$
用局部光滑切口延拓到 $10D$ 即可，首档只用常数级方差界。$G$ 可为任意自由子图，亦可直接取计数极限。对每个固定 $R,L$，全格方差亦等于上述 $\nu_\infty$ 积分。确实直径有界并触及测试的圈都在一只固定大盒中，按该盒的计数权支配。直径尾按 (2) 求和一致消失，格键实际方差可取自由耗尽。

取 $U=a\times (x-x_D)/2$，$a$ 为单位向量，$x_D$ 为盒心，$A\le C d$。由平移及立方对称，存在 $\alpha_{d,R}\ge0$，对每个固定格点 $z$ 有
$$
 R^3\int_{\substack{\text{标记在 }z\\\gamma\text{ 属 }d\text{ 档}}}
            S_\gamma S_\gamma^\top\, d\nu_\infty^\bullet
       =\alpha_{d,R}\operatorname{Id},\qquad
           \alpha_{d,R}\le C d^5 e^{-c d}.                          \tag{3}
$$
上界因盒内有 $\asymp R^3 d^3$ 个点，(2) 给所有点合计至多 $C d^8 e^{-cd}$。令 $\alpha_R=\sum_d\alpha_{d,R}$。

## 局部取一阶项

写 $H=\operatorname{curl} F$，$v_{\gamma,z}=L^{-1} H(z/L)\cdot S_\gamma$。有
$$
       \int |w_\gamma-v_{\gamma,z}|^2 d\nu_\infty^\bullet
                                                   \le C_F/L .     \tag{4}
$$
在每一档划边长 $d$ 的盒，先在盒心将 $F(x/L)$ 展开到一次。常值和线性对称部分为梯度，线性反对称部分的积分为 $L^{-1}H(x_D/L)\cdot S_\gamma$。余表满足 (2) 中 $A\le C_F d^2/L^2$。同盒所有标记都用这张共同余表。把 $x_D$ 换成 $z$ 时另有 $C_F d/L^2$ 乘 $|S_\gamma|$ 的误差，按 (3) 可得同一界。故每盒平方积分至多
$$
                          C_F d^{10} L^{-4}e^{-cd}.
$$
每档至多 $O_F((1+L/d)^3)$ 盒有贡献，求和即 (4)。这个步骤没有用每圈的总走长控制 Taylor 余项。

按 (3) 有 $\int v_{\gamma,z}^2\,d\nu_\infty^\bullet=O_F(L)$。于是对任意圈和标记的子事件，积分中把 $w_\gamma^2$ 换成 $v_{\gamma,z}^2$ 只改 $O_F(1)$，直接用 (4) 和 Cauchy。在全格得到
$$
 V_{\infty,R,L}(F)
    =\frac{\alpha_R}{L^2 R^3}\sum_{z\in R^{-1}\mathbb Z^3}|H(z/L)|^2
                  +O_F(1)
    =L\alpha_R \int_{\mathbb R^3}|H|^2+O_F(1).
$$
对固定大 $R$ 先送 $L\to\infty$，与[全频二次型 (1)](../bound/wave.md)在任一 $H$ 非零的表上比较，得到精确恒等式
$$
                \boxed{\qquad a_{2,R}=\sum_d\alpha_{d,R}.\qquad}   \tag{5}
$$
这里只为识别一个全格数取迭代极限，(4) 的误差对同时极限仍一致。

## 边界的余量

在 $d$ 档只留标记落于 $L\Omega$ 且离壁大于 $3d$ 的全格圈，它们全在内图。由计数比较，内图方差至少为所留的 $w_\gamma^2$ 的全格积分。在这份积分中用 (4) 作替换。按 (3)，$d\le L$ 时去掉的内侧宽 $3d$ 边带至多损失
$$
                    C_{\Omega,F}\alpha_{d,R}\,d ,
$$
因为 Lipschitz 边界的此带中顶点数至多 $C_\Omega R^3 L^2 d$。$d>L$ 仍可用同一界，因总顶点数至多 $C_\Omega R^3L^3$。求和及同一边带的 Riemann 估计给
$$
        V_{\Omega,R,L}(F)\ge L a_{2,R}\int_\Omega |H|^2-C_{\Omega,F}.
$$
对其余顶点的诱导图完全相同，因 $F$ 紧支，外部不必有界。外部若含恰在边界的格点，仍只落在上述边带中。将内外两图合并，按无偏置方差的增边单调性，
$$
               V_{\Omega,R,L}(F)+V_{\rm 外,R,L}(F)
                                        \le V_{\infty,R,L}(F).
$$
故也有相反的上界，证明 (1)。同一推导容许在距壁固定格步的带内任意选择保留点，甚至在带内删去任意边，只须在下盖时略扩大被去掉的带。
