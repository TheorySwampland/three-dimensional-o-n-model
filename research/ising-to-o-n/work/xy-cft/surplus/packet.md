# 在一段向前运动中同时抬高许多小片

**研究推导，待复核。** 采用三维最近邻自由 XY 在 $\beta_\chi$ 的任一方差单位磁聚点及其[物理网](../armmotion/boost.md)。本页处理 [Ising 的多点试验](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Modular/Table/Tile/Fixed.lean#L77)中的额外改动。只用[两轨费用](../screening/rail.md)和[交叉增量](../armmotion/balance.md)，保留原两端尾片。几何参数沿用[周期延拓](../armmotion/period.md)。这一项不涉及运动臂本身的代数或合并律。

## 同时改动的代价

令 $a=2R>0$。$X$ 是步长 $h>0$ 的正脉冲，两侧肩部各长 $\tau h$，肩部静止，中间 $R\dot b=1-\eta$。$Y$ 为反号。取
$$
           0<\epsilon\le1/8,\quad
           0<\tau<1/4,\quad (1-2\tau)(1-\eta)=1-\epsilon,
             \qquad \epsilon/3\le\eta\le\epsilon .
$$
包括 $\tau=\epsilon/4,\ \eta=\epsilon/(2-\epsilon)$。令 $w_n=X^nY^{2n}X^n,\ T=nh$，总长 $4T$。记 $(g,K)$ 为该词的[上下剖面](../armmotion/growth.md#一张宽度下的剖面条件)，写 $I(g,K)$ 为相对平直对 $(0,a)$ 的有号费用，只用共同退让及相减定义。若 $F$ 是任一满足
$$
       0\le F\le a/16,\qquad
       \operatorname{Lip}(F)\le1,\qquad
       \operatorname{supp}F\subset[T/2,3T/2]
$$
的函数，则
$$
 \boxed{\qquad
    0\le \limsup_{n\to\infty}\sup_F
        \frac{I(g+F,K)-I(g,K)}{4nh}
                         \le C\,\frac{\sqrt\epsilon}{a}.
       \qquad}                                                    \tag{1}
$$
常数绝对，先固定半径、步长、速度及肩部。特别对一枚横向支撑在 $[-B,B]$ 内的非负帐篷 $f$，若高度不超过 $R/8$、斜率绝对值不超过一，可把它移到 $x_+(ih)$ 的任意多个中心相加，只需 $n/3\le i\le 2n/3$ 且各份内部支撑区间互不相交。实有 $x_+(ih)=(2-\epsilon)ih$，$T$ 充分大时均在上述范围内。总和的 Lipschitz 常数仍至多一。

## 交叉增量留下的两项

沿用[单侧费用 (1)](../screening/rail.md#剖面和结论)的 $U_g,V_K,Z$。两端尾片 $Z$ 始终参加读数。$F$ 增高后，原全局间隔 $a$ 仍至少有 $15a/16$，故两对均有肩。对任一支在 $(0,4T)$ 内紧段上的非负 Lipschitz 函数 $H$，
$$
 \begin{aligned}
  I(g+F,K)-I(g,K)
       &=c(U_g,U_{g+F};V_K\vee Z)\\
       &\le c(U_g,U_{g+F};V_{K+H}\vee Z)
                 +c(V_{K+H},V_K;U_{g+F}\vee Z).                    \tag{2}
 \end{aligned}
$$
这是[有帽交叉增量 (2)](../armmotion/balance.md#四个端点)，舍去了非负的 $c(V_{K+H},V_K;U_g\vee Z)$。各项的有限性也由所引单侧费用给出。

令 $x_\pm(p)=p\pm R b(p)$，轨道在区间外延成恒等。按[两点精确间隔 (3)](../armmotion/period.md#两个标记之间的精确间隔)，
$$
              K(x_-(r))-g(x_+(p))
                     +(x_+(p)-x_-(r))^2/a
                      \ \ge\ a+\eta^2(p-r)^2/a .                    \tag{3}
$$
延长后两支导数仍在 $[\eta,2]$，故同一积分也覆盖区间外。对 $p\in[0,T]$，
$$
           |x_+(p)-(2-\epsilon)p|,\quad
           |x_-(p)-\epsilon p|\le 2h .
$$
因为在每一步的两个端点等号误差为零。这说明对 $x_+(p)$ 在首段中央的改动，要付的下侧费用可以只支在长度 $\epsilon T$ 的区间。

## 下侧逐档退让

固定整数 $J\ge1$。取 $s_j=a4^j,\ D_j=a2^j$，$j=0,\ldots,J-1$。令 $\psi_j$ 为 $[0,1]$ 值的折线函数，支在 $(1/20,19/20)$ 内，均在 $[1/8,7/8]$ 为一，且 $\psi_{j-1}$ 在 $\operatorname{supp}\psi_j$ 一邻域内为一。有限层嵌入总可取到，斜率允许依赖 $J$。取
$$
     H_j(y)=\sum_{\ell<j}s_\ell\psi_\ell(y/(\epsilon T)),
                \qquad H=H_J .
$$
估计 (2) 末项。在从 $K+H_j$ 到 $K+H_{j+1}$ 的第 $j$ 档，用[余量条件](../armmotion/growth.md#一张宽度下的剖面条件)检验交换后的上侧 $a-K-H_j$，对面为 $a-g-F$，取
$$
                    s=s_j,\qquad \rho=\sqrt\eta\,D_j.
$$
以下 $T$ 充分大，可以依赖固定的 $J,h,\epsilon,a$。

* 切向条件用 $2B=-K'(x)$，原二阶余量至多 $2(y-x)^2/(a\eta)$，见[原剖面估计](../armmotion/growth.md#一张宽度下的剖面条件)。先前的 $H_j$ 的 Lipschitz 常数趋零，至多 $s_j/\rho$。
* 在支撑的 $\rho/128$ 邻域，$j=0$ 直接用 $15a/16$。$j\ge1$ 时 $H_j\ge s_{j-1}=s_j/4$，故对面间隔也足够。两尾的条件用相同间隔中的对面点 $0,4T$。这两处 $g+F=0$，左尾有 $q+(z-y)^2/q\ge a+y^2/a$，右尾取 $4T$，见[尾部不等式](../screening/rail.md#剖面和结论)。
* 对尾部 $q\le\rho^2/(128s_j)=a\eta/128$，利用两端 $K'=0$，有 $|B|\le 2\min(x,4T-x)/(a\eta)$，故 $|B|q\le |z-x|/64$。支撑离端点至少 $\epsilon T/20$，从而 $|z-x+Bq|\ge\rho/128$。由于 $a-K(z)-H_j(z)=0$，低尾的第二式左端至多
  $$
         q+2(z-x)^2/(a\eta)+(s_j/\rho)|z-x|
                      \le128s_j(1+((z-x+Bq)/\rho)^2).
  $$

每一档的积分至多 $s_j\epsilon T$。按单侧费用和同一测试端的链式相加，
$$
         c(V_{K+H},V_K;U_{g+F}\vee Z)
              \le C\epsilon T\sum_{j<J}
                                \frac1{\sqrt\eta\,D_j}
              \le C'\,\frac{\sqrt\epsilon\,T}{a}.                  \tag{4}
$$
上界与档数无关。

## 上侧一次计费

在 $g+F$ 的实际改动支撑上检验同一余量，对面为 $K+H$，取 $s=s_{J-1}$、$\rho=\sqrt{as}$。注意这里不损失 $\sqrt\eta$。对 $T/2\le x\le3T/2$ 取 $2B=g'(x)$，有
$$
                  |g(y)-g(x)-2B(y-x)|\le32(y-x)^2/a .
$$
事实上 $|y-x|<T/4$ 时全在首段，$x_+'\ge1$，故 $|g''|\le 2/R$ 几乎处处。其余用全程 $|g'|\le 2T/R$。加上 $F$ 所付的线性误差至多 $|y-x|$，而 $s/\rho\ge1$。

若 $|y-x|\le\rho/128$，令 $y=x_+(p)$，则充分大的 $T$ 有 $T/5\le p\le 5T/6$。若 $|r-p|\le T/48$，则 $r$ 在首段且
$$
                      \epsilon T/8\le x_-(r)\le7\epsilon T/8 ,
$$
故 $H(x_-(r))\ge s$。若 $|r-p|>T/48$，由 (3) 有额外间隔至少 $\eta^2 T^2/(48^2a)$，也超过 $s$。这给出对面间隔及以两端点计算的尾部间隔。对 $q\le a/128$ 的低尾，$|B|q\le T/64\le|z-x|/32$，仍有 $|z-x+Bq|\ge\rho/128$。第二式左端至多 $q+32(z-x)^2/a$，用 $s\ge a$ 即得所需上界。

由单侧费用及 $\int F\le aT/16$，
$$
             c(U_g,U_{g+F};V_{K+H}\vee Z)
                  \le C\,\frac{T}{a}\,2^{-3(J-1)} .                \tag{5}
$$
先送 $n\to\infty$，再令 $J\to\infty$，由 (2)、(4)、(5) 得 (1)。

这一估计只把改动后的有号费用与原有号费用比较。不需改动后再有运动臂的几何等式，也不需使每个帐篷的横宽随速度缩小。
