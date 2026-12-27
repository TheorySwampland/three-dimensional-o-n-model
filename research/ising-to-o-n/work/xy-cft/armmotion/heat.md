# 双时向解析与热探针的模矩

**研究推导，待复核。** 任一方差单位磁聚点，不用 W 或角等式。以下推导用[物理网](boost.md)的平移谱锥、局域性和 Tomita 图。与 Ising 的[高阶盘界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Domain/HigherDiamond.lean)用途相同。两根正时向足以在任意两个实平移之间传递所需的指数尾。

设 $D(T,a)$ 是下尖 $(T,0)$、上尖 $(T+a,0)$ 的开双锥，$D_\rho=D(-\rho,2\rho)$。记 $\Omega$ 为真空，$\mathcal F$ 为物理网，$H$ 为时间平移正生成元，$K_M=-(2\pi)^{-1}\log\Delta_M$。区域作下标时自动取其物理代数。取
$$
        (\xi,\xi^\sharp)\in
        \overline{\{(A\Omega,A^*\Omega):A\in\mathcal F(D_\rho)\}},
               \qquad B=\|\xi\|+\|\xi^\sharp\| .
$$
两向量可为复数。记 $\eta_u=e^{-uH}\xi$。对每个 $u>0$，有以下两项。

* 任意 $T\in\mathbb R,\ a>2\rho$ 及任意空间平移的盘，$\eta_u$ 是其 $K$ 的解析向量。
* 对[全部截锥](moment.md) $C(c)$ 作任意 Poincaré 变换，$\eta_u$ 的模对数绝对一阶矩均有限。也可用反时间方向的截锥。

特别，探针本身无须留在待测的双锥或截锥内部。若 $\xi$ 对 $H$ 光滑，上述两项在 $u=0$ 仍成立，第一项改为**光滑**向量。对盘的具体高阶界见 (3)。

## 两张实开片

设 $M$ 标准，存在两份非空实平移开集 $V_1,V_2$，使得
$$
     \mathcal F(D_\rho+b)\subset M\quad (b\in V_1),\qquad
     \mathcal F(D_\rho+b)\subset M'\quad (b\in V_2).
$$
令 $E_n^+,E_n^-$ 为 $K_M$ 在 $[n,\infty),(-\infty,-n]$ 的谱投影，$n\ge1$。则
$$
       \|E_n^- U(b)\xi\|\le e^{-\pi n} B\quad(b\in V_1),
       \qquad
       \|E_n^+ U(b)\xi\|\le e^{-\pi n} B\quad(b\in V_2).
$$
第一式用 $\|\Delta_M^{1/2}U(b)\xi\|=\|\xi^\sharp\|$，第二式用 $\Delta_{M'}=\Delta_M^{-1}$。

给定长度 $h>0$。若每个 $V_i$ 含一只半径 $\delta h$、中心到原点距离至多 $Ch$ 的欧氏球，则有 $\gamma=\gamma(\delta,C)>0$ 使
$$
       \boxed{\quad
           \|E_n^\pm \eta_u\|
              \le B\exp\{-\gamma n\min((u/h)^2,(h/u)^2)\}
                      \qquad (u>0).
            \quad}                                                  \tag{1}
$$
对每个球心 $b=(b_0,b_x)$，各自选择单位空间方向 $e$ 平行于 $b_x$，零向量时任取。令 $a_\pm=(1,\pm e/2)$。则 $b=r_+a_++r_-a_-$，其中 $|r_\pm|\le 2Ch$，且两根系数各在 $r_\pm$ 的某个共同半宽 $c\delta h$ 的区间中变动仍落在相应球内。用谱锥，
$$
         (w_+,w_-)\ \longmapsto\,
         E_n^\pm U(w_+a_+)U(w_-a_-)\xi
$$
在两上半平面分别解析，连续到实边，有界于 $B$。在两实区间的积上有更小的界 $e^{-\pi n}B$。与任意单位向量配对，两次使用上半平面的两常数定理，得到在 $(iu/2,iu/2)$ 处的界 $B e^{-\pi n\omega_+\omega_-}$。这里 $\omega_\pm$ 是从 $iu/2$ 读各自实区间的 Poisson 质量。由核的显式公式二者都至少 $c_{\delta,C}\min(u/h,h/u)$。这就给出 (1)，只在实开片上用过 Tomita 图。

## 直到实轴

若 $\xi\in\bigcap_m\operatorname{Dom}H^m$，记
$$
                    B_j=B+\|(hH)^j\xi\| .
$$
对任意正整数 $j$，一致地有
$$
          \sup_{0\le u\le h}\|E_n^\pm \eta_u\|
                               \le C_{j,\delta,C}n^{-j/3}B_j .       \tag{2}
$$
确实取 $r=h n^{-1/3}$，用
$$
    \eta_u=\sum_{\ell=1}^j(-1)^{\ell+1}{j\choose\ell}\eta_{u+\ell r}
                      +e^{-uH}(1-e^{-rH})^j\xi .
$$
余项至多 $n^{-j/3}\|(hH)^j\xi\|$，每个热项按 (1) 投影后至多 $B e^{-c_j n^{1/3}}$，常数也可依赖两片参数。按二进谱段求和，任意 $m\ge0$ 及整数 $j>3m$ 得
$$
     \boxed{\quad
       \sup_{0\le u\le h}\||K_M|^m\eta_u\|
                    \le C_{m,j,\delta,C} B_j,\qquad
       |K_M|^m\eta_u\longrightarrow |K_M|^m\xi\quad(u\downarrow0).
       \quad}                                                       \tag{3}
$$
最后的收敛先取有限谱段，再用同一尾和。对任意 $D(T,a)$，只要 $a>2\rho$，就有上述两张开片，分别把源窗移入盘内和移到远类空外。特别，$\rho=5h$，盘半径 $40h$、中心时刻 $\pm20h$、中心空间坐标零时，(1)–(3) 的常数与 $h$ 无关。

## 任意锚点

对标准楔 $W_0$ 和充分小 $\lambda_0>0$ 的[抛物线切口](moment.md#两根生成元的共同形式域) $W_{\lambda_0}$，也能把整只源窗平移入内，且二者的共同类空补含有另一份平移后的源窗。将这对切口一起作预先给定的 Lorentz 变换和基点平移也可，只须按变换后的源窗大小选 $\lambda_0$。因此对 $\eta=\eta_u$，或在实轴光滑时对 $\eta=\xi$，有
$$
         |K_0|[\eta]+|K_{\lambda_0}|[\eta]<\infty,\qquad
                            P[\eta]<\infty .
$$
最后一项用任一固定光向动量都由 $H$ 的常数倍上盖。由[平方差积分及双向搬运](moment.md#沿另一光方向搬运二次矩)，得
$$
            Q[T(r)\eta]^{1/2}\le Q[\eta]^{1/2}
                              +|r|P[\eta]^{1/2}<\infty
                              \quad(r\in\mathbb R).
$$
相应的 $|K_0|[T(r)\eta]$ 仍有限，故可在任意 $\lambda>0$ 上用同一切口公式，特别允许 $r=1/\lambda$。这给出所有截锥的绝对一阶矩。反时间方向的切口可先在坐标上取反时间，再用相同的图包含与谱公式，或用物理时间反演及 $H$ 不变。对紧的参数族且 $\lambda$ 远离零，实开片可在有限个邻域中共用，故上界可取一致。

若一般开区的物理代数含上述一盘又包含于上述一份截锥或楔内，则其模对数的绝对一阶矩同样有限，由[两半分别单调](moment.md#沿另一光方向搬运二次矩)。此推论只要求盘的半径严格大于源窗半径，无须把 $\eta_u$ 当作局部向量。
