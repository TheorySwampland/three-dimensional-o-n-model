# 抛物线反向曲率的应力迹公式

**条件推导，待复核。** 取[局域推进荷](boost.md)的假设和相反楔光滑局域制备 $A\in M(W),B\in M(W')$，$W=\{u>0,v<0\}$。用 $H=P_u,\ p=P_v$，$Q=P_{y^2}$。对 $\xi=B\Omega,\ \eta=A\Omega$ 置
$$
 \mathcal R(\xi,\eta)=\langle H\xi,Q H\eta\rangle
          -\tfrac12\langle H^2\xi,Q\eta\rangle
          -\tfrac12\langle \xi,Q H^2\eta\rangle .
$$
所有 $Q$ 乘积由[楔内高矩](moment.md)有定义。这是[反向曲率](../weakform/curvature.md)的极化。取实时间迹
$\Theta=4T_{uv}-T_{yy}$，则
$$
 \boxed{\quad
  \langle \xi,H\eta\rangle-\mathcal R(\xi,\eta)
    =\frac14\int_{\mathbb R^2}
          \langle B\Omega,[\Theta(0,v,y),A]\Omega\rangle\,dv\,dy .
 \quad}                                                            \tag{1}
$$
积分用光滑 $v$ 截断取极限，横向按因果支撑取值。以下给出的二进带估计在截断伸向无穷远时绝对可和。这里左槽与右槽属于相反楔，所得等式本身没有给对角曲率的任一侧符号。

## 因果支撑及大负时间

写
$$
       \mathfrak T_{ij}(u,v,y)=\langle B\Omega,[T_{ij}(u,v,y),A]\Omega\rangle .
$$
这是光滑函数，因 $A,B$ 及其乘积把真空送入任意能量图域。取 $u$ 在零附近充分小的固定闭区间。由因果支撑，只有 $v\le-a$ 和 $|y|\le C(1+|v|)^{1/2}$ 可能贡献，$a>0$。该处 $T$ 与 $B$ 类空分离，所以对实涂抹可将 $\mathfrak T$ 写成
$$
       \langle T\Omega,B^*A\Omega\rangle-
                          \langle A^*B\Omega,T\Omega\rangle .         \tag{2}
$$
等式先对小开区内的涂抹由[从属](../pairsector/affiliation.md)成立，再取点。这里 $T\Omega$ 在测试前仅为分布。有限次 $u$ 微分也用同一规则。

给分量指数
$$
 \nu_{vv}=2,\qquad \nu_{yv}=3/2,\qquad
       \nu_{uv}=\nu_{yy}=1,\qquad \nu_{yu}=1/2,\qquad \nu_{uu}=0.
$$
设 $L\ge1$，积分权 $F_L(v,y)$ 支在 $-v/L$ 的固定正紧段、$|y|\le c\sqrt L$，且
$$
                  |\partial_v^n F_L|\le C_n L^{\nu_{ij}-1-n}.
$$
则对每个非负整数 $b$，
$$
           \left|\int F_L(v,y)\partial_u^b
                        \mathfrak T_{ij}(u,v,y)\,dv\,dy\right|
                         \lesssim_b L^{-1/16}.                     \tag{3}
$$
无需 $y$ 导数的一致界。可先在因果支撑外多乘一份横向截断再用 (2)。

证明中记普通能量 $E=H+p$。在 (2) 的真空应力向量一侧乘 $(1+E)^{-N}$，另一侧对应乘 $(1+E)^N$，$N$ 取得充分大。按[真空侧的分量上盖](boost.md#真空侧的估计)，作 $p'=Lp,\ k'=\sqrt L k,\ m'=\sqrt L m$，$\ell=(m'^2+k'^2)/(4p')$ 不变。应力分量的乘子有 $L^{-\nu_{ij}}$，涂抹的 Fourier 变换至多为 $C_n L^{\nu_{ij}+1/2}(1+p')^{-n}$，测度为 $L^{-1}dp'\,dk'\,dm'/p'$。因此负阶能量权的真空应力向量范数一致有界。具体地把 $k',m'$ 换成以 $\ell$ 为径向平方变量的极坐标，Jacobian 为 $2p'$，吸收分母。剩余的固定多项式及 $\ell^b$ 由上述两份衰减吸收。$p>L^{-3/4}$ 部分是任意幂小量，$E<L^{-1/2}$ 部分因 $\ell<L^{-1/2}$ 范数至多 $O(L^{-1/4})$。

在剩余谱段上，$p/E\le L^{-1/4}$。由谱锥，非零空间动量的方向落在长 $O(L^{-1/8})$ 的圆弧内。对任意角度光滑的固定向量 $\zeta$，此圆弧谱投影 $\Pi_I$ 满足
$$
            \|\Pi_I\zeta\|^2\le C |I|
                     (\|\zeta\|^2+\|J_{\rm rot}\zeta\|^2),
$$
其中 $J_{\rm rot}$ 是空间旋转生成元。事实上对 $\theta\mapsto\Pi_I e^{i\theta J_{\rm rot}}\zeta$ 用一维 Sobolev 不等式，按旋转协变性将两个平方范数积分即得。零空间动量不在所取剩余段内。把此估计用在 (2) 中两份已乘正能量权的固定外向量上，得 (3)。光滑制备的庞加莱群微分保证这些范数均有限。

## 二次矩及两次法向微分

对 $h$ 紧支，由[光面测度公式 (1)](boost.md)有
$$
     \langle \xi,P_h\eta\rangle
                     =\int h(y)\mathfrak T_{vv}(0,v,y)\,dv\,dy .
$$
确实，两式之差为 $T_{vv}$ 在真空一侧的全 $v$ 积分，按[紧支横向估计 (4)](boost.md#真空侧的估计)为零。取 $h_R(y)=y^2\chi(y/R)$，$\chi$ 光滑紧支并在原点附近为一。左侧用 $Q$ 图域及测度支配，右侧用 (3) 在二进带上一致求和，可取 $R\to\infty$。这一证明对 $A,B$ 同时沿 $u$ 平移一小段照用。因此
$$
       q(u):=\langle e^{-iuH}\xi,Q e^{-iuH}\eta\rangle
                    =\int y^2\mathfrak T_{vv}(u,v,y)\,dv\,dy .
                                                                    \tag{4}
$$
右边按 (3) 可逐次微分，左边在 $Q$ 图域的微分亦由[光滑制备的高矩](moment.md#微分后的制备)保证。

由守恒
$$
         \partial_u\mathfrak T_{v j}
                 =-\partial_v\mathfrak T_{u j}
                        +\tfrac12\partial_y\mathfrak T_{y j}
$$
分部积分两次得
$$
       q'(u)=-\int y\mathfrak T_{yv}(u,v,y)\,dv\,dy,\qquad
       q''(u)=\tfrac12\int\mathfrak T_{yy}(u,v,y)\,dv\,dy .           \tag{5}
$$
具体用 $\beta(v/L)$ 作截断，横向平台在支撑上恒一。两步的 $v$ 截断导数项分别含 $y^2\beta'(v/L)/L$ 乘 $\mathfrak T_{uv}$，$y\beta'(v/L)/L$ 乘 $\mathfrak T_{uy}$，均由 (3) 趋零。未微分的极限亦由同一估计保证。由于 $q''(0)=2\mathcal R(\xi,\eta)$，只剩识别 $H$。

## 平移项

有
$$
                   \langle \xi,H\eta\rangle
                       =\int \mathfrak T_{vu}(0,v,y)\,dv\,dy .       \tag{6}
$$
用[局域荷移到光面](boost.md#把局域荷移至光面)的证明，直接在守恒流 $T_{\mu u}$ 上作相同截取。倾斜类空截面给 $H$，光面上的项即 (6) 的积分截断。侧面项为 $\beta'(v/L)/L$ 乘 $\mathfrak T_{uu}$ 的 $u$ 积分，$u$ 落在固定有界段内。该项仍由 (3) 趋零。这里 (3) 在 $\beta'$ 项所需的 $0\le u\le b_0$ 固定段内同样成立，因为负 $v$ 的该带仍与 $B$ 类空分离，因果横宽仍为 $O(\sqrt L)$，真空应力平移的模不变。此次两端都光滑，不需要把 $\mathfrak T_{vu}$ 拆成单独的非交换子积分。合并 (5)、(6) 即得 (1)。

同理，若只对紧支 $h$ 微分，用 $\mathfrak T_{vv}$ 及 $\mathfrak T_{yv}$ 两次守恒得到
$$
        \left.\frac{d^2}{du^2}\right|_{u=0}
         \langle e^{-iuH}\xi,P_h e^{-iuH}\eta\rangle
                     =\frac14\int h''(y)\mathfrak T_{yy}(0,v,y)\,dv\,dy .
$$
这说明反向曲率逐横向探针读到的是同一真实应力的横向分量。
