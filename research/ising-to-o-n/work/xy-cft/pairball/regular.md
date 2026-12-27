# 在全部仿射子球上相位确定且对保球群一致连续的读数

**研究推导，待复核。** 用[子球相位](phase.md)的记号。$p_t$ 是 $p_{\exp t}$ 改用对数尺度，也可预先作球心旋转平均。$B_N,Z_N$ 分别是 $0<t<N$ 上的概率平均和乘 $e^{i\omega t}$ 的调制平均，均用 $\rho$ 图。下文另用[不变角上的对数半径估计](../fixed/clock.md)，以便把一枚保球不变的有界读数作为出发点。$\mathsf G=SO_0(3,1)$，$U_g f(x)=f(g^{-1}x)$。读数都在这份保测作用中使用。

## 结论

记 $b=(z,r)$ 为仿射球 $w\mapsto z+rw$，$|z|+r<1$，$r>0$。$J_b$ 是[正嵌入](../fixed/weight.md#任意子球及推进)，$K_b=r^{-3}J_b$ 仍保正，但一般不保常数。对每个 $\epsilon>0$，可取 $\delta>0$ 使每个 $|\omega|\le\delta$ 都有一列可测复函数 $V_N$ 满足
$$
 \boxed{\begin{aligned}
       & |V_N|\le 1,\qquad
         \liminf_{N\to\infty}\Re\int\overline{Z_N} V_N\,d\rho
                                                   \ge1-\epsilon,\\
       &\lim_{N\to\infty}\int B_N(x)\,d\rho(x)
              \int K_b(x,dy)\,
                |V_N(x)-r^{-i\omega} V_N(y)|^2=0 .
 \end{aligned}}                                                     \tag{1}
$$
第二式对 $b$ 的任一紧集一致。还可同时使每个紧集 $E\subset\mathsf G$ 满足
$$
 \boxed{\quad
        \lim_{g\to1}\sup_{N,\ k\in E}
          \int U_k B_N\, |U_g V_N-V_N|^2\,d\rho=0 .
       \quad}                                                       \tag{2}
$$
如同[原相位 (4)](phase.md#两种球心的平方损失)，(1) 的第二式按有限分割的正核积分即可。(2) 控制读数，未设 $U_g B_N$ 与 $B_N$ 有一致的绝对连续性。误差允许随 $\epsilon$ 先固定所用的频率段。

## 一次随机分割

记 $B$ 是单位开球，$\kappa=|B|$。在全部严格内球的参数域 $\mathcal B$ 上，取一份概率 $\alpha$，与四维 Lebesgue 测度等价，并满足
$$
                       \int_{\mathcal B} K_b 1\,d\alpha(b)=1 .       \tag{3}
$$
给出构造。先抽一只参数在 $\mathcal B$ 处处正密度的球。余下开集分成可数个闭包严格内含、内部互离的二进立方体，略去零体积的网格边界。可取最大的允许立方体，所用条件可由可数个距离比较判定。每只立方体在中心附近半径为边长 $1/16$ 的小球内随机取中心，半径随机取为边长的 $1/8$ 至 $1/4$，均用连续密度。在每只立方体里移走这只闭球后继续同样操作。每一轮保留的体积至多是前一轮乘某固定小于一的正数，故所有开球互离并覆盖几乎整个母球。用各球的体积分数 $r_i^3$ 加权其参数，再取随机平均，即得 $\alpha$。每枚球的参数在自身抽取前给定先前记录后有密度，第一只球即保证反向绝对连续。再对整份分割作独立的球心 Haar 旋转，故可同时令 $\alpha$ 在球心旋转下不变。

按子球体积公式，$J_b1=\kappa^{-1}\int_{B_r(z)}u_w\,d^3w$，在同一份分割上求和正好为一。由此得 (3)。特别对任意严格内球的非负参数积分，可在紧集上先用有界输入的二阶截断和强连续的球作用取可测版本，其余由单调极限得到。下面只需这份一阶分割律，不须把实际角样本上的所有子记录同时定义出来。

写
$$
             T_\omega f=\int r^{-i\omega}K_b f\,d\alpha(b).
$$
则 $T_0$ 保常数，$|T_\omega f|\le T_0|f|$。由 $K_b^*p_t=p_{t+\log r}$，
$$
 \begin{aligned}
      \left|\int B_N(T_0 f-f)d\rho\right|
           &\le d_N \|f\|_\infty,\\
      \left|\int \overline{Z_N}(T_\omega f-f)d\rho\right|
           &\le d_N\|f\|_\infty,\qquad
      d_N=\int (2\wedge(2|\log r|/N))\,d\alpha\to0 .
 \end{aligned}                                                       \tag{4}
$$
这里每枚 $K_b^*$ 都将 $B_N$ 送到一份概率。积分中先换对数尺度再切两个端段；不要求半径对数有一阶矩。

## 从平均分割恢复任意固定球

取[单个不变估计量](../fixed/clock.md) $\tau$，置 $\Phi=e^{i\omega \tau}$。因 $p_t d\rho$ 在不变事件域上的边缘恰为 $m_{e^t}d\sigma$，该文 (1) 或 (7) 的证明给出
$$
             \Re\int\overline{Z_N}\Phi\,d\rho\ge1-\epsilon
$$
对全部 $N$ 同时成立，只须频率段足够小。选 $m=m(N)\to\infty$ 且 $md_N\to0$，令
$$
              V_N=m^{-1}\sum_{i=1}^m T_\omega^i\Phi .
$$
因 $\alpha$ 球心旋转不变，$T_\omega$ 同这些旋转交换，所取 $V_N$ 均在球心旋转下不变。由 (3)–(4) 即得第一行 (1)。记其第二行的平方误差为 $D_N(b)$。有 $0\le D_N(b)\le4$，因 $K_b^* B_N$ 的质量为一，且
$$
 \begin{aligned}
     \int D_N(b)\,d\alpha(b)
       &=\int B_N\big(|V_N|^2+T_0|V_N|^2
                   -2\Re(\overline{V_N} T_\omega V_N)\big)\,d\rho\\
       &\le d_N+4/m .
 \end{aligned}                                                       \tag{5}
$$
这是用 $\|T_\omega V_N-V_N\|_\infty\le2/m$。所以 $D_N$ 在任一严格内紧集上的 Lebesgue 积分趋零，由 $\alpha$ 等价及共同上界即可。

任取 $b$，另在固定的一块严格内参数盒中按均匀概率抽 $c=(y,s)$。使用 $K_c K_b=K_{cb}$，相位因子逐项相乘。将 $V_N$ 在 $c$、$cb$ 两次传递的误差相减，用平方三角不等式，得到
$$
       D_N(b)\le 2D_N(cb)+2r^{-3}D_N(c)
                            +8 r^{-3}|\log s|/N .                   \tag{6}
$$
确实中间记录的边缘有 $K_c^* B_N$，同 $B_N$ 的一阶差至多 $2|\log s|/N$。末次核的总质量逐点至多 $r^{-3}$。对 $c$ 积分，$cb=(y+s z,sr)$ 关于 $c$ 的雅可比为 $r$。若 $b$ 留在严格内紧集，两处积分的密度共同有界、支撑也同在一份紧集内。故由 (5) 得 (1) 第二行的一致版本。

## 只平滑最外一只球

对任意 $n\ge1$，$T_\omega^n\Phi$ 由 $\alpha$ 独立取 $n$ 次仿射球的复合。对最外球记参数为 $b=(z,r)$，后面全部的复合记为 $c=(y,s)$，$n=1$ 时 $c$ 是恒等。于是所需统一估计的是
$$
         V_c=\int (rs)^{-i\omega}K_{bc}\Phi\,d\alpha(b),
                         \qquad bc=(z+r y,rs) .
$$
在角概率 $U_k B_N\,d\rho$ 中，对任一球 $d=(p,l)$ 有
$$
         \int U_k B_N\, K_d1\,d\rho
              =\frac{|k^{-1} B_l(p)|}{\kappa l^3}\le C_E
                    \qquad(k\in E).                                \tag{7}
$$
确实 $U_{k^{-1}}$ 将球内的 $u_w\,d^3w$ 按保球公式搬至像球，且 $\int u_w B_N d\rho=1$。因此在这些概率下，将 $\alpha$ 的密度换成任一光滑紧支密度，$V_c$ 的一阶改动至多为常数乘密度的一阶误差。对 $U_g V_c$ 也一样，只须允许 $k$ 在稍大紧集中变化。这里没有逐点估计任意一只极小球的归一核。

现在固定最外参数的一份光滑紧支密度 $b\mapsto\varphi(b)$。因 $\Phi$ 是整份保球群的不变函数，$U_gJ_{bc}\Phi$ 等于 $J_{\tilde b c}\Phi$，其中 $\tilde b c$ 是把 $bc$ 表示的球用 $g$ 变换后的球。确实两份嵌入只差右侧的一枚保球酉，见[球的分解](../pulse/orbit.md#一次远距离热步怎样搬动全群平均)。
具体地，记 $g$ 将 $B_l(p)$ 送到球心 $p'$、半径 $l'$，置
$$
         (p,l)=(z+r y,rs),\qquad
                  \tilde r=r(l'/l),\qquad
                  \tilde z=p'-\tilde r y .
$$
则 $b\mapsto\tilde b$ 随 $g\to1$ 在 $\varphi$ 支撑的一份紧邻域上按 $C^1$ 趋向恒等，且对全部 $c$ 一致，包括 $s\downarrow0$。这里 $p'$ 和 $l'/l$ 在 $l=0$ 有光滑延拓。可把 $p'$ 写为 $B_l(p)$ 上以 $|\det Dg|$ 加权的 $g$ 的均值，而 $(l'/l)^3$ 是 $|\det Dg|$ 在原球上的均值。先换到单位球求积分即得所需延拓。这还说明 $\tilde b$ 仍在一份严格内紧集。可先取凸的紧内邻域，因为 $\mathcal B$ 是凸集；此时上述变换对充分小的 $g$ 是一一的，其逆雅可比一致趋于一。

在 $U_g V_c$ 的光滑版本中作这份换元，原归一与新归一只差 $(\tilde r/r)^{3+i\omega}$，一致趋于一。所得密度与 $\varphi$ 的一阶差一致趋零。因此 (7) 给出 $U_g V_c-V_c$ 在所用概率下的一阶小量，对所有 $c,N,k$ 一致。再以光滑紧支函数一阶逼近 $\alpha$ 的密度，即得原版本。对其余球作概率平均，再对 $n$ 作平均。最后用 $|V_N|\le1$ 从一阶得到 (2)。

任一固定子球可以用外层复合从 (5) 读回；最外球心和半径都具有密度，使深层复合的读数仍有共同的保球群连续性。未由 (2) 推断这些读数在保球群下不变。
