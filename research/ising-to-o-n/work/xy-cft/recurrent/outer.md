# 解析权下的对数角下界

**研究推导，待复核。** 对[复返场的一次角均值](../modular/recurrent.md)给出一个更强的下界。允许在同一实时间轴上增添一个 Hilbert 变换窗及一个频带窗。前者把线性的二点差换成**对数差**，后者在非幂律时另给严格正差。于是只在一个固定时间窗上要求对数尺度的平均上界就够，见[平均判据](angular.md)。

## 记号和结论

取[两端严格指数的非高斯复返场](../../non-gaussianity/recurrence/strict.md)，$1<q=3-p<2$，$\Delta=q/2$，$\sigma$ 为其一次磁场在[时间轴上的正能谱](../modular/axis.md)。仅用
$$
                 \int e^{-rE}d\sigma(E)=r^{-q+o(1)}
                          \qquad(r\to0,\infty).
$$
取固定实偶光滑紧支时间窗 $g$，$\widehat g(E)=\int g(u)e^{iuE}du$ 处处正。可用两个不同宽度的实窗自相关之和。原窗取非零均值，其 Fourier 零点离散，宽度比避开零点的可数个比值即可。写 $\xi=X_0(g)$，$\mathcal E=\langle\xi,H\xi\rangle$。对 $v\in\mathbb R$ 定义
$$
 \begin{aligned}
 N(v)&=e^{qv}\int |\widehat g(e^v E)|^2 d\sigma(E),\qquad
             \beta(v)=N(v)/N(0),\\
 \nu_v(\psi)&=\frac{e^{qv}}{N(v)}
           \int |\widehat g(e^v E)|^2\psi(e^v E)d\sigma(E).
 \end{aligned}                                                       \tag{1}
$$
$N>0$ 光滑，$\log N(v)=o(|v|)$。上界由[轴谱累计界 (1)](axis.md)对 $\widehat g$ 积分。下界用 $\widehat g$ 在零点附近非零及 $\sigma([0,r])=r^{q+o(1)}$。后式可将 Laplace 变量取 $(\log r)^2/r$，大于 $r$ 部分至多是将此变量减半所得值乘 $e^{-(\log r)^2/2}$，在两端均可忽略。

固定 $0<c<1$，两个边界分别记为 $\zeta=t,t-i\pi$，$z=e^\zeta$，写
$$
 v=v_c(\zeta)=\log\frac{|z|}{(1-c+cz)^2},
 \qquad d\tau(\zeta)=
 \begin{cases}
        dt/\sinh^2(t/2), &\zeta=t,\\
        dt/\cosh^2(t/2), &\zeta=t-i\pi .
 \end{cases}
$$
积分指两边相加，底边 $t=0$ 取对称主值。上边遇到分母的零点时可略去该单点。取 $\psi\in C_c^\infty((0,\infty);\mathbb R)$，$P(v)=\nu_v(\psi)$。令 $V$ 为在 $|\Im\zeta|\le\pi$ 有界的整函数，$V(0)=0$。对任意 $u\in\mathbb R$，有
$$
 \begin{aligned}
 &\liminf_{\substack{a,b\to\infty\\a/(a+b)\to c}}
       \frac{k_{E_1(a,b)}(\xi)-ab\mathcal E/(a+b)}{\|\xi\|^2}\\
 &\quad\ge\frac1{8\pi}\int
       \left[-\log\beta(v)+2u(P(0)-P(v))\Re V(\zeta)
                    -u^2\|\psi\|_\infty^2|V(\zeta)|^2\right]d\tau(\zeta).
                                                                    \tag{2}
 \end{aligned}
$$
双锥一次空间 $E_1$ 和模能量 $k$ 如[单侧比较](../modular/recurrent.md#输入与结论)。这里不需要任何格点角上界。第一项之外两项的和可取非负。若 $\nu_v$ 不恒定，则对每个 $0<c<1$ 都能选 $\psi,V,u$ 使其积分严格正。

## 两条边界的实部

若 $H$ 为与 $V$ 同类的整函数，则
$$
            \Im H'(0)=\frac1{4\pi}\int\Re H(\zeta)d\tau(\zeta).     \tag{3}
$$
确实将 $-\pi<\Im\zeta<0$ 用指数送到下半平面，取有界调和函数 $\Re H$ 在 $1$ 处的向内法导数。Poisson 核给 $\pi^{-1}\operatorname{pv}\int\Re H(\log z)dz/(z-1)^2$，负半轴取辐角 $-\pi$。在 $1$ 附近减去线性项再用支配收敛即可。两边换元得 (3)，其符号由 Cauchy–Riemann 方程确定。

对任意一对实光滑紧支函数 $w_0(t),w_\pi(t)$，$w_0(0)=0$，可用这种 $H$ 的两条实部在全轴 $C^2$ 一致逼近。先在 Fourier 域对两函数作平滑截断，保留 $\delta<|\lambda|<M$，误差由带权 $L^1$ 控制。记截断后在 $e^{i\lambda t}$ 下的系数为 $a_0,a_\pi$，取
$$
           H(\zeta)=\int e^{i\lambda\zeta}
             \frac{a_\pi(\lambda)-e^{-\pi\lambda}a_0(\lambda)}
                  {\sinh(\pi\lambda)}d\lambda .
$$
由 $a_j(-\lambda)=\overline{a_j(\lambda)}$ 得所需两条实部。再减 $H(0)$，其实部趋零，故逼近不变。

## 以实窗实现复乘子

写 $h$ 为 Fourier 变换等于 $\psi(|E|)\widehat g(E)$ 的实偶 Schwartz 窗。用 $g^*,h^*$ 表示两实窗在正能量上分别乘 $i$ 所得伴窗，在负半轴上乘 $-i$。这里只按此记号书写极限。实际试轨道用实光滑紧支窗，逼近细节见下节。给定整函数 $H$ 如上，置
$$
                 U=e^H,\qquad W=uUV .
$$
将 $U=U_1+iU_2$ 及 $W=W_1+iW_2$ 分成实轴上取实值的整函数，使用 $U^\#(\zeta)=\overline{U(\bar\zeta)}$ 及相应的 $W^\#$ 即可。取[时间轴试轨道 (2)](../modular/axis.md#试轨道) $x_f$，以 $A=a,B=b$，在**上半带** $0\le\Im\zeta\le\pi$ 用
$$
            U_1x_g+U_2x_{g^*}+W_1x_h+W_2x_{h^*}.                       \tag{4}
$$
实轴上为双锥中的实向量，初值仍是 $\xi$，因 $U(0)=1,W(0)=0$。各项系数有界，故[闭带估计 (4)](axis.md)允许使用[模形式下界](../modular/strip.md#命题)。

原来 $x_g$ 的导数项是 $ab\mathcal E/(a+b)+O_g((a+b)^{-1})$，见[时间偶窗的导数](../modular/recurrent.md#用时轴几何比较真实模能量)。除以 $\|\xi\|^2$ 后，系数导数另贡献
$$
                      \Im H'(0)+uP(0)\Im V'(0).
$$
这是因为正能量上两枚伴窗均乘 $i$，且 $\langle\xi,X_0(h)\rangle/\|\xi\|^2=P(0)$ 为实数。

在 $a,b\to\infty$ 后，底边去掉共同平移，四枚窗在谱上都把 $E$ 换为 $e^v E$，乘共同振幅 $e^{\Delta v}$。在上边去掉共同平移和共同相位后则换为 $-e^v E$，见[大双锥的边界极限 (4)](../modular/axis.md#大双锥的边界极限)。故上边伴窗的符号反转，系数成为 $U_1(t+i\pi)-iU_2(t+i\pi)=\overline{U(t-i\pi)}$，$W$ 同理。于是两条边界的平方范数除以 $\|\xi\|^2$ 后均为
$$
            \beta(v)e^{2w}
            [1+2uP(v)\Re V+u^2\nu_v(\psi^2)|V|^2],\qquad w=\Re H,
$$
按**下半带**的两边取值。用 (3) 写导数，得 (2) 右边的一个先行下界，被积表达式为
$$
 \begin{aligned}
       1+2w-\beta(v)e^{2w}
       &+2u[P(0)-\beta(v)e^{2w}P(v)]\Re V\\
       &-u^2\beta(v)e^{2w}\nu_v(\psi^2)|V|^2 .                       \tag{5}
 \end{aligned}
$$

## 通过各次极限

先以实光滑紧支逼近窗使用 (4)，**固定逼近精度先送双锥两尖趋于无穷**。对每个固定 $c$，所有试窗最终都在双锥内。在底边原点附近，去平移后范数及其前两阶导数的收敛由[边界极限](../modular/axis.md#大双锥的边界极限)得到。各个交叉配对同样收敛，因为在去掉共同平移后各窗本身在谱空间收敛。余处用各个平方范数的一致可积性，乘有界系数不变。因此可以先得到只含极限线性换元 $E\mapsto\pm e^v E$ 的式子。

再送各窗至上述给定窗。可先取伴窗的乘子为 $i\tanh(nE)$，然后各个实 Schwartz 窗分别在时间上光滑截断。对固定 $n$ 移去时间截断时有 Schwartz 收敛。随后令 $n\to\infty$，各 Fourier 窗及其对数导数 $(E\partial_E)^j$，$j\le2$，有任意多项式衰减的一致上盖，并在 $E\ne0$ 处收敛。由 (1) 所用谱累计上界，对于任意充分小的 $\epsilon>0$，换元后乘 $e^{\Delta v}$ 的这批向量及其关于 $v$ 的前两阶导数，平方范数均至多 $C_\epsilon e^{\epsilon|v|}$。故底边零点可用二阶余项，余处在无穷远及上边的对数奇点均有可积上盖。这也证明上节导数和边界两项的极限有效。

最后在 (5) 取 $w=-\tfrac12\log\beta(v)$。严谨地，先把此目标分别乘以趋于一的 $[0,1]$ 值光滑紧支截断，上边另在对数奇点附近删除一段，底边在零点的某个固定邻域保持不变。然后用 (3) 后的实部逼近取极限。每个固定截断下用全轴 $C^2$ 收敛及 $\beta(v)$ 的指数上盖，原点附近先减线性项。移去截断时 $\beta(v)e^{2w}\le 1+\beta(v)$，$2|w|\le|\log\beta(v)|$，原点附近表达式不变，故支配收敛适用。将 $\nu_v(\psi^2)$ 放宽到 $\|\psi\|_\infty^2$ 得 (2)。

若 $\nu_v$ 不恒定，可选 $\psi$ 使 $P(v)$ 不恒定。上边的 $v$ 在奇点一侧已经遍历整个实轴。在上边取一个光滑实部小窗，支在 $P(0)-P(v)$ 固定非零符号处，底边取零。由实部逼近，可选一个 $V$ 使 (2) 的一次系数非零。逼近中原点附近的可积性来自 $P(0)-P(v)=O(t)$ 和 $V(0)=0$。二次系数有限，选同号的充分小 $u$ 即给严格正差。
