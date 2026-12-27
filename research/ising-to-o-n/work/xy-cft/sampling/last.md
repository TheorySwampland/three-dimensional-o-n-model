# 最后一步只用保球标量 Laplace 方程

**固定共形聚点上的推导，待复核。** 接[去旋转的分次](../rayleigh/cartan.md#保球子群的四个分量)、[一次标准扭曲](../screening/codazzi.md#先解迹)和[相对二次的真实逆](tensor.md)。在最后剩余的标量上，取一次散度就能消去一次方程的无迹项。因此不必先证明这份无迹项在普通真场中为零。对二次普通输入，下面控制它在最后一步的全部贡献。对上游三次标量另有[保球零次中的临界项](../rayleigh/endpoint.md)，本页不消去该项。

## 对一次余项取散度

采用[三次到零次](../rayleigh/endpoint.md#从三次到零次)的取向，$L_0=-D,\ L_i=C_i$，下标 $i,j,a$ 从一到三，$L_0$ 另列。令 $B_i$ 为保球推进，$[B_i,L_j]=\delta_{ij}L_0$，$\Delta=\sum_i B_i^2$。设相对四形式在依次减去整份外微分后，只留一次项和零次项，容许有一个误差。一次项编码为
$$
               (0,S_{ij}),\qquad \sum_i S_{ii}=0 ,
$$
零次项写为标量 $r$。具体地，这可由一次输入 $(t_i,q_{ij})$ 取
$$
    f=\operatorname{tr}q-\sum_i B_i t_i,\qquad
     v=R_3 f,\qquad b_0=v,\qquad b_i=t_i-B_i v
$$
后减去 $db$ 得到。$R_3$ 为[标量逆](../screening/green.md#解最高次)。此时不用预估 $S$ 的范数。

具体记
$$
    E_{ij}=S_{ij}-S_{ji},\quad
    G_{ijk}=B_i S_{jk}-B_j S_{ik},\quad
    F_i=B_i r-\sum_j L_j S_{ij},\quad z=\operatorname{tr} S .
$$
最后一个符号也容许 $z$ 不是严格零。按横向形式用 $\iota_b(e^0\wedge e^1\wedge e^2\wedge e^3)$ 表示，这里的 $F_i$ 就是 $d_H r+d_M S$ 的相应分量。由
$\sum_i B_i S_{ij}=\sum_i (G_{iji}+B_i E_{ij})+B_j z$，直接得到
$$
  \boxed{\quad
          \Delta r=\sum_i B_i F_i
                 +\sum_j L_j\left(\sum_i(G_{iji}+B_i E_{ij})
                                                    +B_j z\right)
                 +L_0 z .
          \quad}                                                    \tag{1}
$$
若高次方程及迹都精确满足，余项 $r$ 因而是保球调和标量。导数也可以按分布计算。固定测试 $\psi$，以 $V_h$ 表真场的群作用。$r$ 为 $K$ 不变时，
$$
       u(t)=\int_K\langle\psi,V_{k a_t} r\rangle\,dk
$$
满足 $(\sinh^2 t\,u')'=\sinh^2 t\int_K\langle\psi,V_{k a_t}\Delta r\rangle\,dk$。因此即使只知在 $0\le t\le T$ 时 (1) 右侧的球面均值至多为 $\epsilon$，仍有
$$
                       |u(0)-u(T)|\le C(1+T)\epsilon .
$$
这里要检查的是 $r$ 的球面均值，不是一次里每一个 Codazzi 系数的边界值。尤其在截断问题中，(1) 同时要求高次方程的误差经所列导数后仍可忽略。

## 一枚普通二次输入

设 $Y$ 是前一层相对二次的复矩阵，原系数及固定所需阶数群导数有[保球零次的矩阵元 (1)](../rayleigh/endpoint.md#约定)上盖，即对本页的输入 $U$ 与测试 $\psi$ 有
$$
             |\langle\psi,V_h U\rangle|
                       \le CP e^{-\alpha t},\qquad
        t=d(o,ho),\quad 1<\alpha<3/2                                  \tag{2}
$$
及同类固定阶微分界。$K$ 转动也允许。这里取 $Y$ 的直接输入部分，不含[三次的标量原像](scalar.md#二次右逆的这一部分)。取[真实二次逆 (2)](tensor.md#逆的公式)的 $X=A+iE$，$A,E$ 是对称实矩阵。令 $(t_i,q_{ij})$ 为 $d_M X$，用上节的 $b$。要估计的是
$$
                  \mathcal D_X=L_0 b_0+\sum_i L_i b_i .
$$
有
$$
 \boxed{\quad
          |\langle\psi,V_h\mathcal D_X\rangle|
                            \le C P (1+t)^C e^{-t}.
          \quad}                                                      \tag{3}
$$
同样的上界用于有限维括号 $cX$。用全体径向核的积分理解 (3)，即先按[径向表示 (1)](radialkernel.md#系数和核)处理，再把导数移入。具体在无散度部分先用 (4) 以下符号的严格消去。结论只计这一来源，不断言整个 $r$ 的界。

按约定
$$
    t_i=-\sum_j L_j A_{ij},\qquad
    q_{ij}=L_0 A_{ij}-\sum_{a,b}\epsilon_{jab}L_a E_{ib}.
$$
所以 $\operatorname{tr}q=L_0\operatorname{tr} A$。对[无散度项](tensor.md#只测球外) $X_2=(S+i)R_4^2Q_0$，有
$$
    \sum_i B_i t_i=-\sum_j L_j(\operatorname{div}A)_j-L_0\operatorname{tr} A=0 .
$$
据此
$$
               f=0,\quad b_i=t_i,\quad
              \mathcal D_{X_2}=-\sum_{i,j} L_i L_j A_{ij}.           \tag{4}
$$
这些等式可只用保球强微分后再取横向分布导数，不需先有 $L_i A_{ij}$ 的强界。

## 两次横向导数与切向无迹核

在[无散度积分 (6)](radialkernel.md#移出增长的权)中把光滑分割后 $r>1$ 的核按切向无迹和余项分开。余项连体积及其导数为 $O(e^{-2r})$。切向无迹核只用 $k e_3=n$ 所在平面的无迹对称输出。确实对 $Y(n)=\tfrac{15}{2}(nn^{\mathsf t}-I/3)$，用固定无迹对称矩阵 $Z$ 收缩后，
$$
         D^2(Y:Z)+3(Y:Z)g_{S^2}
             =15\left(Z|_{n^\perp}
                                +\tfrac12(n^{\mathsf t}Z n)g_{S^2}\right) .
$$
故该部分可写为有界径向权乘
$\mathcal R_2(k)P_\perp V_{ka_r}Q_0$ 对 $k$ 的平均。$P_\perp$ 是到 $e_3^\perp$ 切向无迹分量的投影。

说明作用 $S$ 后仍足以作 (4)。将 $K$ 积分补成左右两端 $k,l$，核角因子为
$\mathcal R_2(k)P_\perp\mathcal R_2(l)$。取 $S$ 时先对 $B_j$ 用左微分移到核上，再乘转动生成元 $\mathcal L_j$ 在两个指标上的作用之半，最后对 $j$ 求和。径向微分给 $n_j$，所以经求和后只作绕 $n$ 的转动。第一枚 $k$ 的微分给
$\coth r\,\mathcal L_{n\times e_j}$，因而在所求的和中也只作绕 $n$ 的转动，
$$
              \sum_j \mathcal L_j\mathcal L_{n\times e_j}
                                    =\mathcal L_n .
$$
在 $n=e_3$ 时即为旋转括号。右端 $l$ 的角速度是 $O(1/\sinh r)$，见[左微分分解](../screening/green.md#横向两次的矩阵元)。它在 $\mathcal L_j$ 作用以前仍给切向无迹输出，作用以后至多有一个 $n$ 方向指标。各角因子仍只用固定次数转动矩阵。

因此对与推进方向平行的指标数 $j=0,1,2$，核连体积有 $O(e^{-jr})$ 上盖。穿过 $V_{ka_r}$ 时，每一枚平行横向生成元至多付 $C e^r$，每一枚正交的横向生成元只付常数。因 (4) 将两导数和两个指标收缩，穿过最外层的总代价是 $O(1)$。这一步没有说未收缩的某两个横向微分也有同样的费用。

## 向量逆和它的平方

在其余项上需要
$R_4^1,(R_4^1)^2$ 及 $R_3^0,R_4^0$ 的固定次乘积。后两者直接用对参数求导及分式分解可按一枚标量核处理。带体积后均至多是 $C(1+r)^C e^{-r}$。向量逆及其平方在[向量公式 (4)](radialkernel.md#两个积分式)上可用下列稍强的分解。

* 一枚 $C(1+r)^C e^{-r}$ 的核。
* 一枚 $C(1+r)^C e^{-2r}$ 的核，后接一枚 $C(1+s)^C e^{-(\sqrt5-1)s}$ 的标量核。
* 半径有界部分，必要时与第二项的标量核合用。

说明平方的处理。将[径向方程 (2)](radialkernel.md#径向读数的方程)中的向量逆参数从四改为 $\lambda$ 在四附近，第一权改用 $g_{5,\sqrt\lambda}$，$d_0$ 中用 $R_\lambda^0$。方程与左右逆的证明不变，因增长指数
$b=2-\sqrt\lambda$ 的绝对值可小于固定的角衰减指数。对参数可微分，取负导数在四即得平方。

在 $r>1$ 上，权为 $c(\lambda)e^{b r}+O(e^{(b-2)r})$，对 $\lambda$ 求导后只多一个 $1+r$。由[向量核移出增长权](radialkernel.md#移出增长的权)的两个关系
$$
      u_1'+2h u_1=d+a^{-1}z_1,\qquad
      d=(\lambda-\partial_r^2-2h\partial_r+2a^{-2})d_0 ,
$$
在主权 $e^{br}$ 下可用分部将 $(2-b)u_1$ 换成 $d$，另加 $O(e^{-r})$ 乘 $z_1$ 和 $O(e^{-2r})$ 乘 $u_1$。再分部将 $d$ 换成 $(\lambda-b^2+2b)d_0$，另加 $O(e^{-2r})$ 乘 $d_0$ 及其径向导数。各处另有固定宽度分割的有界半径项。因
$$
                   \lambda-b^2+2b=2(2-b),
$$
主项在 $u_1-2h d_0$ 中严格消失。其余权在求参数导数后仍满足所列三种上盖。

这样，[无散度投影](tensor.md#两种对称项) $Q_0=Q-Gv$ 中的 $v$ 使用至多一套所列向量逆或标量核。对[其余解 (2)](tensor.md#逆的公式)中的 $v_*$，两枚向量逆相乘按刚证的平方处理，向量逆遇到梯度可以换成 $\nabla R_4^0$。所有保球导数移到核上或在有界半径移到输入上。故无需两枚带体积均为 $e^{-r}$ 的核分别传过两次横向微分。

## 合成矩阵元

对 (4)，两导数穿过最外无散度核后只留下带体积 $O(1)$，再传向量或标量核时各按最坏 $e^r$。其余项中 $t_i,q_{ij}$ 先有一枚横向导数，最后的 $\mathcal D_X$ 再加一枚。若经过 $v=R_3 f$，则该 $R_3$ 只需传外面的一枚，带体积后至多为常数。故各项的径向上盖分开计，除了固定多项式外只有

* 至多一枚 $e^r$ 的核，其它核至多为常数。
* 有这枚 $e^r$ 时，它在最内侧。具体在两枚套用的向量核表示中，外核的两次横向代价与 $e^{-2r}$ 抵消，内核至多付 $e^{(3-\sqrt5)s}$。

最后用 (2) 及[角积分 (5)](../screening/green.md#横向两次的矩阵元)即可。确实
$$
 \int_0^\infty (1+r)^m e^r
       \int_K e^{-\alpha d(o,h k a_r o)}\,dk\,dr
                        \le C_m (1+t)^m e^{-t}.
$$
先在 $r=t$ 分段，用 $e^{-2\min(t,r)-\alpha|t-r|}$。余下的常数核用
$$
        \int_K e^{- d(o,h k a_r o)}\,dk
                      \le C(1+\min(t,r))e^{-t-r},
$$
由二球角的第三坐标直接积分得到。若需距离多项式则用 $1+d\le(1+t)(1+r)$。这给出 (3)。任意内层半径趋于无穷时，这些多重积分绝对收敛，故可用于分布微分后的矩阵元。若只测固定有界距离的测试，截掉各个 $r>L$ 的误差也是 $C P e^{-cL}$ 以内，用上式给径向权再加充分小的 $e^{\epsilon r}$ 即得。

因此最后一步从普通二次输入产生的标量具有衰减，和[三次标准扭曲的标量项](../rayleigh/endpoint.md#从三次到零次)有不同的无穷远行为。尚未从 (1) 推出整个零次读数消失。尤其调和性不能直接排除球外常数。
