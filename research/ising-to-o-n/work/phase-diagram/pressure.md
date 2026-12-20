# Q1　缩放投影的无条件随机序在深低温会反向

令 $N\ge3$，$P$ 是任意秩 $1\le r<N$ 的正交投影，$U_x=\beta|Ps_x|^2$。对任意固定 $\lambda>1$，每个充分大的 $\beta$ 都可取 $\epsilon>0$，使充分大的立方盒 $B$ 上
$$
 \boxed{\quad
  \Pr_{\lambda\beta}(U_x\le\epsilon\ \forall x\in B)>
  \Pr_{\beta}(U_x\le\epsilon\ \forall x\in B).
 \quad}                                                              \tag{1}
$$
两侧 $U$ 都按本侧的逆温度缩放。这对任意两侧 Gibbs 态成立，也可用充分大的周期体积。检验的是下降事件，故排除了这些投影场随逆温增大的整体随机递增。与[单点条件反例](conditional.md)相比，无需固定其余振幅。所用温度在已知有序区内，不是 Q1 的反例。

## 一　低温压强的首个幂次修正

写 $p_q(\beta)$ 为 $q$ 分量球面概率先验下的每点对数配分极限，这里自变量直接是逆温度。取 $d=q-1$，$\Delta$ 为正的最近邻格点 Laplace 算子，$\lambda_0(k)=6-2\sum_i\cos k_i$，频率积分用概率 Haar 测度。证明
$$
 \begin{split}
 p_q(\beta)&=3\beta-\frac d2\log\beta+A_q+
                    \frac{d}{24\beta}+o(\beta^{-1}),\\
 A_q&=\frac d2\log(2\pi)-\log |S^d|
                      -\frac d2\int\log\lambda_0(k)\,dk .
 \end{split}                                                         \tag{2}
$$
$q=1$ 时全同号给下界，异号边集合确定自旋至多差一次整体翻转，额外上界误差至多 $3\log(1+e^{-2\beta})$。以下取 $d\ge1$。

用按低温缩放的球极投影坐标 $p_x\in\mathbb R^d$，
$$
 v_x=\frac{|p_x|^2}{4\beta},\qquad
 s_x=\frac{(p_x/\sqrt\beta,1-v_x)}{1+v_x}.
$$
球面概率为 $\beta^{-d/2}(1+v_x)^{-d}\,dp_x/|S^d|$，每条无向边有
$$
        \beta(1-s_x\cdot s_y)
          =\frac{|p_x-p_y|^2}{2(1+v_x)(1+v_y)} .
$$
从指数提出 $3\beta V$ 和高斯部分 $-\langle p,\Delta p\rangle/2$，包括 Jacobian 后的首个修正为 $A(p)/\beta$，其中
$$
 A(p)=\frac18\sum_{x\sim y}|p_x-p_y|^2(|p_x|^2+|p_y|^2)
                       -\frac d4\sum_x |p_x|^2 .                      \tag{3}
$$
边只计一次。对独立分量的无限格无质量高斯场，记单分量方差为 $g$、近邻协方差为 $g_1$。$g-g_1=1/6$，故每点 (3) 的均值为
$$
       \frac34\left(\frac{d^2g}{3}+\frac{2d}{36}\right)
                               -\frac{d^2g}4=\frac d{24}.              \tag{4}
$$
这里 $\mathbb E|p_x-p_y|^2|p_x|^2$ 中每个同分量的两种交叉收缩都给 $(g-g_1)^2$。

下界在周期盒中用精度 $\Delta+\mu^2 I$、$\mu>0$ 的高斯概率作 Jensen。补回质量项为非负，可丢掉。由
$$
 1-\frac1{(1+v_x)(1+v_y)}
       \ge v_x+v_y-(v_x+v_y)^2,\qquad
                  -\log(1+v_x)\ge -v_x
$$
知期望的每点修正至少是 (3) 的每点均值除以 $\beta$ 再减 $C/\beta^2$，常数只用六阶高斯矩。先取体积极限再令 $\mu\downarrow0$，三维单点方差有界，行列式项收敛到 (2) 的积分，(4) 给出下界。

## 二　上界所用的周期盒和零模

取偶边长 $L\asymp\beta^{2/5}$，$V=L^3$。无限体积压强至多为该周期盒压强。事实上沿一轴加倍时，层转移算子为实对称的紧核，层内作用平分给两侧，长度 $l$ 偶时 $\operatorname{Tr}T^{2l}\le(\operatorname{Tr}T^l)^2$。逐轴反复加倍即可。

由[周期高斯支配](../continuity/ergodic.md#一任何平移不变态的高斯支配)，取零和测试 $\delta_x-V^{-1}\mathbf1$，每个自旋减去全盒平均 $\bar s$ 后各分量均有参数平方至多 $C/\beta$ 的次高斯尾，因为 $V^{-1}\sum_{k\ne0}1/\lambda_0(k)\le C$。取充分大的固定 $C$，以至少一半的概率有
$$
                  \max_x |s_x-\bar s|\le C\sqrt{\log\beta/\beta}.
$$
该事件旋转不变，且在其上 $|\bar s|$ 趋于一。再限 $\bar s$ 的方向在北极角半径 $(\beta V)^{-1/2}$ 内，只花 $O(\log\beta)$ 的对数代价，为 $o(V/\beta)$。在此区域用上述球极坐标，有
$$
       \max_x|p_x|\le M=C'\sqrt{\log\beta},\qquad
       |\bar p|\le C(V^{-1/2}+M^3/\beta).
$$
第二式只需平均 $p_x/(1+v_x)$ 并界住与 $\bar p$ 之差。故在积分内增加 $-V|\bar p|^2/2$ 的指数项只需补偿 $o(V/\beta)$。设 $Q=\Delta+P_{\rm const}$，增加后精度即为 $Q$。在凸集 $D=\{\max|p_x|\le M\}$ 上，余项一致为 $O(V M^6/\beta^2)$。将积分区域扩大至 $D$，剩下只须估计
$$
           \log \mathbb E_Q[\mathbf1_D e^{A(p)/\beta}],
$$
下标表示每个分量的高斯精度。

在 $D$ 上有 $\|\nabla A\|^2\le C V M^6$，$\|\nabla^2 A\|_{\rm op}\le C M^2$，因为局部多项式次数四且格点度有界。对 $0\le t\le1$，$Q-t\nabla^2A/\beta\ge cL^{-2}I$，这里及下文 $Q$ 逐分量作用。因此
$$
       -\tfrac12\langle p,Qp\rangle+tA(p)/\beta
                    -C L^2 V M^6 t^2/\beta^2
$$
在 $D\times[0,1]$ 联合凹，用 Hessian 的 Schur 补即得。由 Prékopa 积分定理，对指数积分后取对数仍凹。取零点切线得
$$
   \log\mathbb E_Q[\mathbf1_D e^{A/\beta}]
       \le \beta^{-1}\mathbb E_Q[A\mid D]+C L^2 V M^6/\beta^2 .
$$
最后一项为 $o(V/\beta)$。$Q^{-1}$ 单点方差一致有界，$C'$ 可取充分大使 $D$ 的高斯概率趋于一，且 $A/V$ 的二阶矩一致有界。故条件期望除以体积趋于 (4)，只需格点频率和趋于相应的可积格林核。

最后高斯归一化要求
$$
     \left|V^{-1}\log\det Q-\int\log\lambda_0(k)\,dk\right|
                            \le C L^{-3}\log L .
$$
在半径 $1/L$ 内将对数用光滑截断改成靠近零点恒等于 $-2\log L$ 的光滑函数，在外圈不改。积分误差 $O(L^{-3})$，格点和只在零模有 $O(L^{-3}\log L)$ 的误差。修改后四阶导数的 $L^1$ 范数为 $O(L)$，由 $|k|^{-4}$ 的积分与截断区缩放得到。对频率为 $L j$ 的 Fourier 系数分部积分四次，非零项绝对和至多 $C L^{-3}\sum_{j\ne0}|j|^{-4}$。这证明所需误差，为 $o(1/\beta)$。连同下界即得 (2)。

## 三　盒内同时压小投影

令 $q=N-r$。单点球面概率下 $|Ps|^2$ 服从 $\operatorname{Beta}(r/2,q/2)$，在正交补上的方向独立且均匀。对 $\beta\ge1$、$0<\epsilon<1/2$，单点限制 $U_x\le\epsilon$ 的对数概率为
$$
          C_{N,r}+\tfrac r2\log(\epsilon/\beta)+O_{N,r}(\epsilon/\beta).
$$
限制区域上每条内边的指数与仅保留正交补单位方向的指数相差 $O(\epsilon)$，由投影内积及两个长度的变化直接得到。删去跨盒键的对数误差至多 $C\beta|\partial B|$，对任何外部一致。故在固定 $\beta,\epsilon$ 下，
$$
 \frac1{|B|}\log\Pr_\beta(\forall x\in B,\ U_x\le\epsilon)
    = C_{N,r}+\tfrac r2\log\epsilon
       +\left[p_q(\beta)-p_N(\beta)-\tfrac r2\log\beta\right]
       +O_{N,r}(\epsilon)+o_B(1).
$$
由 (2)，方括号为
$$
                  A_q-A_N-\frac{r}{24\beta}+o(\beta^{-1}).
$$
从 $\beta$ 变到 $\lambda\beta$，它增加
$r(1-\lambda^{-1})/(24\beta)+o(\beta^{-1})$。先固定充分大的 $\beta$，再取 $\epsilon$ 充分小，最后取盒充分大，得到 (1)。

这个反例只排除要求对所有递增观测作比较的方案。特别是用到一个随盒体积指数稀少的事件，不能由它推断长程磁化的响应也反向。
