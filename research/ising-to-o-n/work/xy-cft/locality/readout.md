# 总信号方差有界的任意多份高斯报告

**条件定理，研究推导待复核。** 沿用[协方差单位球上的紧性](compact.md)的三维临界自由 XY 磁极限、标准柱曲率、伸缩协变及 $1/2<\Delta<3/2$。取固定有界开球 $D$，所有实磁窗均在 $\mathcal H(D)$。先取任意有限个光滑窗 $f_i$，$1\le i\le d$，读
$$
      Y_i=\Phi(f_i)+N_i,\qquad
      F u=\sum_i u_i f_i,\qquad
      C=F^* F,\qquad \operatorname{Tr} C\le A<\infty ,
$$
其中 $N_i$ 为独立标准高斯，独立于磁场。$C$ 为真信号协方差。相对于标准高斯 $\gamma_d$，$Y$ 的密度及其沿 $K_e$ 的导数写为 $p_F,\dot p_F$。只移动信号，按[特殊共形速度](covariant.md)加入场权。记
$$
                    \mathcal J(F)=\int |\dot p_F|^2/p_F\,d\gamma_d .
$$
则 $\mathcal J(F)$ 有只依赖 $A,D$ 和场的有限上界。若一列这样的报告满足
$$
             \forall f\in\mathcal H(D),\qquad
                        \sum_i|\langle f,f_i\rangle_{\mathcal H}|^2\to0,
                                                                      \tag{1}
$$
则
$$
                      \boxed{\qquad\mathcal J(F)\to0 .\qquad}      \tag{2}
$$
报告数可任意增长。特别地，任取 $P_m$ 为强收敛到恒等的有限秩正交投影，在同一个总方差预算 $A$ 下把全部 $f_i$ 限制在 $\ker P_m$ 中，Fisher 信息的上确界趋零。对全部报告施以任意共同的与变形无关的处理，得分改成条件均值，仍有 (2)。以上包括协方差范数闭包中的窗，如下构造导数。

## 复源的变分

令 $\chi(f)=E e^{i\Phi(f)}$，$f$ 可为复化的窗。记 $B(f)=\mathcal D_{K_e}\chi(f)$。由[特征函数 (5)](compact.md#特征函数)，若 $g_j$ 有界且弱趋零，$h_j$ 在范数中收敛，则
$$
 \begin{aligned}
      \chi(h_j+g_j)-\chi(h_j)\chi(g_j)&\to0,\\
        B(h_j+g_j)-B(h_j)\chi(g_j)&\to0 .                           \tag{3}
 \end{aligned}
$$
复窗只须分别展开实虚部再用[矩及变分的有界性](covariant.md)，在有界集上的一致连续性也由这些幂级数得到。

按[单轴分解](covariant.md#减去相似速度)把 $B$ 写成固定有限个一参数导数之和。每个变形记为 $\chi_t$，实 $t$ 时取单轴推前或把窗乘以 $1+t m$，其中 $m$ 为固定光滑紧支乘子。对实窗 $a,b$，在统一复盘 $|t|\le c$ 内有
$$
           |\chi_t(a+i b)|\le C_0
                     \exp(C_0\|b\|_{\mathcal H}^2+
                                  C_0|t|^2\|a\|_{\mathcal H}^2).    \tag{4}
$$
在单轴推前时，第二个指数项可去掉。确实在[联合解析性](covariant.md#一根轴上的联合解析性)中将 $w f$ 换为 $a+w b$，实 $w$ 的共同上界仍为一；实 $t$ 时的增长只用虚部。取 $w=i$ 即得。复 $t$ 延拓在 $a+i b$ 上全纯，因为构造所用的每项 Fourier 系数在任意有限组复幅度中整，收敛在紧集上一致。乘子变形直接使用真协方差型亚高斯及乘子范数界。

## 与维数无关的密度上盖

对每一项的报告密度，写 $p_t$ 为其延拓。固定 $y\in\mathbb R^d$，对任一 $v\in\mathbb R^d$ 有
$$
    p_t(y)=\exp\big(\tfrac12|y-v|^2\big)
             E_U\left[e^{-i U\cdot(y-v)}
                      \chi_t(F U-iF v)\right],\qquad U\sim\gamma_d .
                                                                     \tag{5}
$$
实 $t$ 时用高斯 Fourier 积分或在每个确定信号值下直接代入即可。令复盘半径缩至只依赖 $A,D$ 和场的一个固定正值，使
$$
                E_U\exp(C_0 |t|^2\|F U\|_{\mathcal H}^2)\le C_A .
$$
确实高斯积分是 $I-2C_0 |t|^2 C$ 的行列式负半次幂，$\operatorname{Tr}C\le A$。于是由 (4)，(5) 给出全纯延拓且与 $v$ 无关。优化
$\tfrac12|y-v|^2+C_0\langle v,Cv\rangle$
得到
$$
         |p_t(y)|\le C_A W_C(y),\qquad
   W_C(y)=\exp\!\left(\tfrac12\big\langle y,
                                 (I-(I+2C_0 C)^{-1})y\big\rangle\right).
                                                                     \tag{6}
$$
存在 $\eta_A>0$ 使 $\|W_C\|_{1+\eta_A,\gamma_d}\le C_A$。对每个特征值 $\lambda$，指数中对应的二次型系数 $2C_0\lambda/(1+2C_0\lambda)$ 与一留有固定间隙，且这些系数的和至多 $2C_0 A$。仍用高斯行列式即可。

由 (6) 的 Cauchy 导数估计及实轴上的非负性，有
$$
           p_F\ge e^{-A/2},\qquad
                 |\dot p_F|^2/p_F\le C_A W_C .                      \tag{7}
$$
第一项直接对 $p_F(y)=E\exp(y\cdot X-|X|^2/2)$ 取 Jensen，$X$ 为信号。第二项先对每个实参数的密度用 $|p'_0|^2\le C_A W_C p_0$，即沿下降方向作小步 Taylor，见[非负曲线 (5)](fisher.md#逐样本取平方根)，再将固定各项求和。对非光滑的窗可按 (5) 及 (4) 取延拓的导数。光滑窗时它与所有窗同时替换一枚为 $\mathcal L_{K_e} f_i$ 所得的真实导数一致；这一点由密度对实参数微分、乘子及推前的链式法则给出。

## 无固定方向的表

在 (5) 取 $v=y$，得
$$
                \dot p_F(y)=E_U B(F U-i F y).                       \tag{8}
$$
由 (4) 的 Cauchy 估计，对 $\|F y\|\le M$ 的 $y$，(8) 中被积项关于 $U$ 有统一的二阶矩界，先把所用的复盘再缩小一倍即可。

取独立标准高斯 $U,Y$，这里 $Y$ 仅作参考测度的变量。二阶矩给 $\|F U-i F Y\|$ 依概率有界。由 (1)，它在每个固定方向上的投影依概率趋零。于是 (3) 给
$B(F U-i F Y)\to0$
依概率成立。确实先限在固定范数球上；此球的弱拓扑由可数稠密方向的配对给出度量，且 (3) 在零点给出弱连续性。再让范数半径趋于无穷。由上一段的二阶界，在 $\{\|F Y\|\le M\}$ 上可将该小量传给 (8) 的条件期望，故 $\dot p_F(Y)\to0$ 依概率成立。由 (7) 的正下界和一致可积性，得到 (2)。

对 $\ker P_m$ 上任一允许窗表，有
$$
               \|F^* f\|^2\le A\|(1-P_m)f\|^2\to0 ,
$$
于是上确界的结论也成立。这里未处理总信号方差本身趋于无穷的表。
