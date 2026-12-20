# 多分量有序矩的全时间延拓

沿用[分离点上的旋转](angular.md)的极限律、实点词和反射空间。这里只用该文 (2)、(4)、实点词的构造及实分量对称插入，不用旋转结论。给出一条从格点矩界直接到全时间延拓、增长界及正实时间复原的证明。全篇在一个固定极限律上做，外腿标签可以任意混合。

## 结论

设 $s=k+1$，$c=(c_0,\ldots,c_k)$ 为分量词。用相邻点的**后点减前点**为差分变量 $(\tau_j,y_j)\in\mathbb R\times\mathbb R^2$，$1\le j\le k$。$k\ge1$ 时写
$$
 U=\{\zeta\in\mathbb C^k:\Re\zeta_j>0\},\qquad
 \delta=\min_j\Re\zeta_j,\qquad M=\max_j|\zeta_j| .
$$
存在 $U\times(\mathbb R^2)^k$ 上的连续函数 $S_c(\zeta,y)$，对全部复时间隙联合全纯。正实时间值等于有序图上的实际矩密度，且
$$
 \boxed{\quad
 |S_c(\zeta,y)|\le
 \left[C(1+\delta^{-3})
      \left(\log(e+s)+\log(1+M/\delta)\right)\right]^{s/2}.
 \quad}                                                             \tag{1}
$$
$C$ 不依赖于词长、标签和空间位置。在空间测试上积分即给全右半平面乘积上的分布族。若只需多项式增长，时间与逆边界距离的次数分别可取 $s,2s$。$k=0$ 时单点均值为零，用零族。

## 实词上统一截断

取 $t>0$，$B=B(t)=C_0(1+t^{-3})\ge1$。一段实正时间点词 $V$ 有 $l$ 个点，首时间至少为 $t/2$，内部时间隙至少为 $t$。包括空词 $\Omega$。令 $A=A_{\ell,t}$ 是将原词正移 $t$ 再插入 $(t/2,0)$ 处标签 $\ell$ 的对称算子。对所有 $n\ge0$，
$$
          \|A^n V\|^2\le[B\log(e+n+l)]^{n+l}.                       \tag{2}
$$
因为反射拼接的 $2(n+l)$ 点按时间相隔至少 $t$。各点以半径小于 $t/8$ 的单位非负测试逼近。[分离密度界](angular.md#分离密度和插入链)给出每槽与其余各槽的二点和至多
$D=C_1(1+t^{-3})\log(e+n+l)$，这是把 $j^{-3}$ 与 $j^{-1}$ 求和。全体槽在该文 (2) 中同取 $d=D^{-1/2}$，得到 $(e^2 D)^{n+l}$，再过极限。特别地，不必把已有的 $l$ 个点当作间距另计的端点。

在点词闭包上以自伴延拓的谱截断为 $A_R$。若加倍空间取延拓，就将截断压回原闭包。取
$R^2=Bq$，则 $\|A_R\|\le R$，当 $l\le s$ 且 $q\ge q_0=C_2\log(e+s)$，
$$
      \|(A-A_R)V\|
             \le B^{(l+1)/2}\exp[-c_0\exp(q/16)].                    \tag{3}
$$
事实上令 $n=\lceil e^{q/16}\rceil$，误差平方至多 $R^{2-2n}\|A^n V\|^2$。除去 $B^{l+1}$，上界为
$q\,\log(e+n+l)^l[\log(e+n+l)/q]^n$。增大绝对常数 $C_2$ 后同时有 $\log(e+n+l)\le q/4$ 和 $q^{1+l}\le2^n$，给出 (3)。只在实词上使用这条误差界。

## 同一间距的截断链

$T(\tau,y)=e^{-\tau H}e^{\mathrm i y\cdot P}$，$H\ge0$，实空间位移作用酉。以第二变量线性内积取
$$
 S_{t,q}(\zeta,y)=
 \left\langle\Omega,
 A^0_R\,T(\zeta_1-t,y_1) A^1_R\cdots
            T(\zeta_k-t,y_k) A^k_R\Omega\right\rangle ,
                                                                    \tag{4}
$$
上标 $j$ 指标签 $c_j$，全部插入共用 $t,R$。在 $U_t=\{\min\Re\zeta_j>t\}$ 上联合全纯，模至多 $(Bq)^{s/2}$，空间实变量连续。这只用 $T$ 的时间全纯压缩性和空间强连续性。

在实 $\tau_j>t$，由右向左作用未截断算子得到实点词。每次要插入时，已建成的词首深度至少 $t/2$，其相邻位移已是目标的相邻位移。每步先平移 $(\tau_j-t,y_j)$，再由插入补 $t$，故最终与空词配对即给所需有序矩 $S_c^{\rm real}(\tau,y)$，共同平移不影响它。相减时一次换一个算子，使差项的右方皆为实未截断插入，左方皆已截断。由 (3)，每项的误差至多
$R^{s-l-1} B^{(l+1)/2}\exp[-c_0\exp(q/16)]$。增大 $C_2$ 后得到
$$
 |S_{t,q}(\tau,y)-S_c^{\rm real}(\tau,y)|
       \le B^{s/2}\exp[-c_1\exp(q/16)],\qquad q\ge q_0 .             \tag{5}
$$
这里 $s q^{s/2}$ 被双指数吸收。没有在复词上使用未截断乘积。

## 一条曲线同时延拓全部时间

固定 $\zeta\in U$，写 $\zeta_j=r_j e^{\mathrm i\theta_j}$，$|\theta_j|<\pi/2$。取
$$
    a=\frac{\delta}{4\pi M},\qquad
    Z_j(w)=r_j e^{\theta_j w},\qquad
    |\Re w|\le1,\quad 0\le\Im w\le1+a .
$$
$Z$ 在底边为正实，且 $Z(\mathrm i)=\zeta$。整个闭矩形上
$$
   \Re Z_j(w)\ge e^{-\pi/2} r_j
       (\cos\theta_j-|\theta_j|a)\ge (7/8)e^{-\pi/2}\delta .
$$
故任取 $0<t<\delta/10$ 即可用 (4)。此处用各坐标自己的对数角参数，使底边至所估点的调和测度只损失一个 $\delta/M$ 因子。

令 $q_m=2^m q_0$。将 $S_{t,q_{m+1}}-S_{t,q_m}$ 沿 $Z$ 限制，除以 $2(Bq_{m+1})^{s/2}$。所得全纯函数在闭矩形模至多一，在底边由 (5) 至多为 $\exp[-c_1\exp(q_m/16)]$。取调和函数
$$
   u(x,v)=\cos(\pi x/2)
       \frac{\sinh((\pi/2)(1+a-v))}{\sinh((\pi/2)(1+a))}.
$$
它在侧、上边为零，底边至多一，$u(0,1)\ge c_2\delta/M$。对对数模用最大值原理即得
$$
 |S_{t,q_{m+1}}(\zeta,y)-S_{t,q_m}(\zeta,y)|
  \le 2(Bq_{m+1})^{s/2}
          \exp[-c_3(\delta/M)\exp(q_m/16)].                           \tag{6}
$$
因此对每个固定 $t$，在 $\delta>10t$ 上局部一致收敛，实空间位置的一致性甚至不需紧集。极限连续、联合全纯于时间变量。在正实切片上由 (5) 等于给定实密度，故对不同 $t$ 的重叠区域逐变量用恒等定理，给出同一个 $S_c$。

在给定点取 $t=\delta/12$。取 $Q=C_3[\log(e+s)+\log(1+M/\delta)]$，$C_3$ 充分大且 $Q\ge q_0$。令 $m_*$ 为 $q_m\ge Q$ 的首项。该项模至多 $(2BQ)^{s/2}$。以后 (6) 中的 $c_3(\delta/M)\exp(q_m/16)$ 至少为 $\exp(q_m/32)$，还可使 $2(2q_m)^{s/2}\exp[-\exp(q_m/32)]\le 2^{-m-1}$，因为 $s\le e^{q_m/C_3}$ 且 $m\le q_m$。故尾和至多 $B^{s/2}$。合并即 (1)。

## 空间分布与实切片

对 $\chi\in\mathcal S((\mathbb R^2)^k)$ 取
$$
               A_c(\zeta)\chi=\int S_c(\zeta,y)\chi(y)\,dy
$$
并在 $U$ 外置零。由 (1) 及局部支配得到 $U$ 上弱全纯。以最大范数计，$U$ 中到时间正锥补集的实距离为 $\delta$。因此
$$
 |A_c(\zeta)\chi|\le
 C_s (1+M)^s(1+\delta^{-1})^{2s}
   \max_{p\in\{0,\,2k+1\}}\sup_y |y|^p|\chi(y)| .                   \tag{7}
$$
只用 $\|\chi\|_1$ 由右端两个半范数控制，且
$\log(e+s)+\log(1+M/\delta)\le C_s(1+M)(1+\delta^{-1})$。这给出全时间延拓所需的 Vladimirov 增长界。也可保留 (1) 中更弱的对数增长。

设 $f$ 是原 $s$ 点空间中复 Schwartz 测试，闭支撑的时间差投影包含在某个紧集 $K\subset(0,\infty)^k$ 内，无须空间紧支，也无须首时间为正。置 $\xi_j=(\tau_j,y_j)$，并记
$$
  f_{\rm red}(\tau,y)=\int_{\mathbb R^3}
      f(x,x+\xi_1,\ldots,x+\xi_1+\cdots+\xi_k)\,dx .
$$
则
$$
        \int_{\mathbb R^k} A_c(\tau)\big[f_{\rm red}(\tau,\cdot)\big]\,d\tau
                           =\langle S_c^{\rm joint},f\rangle .        \tag{8}
$$
确实，严格有序图上的联合矩测度有上述实密度，在 $\tau\in K$ 上一致有界。先取紧支测试，用首点及相邻差的幺三角换元和 Fubini 即得。再用光滑紧支截断趋于给定的 $f$，支撑投影仍在 $K$，右侧用温和性，左侧用统一密度界和原测试的 $L^1$ 收敛。由于 $K$ 避开所有零时间隙，没有碰撞项需要延拓。此式只对该词的实际时间次序断言，改变次序须同时移动标签。
