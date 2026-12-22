# 牛顿磁场强制的角流谱下界

**研究推导，待复核。** 三维最近邻临界单位球面模型，任意固定整数 $N\ge2$。在[平面磁窗输入](projection.md#磁窗输入)的任一尺度列上，只需要求该页用到的平面二、四点收敛。取真实弧度角流，$C_J(n)=-E[j_0(0)j_0(ne_0)]$，
$U(n)=E[j_1(0)j_1(ne_0)]$。本页给分离核、向内各尺度的加权和及横向频率的结论。比较[XY 的自由流下界](../../ward/current-bound.md)和[真空角流质量](../contact/pair.md)，这里没有用有源流高矩、逐面定号或双份合图。

## 可容许的历史增长

设有 $0<\delta<2$ 使
$$
          H_R(\delta)=\sup_{1\le n\le R}(n/R)^\delta n^4 C_J(n)
                           \quad\text{沿当前列有界}.                 \tag{1}
$$
则[正时间质量](mass.md#法向分量)的每个聚点在整个有限质量轴满足
$$
           \boxed{\qquad d\rho(M)\ge \frac{dM}{8\pi} .\qquad}        \tag{2}
$$
而且每个固定 $t>0$ 有
$$
  \boxed{\qquad
       \liminf_R R^4\min\{C_J(\lceil tR\rceil),U(\lceil tR\rceil)\}
                           \ge \frac{1}{8\pi^2t^4}.
       \qquad}                                                      \tag{3}
$$
此处 $H_R$ 只读取**法向**单键的历史，不包含横向谱的二次接触项。

取[磁投影](projection.md)中 $d_R=1$。在两腿分别为颜色 $1,2$ 的层，按该页 (2)–(4)，投影的能量谱对任意非负紧支连续 $\varphi$ 给
$$
 \frac14\iint |\widehat\xi(p+q)|^2
       \frac{(|p|-|q|)^2}{|p||q|}
             \varphi(|p|+|q|)\frac{d^2p\,d^2q}{(2\pi)^4}
                  \ \le\ \int\varphi(E)\,d\lambda_\xi(E).
                                                                    \tag{4}
$$
两颜色正交，故直接用两个单粒子空间的张量积，没有对称乘数。两个磁振幅在除回范数时抵消。与[有限质量投影](../contact/pair.md#从任意时刻线性组合读取)相同，(4) 比较每个总动量处的两份正测度。具体地，用任意复光滑紧支窗使 $|\widehat\xi|^2$ 集中于固定非零动量 $k$。右边由[反射谱 (3)](mass.md#缝流的反射谱)给
$\int |k|^2\varphi(\Lambda_M)/(2\Lambda_M)\,d\rho(M)$。两侧动量密度在 $k\ne0$ 连续，左边也可由下列计算看出。

将 $k$ 沿首轴放置，$a=|k|$。在 $p+q=k$ 下设
$$
        p=\tfrac a2(1+\cosh u\cos\theta,\ \sinh u\sin\theta),
                  \quad u>0,\quad 0\le\theta<2\pi .
$$
由 $|p|+|q|=a\cosh u,\ |p|-|q|=a\cos\theta$ 和
$d^2p=|p||q|\,du\,d\theta$，左边的动量密度为
$$
        \frac{a^2}{16\pi}\int_0^\infty\varphi(a\cosh u)\,du
          =\int_0^\infty
             \frac{a^2\varphi(\Lambda_M)}{2\Lambda_M}\frac{dM}{8\pi}.
$$
故 (2) 成立。代入[法向公式 (1)](mass.md#法向分量)即得 (3) 的法向部分。切向部分由同一壳的 $k_1^2+M^2$ 分量，按极角平均得到
$$
      C_{11}(t,0)=\frac1{4\pi t^3}
                 \int(1+Mt+M^2t^2)e^{-Mt}\,d\rho(M),
$$
给出同一常数。离零紧性保证沿原尺度列的下极限。

## 不要求历史上界的量

在相同磁窗输入下，任意 $0<\delta<2$ 有
$$
 \boxed{\quad
     \liminf_R R^{-\delta}\sum_{1\le n\le R} n^{3+\delta} C_J(n)
                   \ge\frac{1}{8\pi^2\delta}.
       \quad}                                                       \tag{5}
$$
若左边有限，取趋于下极限的子列。每个 $n$ 在 $[n/2,n]$ 的贡献控制 $(n/R)^\delta n^4 C_J(n)$，因为 $C_J$ 不增。因此这条子列满足 (1)。取离零子列紧极限，先在 $[\epsilon,1]$ 求 Riemann 和，用 (3) 后送 $\epsilon\downarrow0$ 即得 (5)。同理，若某个固定 $t>0$ 的 (3) 左侧在一列上低于所给常数一个固定量，则在这条列上**每个** $\delta<2$ 的 (1) 都趋于无穷。

置
$$
       K_{ij}(x)=\frac{2\beta_*}{N} E[s_0\cdot s_{e_0}]
                     \mathbf1_{\{i=j,x=0\}}-E[j_i(0)j_j(x)] ,
       \qquad b(R)=\widehat K_{00}(0,1/R,0)+2-2\cos(1/R).
$$
用键中点 Fourier 规范，$b(R)$ 与二荷尺度 $b_R$ 无关。还有
$$
                    \boxed{\ \liminf_R R b(R)\ge 1/16.\ }          \tag{6}
$$

说明谱上界的适用性。沿 $Y_R=R b(R)$ 有界的任一列，
$H_R(1)\lesssim 1$。确实[角流谱 (7)、(8)、(11)](../../ward/step.md#从平面绝对和到各向点态上界)中的
$$
        C_J(n)\lesssim n^{-3} b(n),\qquad
        b(n)\lesssim (R/n)^2 b(R)\quad(1\le n\le R)
$$
两项对于一般 $N$ 保持。这里使用的是该页 (8) 的**第二项**，没有使用 XY 的折叠平面和。具体地，$K$ 非负有界、无散度、离零三次上界由[任意分量的验证](../../ward/density.md#任意固定分量数时的必要条件)给出；正转移及空带差分同[短距估计 (3)](history.md#有限负能量矩)。切向偶反射给轴向谱关于 $2-2\cos t$ 的非负递增凹性。两个切向变量分别单调，面对角反射比较相等的两个横频与单轴的双频，另一原像离零光滑，只付 $O(t^2)$。故有
$\|\widehat K(p)\|\lesssim b(n)(1+n^2|p|^2)$。最后按所链原页的平滑单键和空带差分吸收法即得 $C_J(n)$ 上界。这些步骤唯一规范变化是接触常数。两个半整数层连续的缝关于公共整层反射为负，故 $K_{00}$ 在固定横频处的所有时间 Fourier 系数非负。零步由谱非负给出。

若 (6) 左边有限，取 $Y_R$ 趋于该值 $Y$ 的子列。在单位轴附近先测复切向窗 $\xi$。用
$\xi_R^\wedge(k)=R^{-2}\sum_z \xi(z/R)e^{-ik\cdot z/R}$。
依时间系数非负，(2) 的质量公式给
$$
 \begin{aligned}
 \liminf_R R\int_{[-\pi R,\pi R]^2}
       \widehat K_{00}(0,k/R)|\xi_R^\wedge(k)|^2\frac{d^2k}{(2\pi)^2}
 &\ge \liminf_R\frac2R\sum_{n\ge1}D_R(n,\xi)\\
 &\ge \int|\widehat\xi(k)|^2\frac{|k|}{16}\frac{d^2k}{(2\pi)^2}.
 \end{aligned}
$$
最后一步先截正时间再放开，使用
$\int_0^\infty |k|^2(|k|^2+M^2)^{-1}dM/(8\pi)=|k|/16$。正时间以外的接触只会增大左侧。按[单位动量集中](../../ward/current-bound.md#横向谱的常数)，先固定窗取格距极限，再让 Fourier 质量集中到 $(1,0)$。二次多项式界控制尾部，单位轴附近由轴向凹性和面对角比较给出 $Y+o(1)$ 的上界。于是 $Y\ge1/16$。

这些下界均沿牛顿磁场列，不是对全部整数半径的断言。若角流在相应单位下发散，(6) 自然成立；(1) 对 (2)、(3) 的作用是给出分离核上的紧性和缝流能量的固定负矩上界。
