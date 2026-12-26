# 角能量形状与模谱偏移的联合律

**研究推导，待复核。** 在三维自由 XY、$\beta_\chi$、[W](../normalization.md) 下使用[过去锥的圆周能量](detector.md)。在本页 $R=\widehat R$，只取外楔交的半径。与[内部整锥的偏移](cone.md)有别，这里保留能量测度的所有角形状，并对每一种形状给出详细平衡。

## 两个切面的归一

以 $\Sigma$ 记实轴上均值为零、二阶矩至多一的概率测度全体，取弱拓扑。它是紧可度量空间，由二阶矩给紧性和一阶矩的一致可积性，二阶矩本身用下半连续性。光面上在 $p,R>0$ 用[标准化形状](../modular/shape.md)
$$
           \sigma(f)=\frac1p\int f((y-Y)/R)\,d\mu(y).
$$
在 $pR=0$ 时补为 $\delta_0$。对 $F\in C(\Sigma)$ 记相应共同谱乘子为 $F(\sigma)$。它与楔的模群及全部光面剖面群对易。在 $p,R>0$ 时是[正半径重数空间](causal.md#有方向的嵌入)上的常算子。

另一方面，在[外楔交极限的标准部分](detector.md#结论) $\mathcal H_s$ 的类时平移谱上置
$$
     m=\sqrt{4pH-k^2},\qquad Z=k/(2p),\qquad a=m/(2p),\qquad
     \sigma_\infty(f)=\frac1p\int_{\mathbb R}
                f\left(\frac{z-Z}{a}\right)\frac{d\mathsf E(z)}{1+z^2}.
                                                                    \tag{1}
$$
由[圆周能量的三个矩](detector.md#结论)，$\sigma_\infty\in\Sigma$，且
$$
       1-\int x^2\,d\sigma_\infty(x)
                     =\mathsf E(\{\infty\})/(pa^2).
$$
因此用紧集 $\Sigma$ 不会遗漏无穷方向的能量。$F(\sigma_\infty)$ 与全部平移、物理伸缩、沿 $x$ 的推进、零向旋转和锥的模群都强对易。这由[几何变换律](detector.md#切口的几何协变)及[模伸缩](detector.md#结论)直接代入，零向旋转同时将 $z,Z$ 移动相同的距离。

记 $D$ 为物理伸缩生成元，$K$ 为 $\mathcal H_s$ 上 $sN_0s$ 的模生成元，取 $\delta^{-it/(2\pi)}$。令 $\eta$ 为 $(\sigma_\infty,K+D)$ 的联合谱在一次空间上的压缩，即在 $\Sigma\times\mathbb R$ 上有
$$
       \iota^* s\,G(\sigma_\infty,K+D)s\,\iota
                     =\left(\int G\,d\eta\right)1                   \tag{2}
$$
对全部有界 Borel $G$ 成立，$\iota$ 为一次空间嵌入。这里 $\eta$ 未必是概率，质量等于标准部分在任一单位一次向量中的平方份额。为验证 (2)，注意 $s$ 约化平移、推进、零向旋转和物理伸缩，$K+D$ 与这四类群对易。一次空间的谱在类时锥内，且由标量谱表示，平移的对易算子只能是乘子。零向旋转任意移动 $Z$，推进调节 $p$ 而保持 $m$，伸缩同比改变 $p,m$。所以仅这些群已在类时锥内传递，压缩后乘子为常数。没有动用全体 Lorentz 变换保持 $N_0$ 的假设。

## 结论

记 $u$ 为外楔交的[因果解析向量](causal.md#有方向的嵌入)，$\rho(d\sigma,d\lambda)=e^{-\pi\lambda}\eta(d\sigma,d\lambda)$。则
$$
 \boxed{\begin{aligned}
  \lim_{T\to\infty}
       \langle u(iT e^v),F(\sigma)u(iT e^w)\rangle
        &=\int F(\sigma)e^{i\lambda(w-\bar v)}\,d\rho(\sigma,\lambda),\\
      \eta(d\sigma,-d\lambda)&=e^{-2\pi\lambda}\eta(d\sigma,d\lambda).
 \end{aligned}}                                                       \tag{3}
$$
第一式对 $F\in C(\Sigma)$ 及 $|\Im v|,|\Im w|<\pi/2$，并在条带内局部一致。第二式是测度恒等式，尤其可以把角形状限制到任一 Borel 集。取 $F=1$ 时恢复[贴边极限](limit.md)的外楔交版本。还没有把此联合律的质量证为一或将 $\lambda$ 固定为零。

## 带统计量的核极限

先令 $F$ 是有限个 $\sigma(f)$ 的实多项式，$f\in C_c^\infty(\mathbb R;\mathbb R)$。写 $u_Y=u(iY)$，$K_F(Y,Z)=\langle u_Y,F(\sigma)u_Z\rangle$，$a=Y+1,\ b=Z+1$。由[算子笔的弱虚移](pencil.md#结论)和[形状保持一次项](../modular/shape.md#结论)，
$$
 \begin{aligned}
   abK_F(Y,Z)&+\frac b{a+b}(\nu^2-a^2)K_F(Y+2,Z)
                +\frac a{a+b}(\nu^2-b^2)K_F(Y,Z+2)\\
      &=\frac b{a+b}C(u_Y,F u_Z)+
                         \frac a{a+b}C(Fu_Y,u_Z).                  \tag{4}
 \end{aligned}
$$
确实分别将第一、第二槽的虚移公式取上述两权之和。一次项 $-iaB(u_Y,F u_Z)$ 和 $ibB(Fu_Y,u_Z)$ 恰抵消，而 $C$ 项保留两个不同次序。$F$ 保持形式域并在其图范数有界，故右侧由
$$
                     C_F(1+c(Y)+c(Z)),\qquad c(Y)=C[u_Y]
$$
控制。由[正核的积分估计 (5)](limit.md#不必选择子列)，$\int_1^\infty c(Y)\,dY/Y^2<\infty$。沿 $Y=Ty,\ Z=Tz$，$y,z>0$ 固定，(4) 的左边与[贴边核 (3)](limit.md#一个正核)有同一差分。因此同一阶导数逼近给
$$
      \left|\frac{d}{d\log T}K_F(Ty,Tz)\right|
                  \le C_{F,y,z} T^{-1}(1+c(Ty)+c(Tz)).
$$
可直接把 (4) 乘 $(a+b)/(ab)$，两份步长二的差各换为两倍偏导数，余项由 $u$ 的 Cauchy 二阶界控制。此式对 $d\log T$ 可积，得全列极限。

所用统计量的含幺代数分离 $\Sigma$ 中的点。由一致逼近和 $\|u\|\le1$ 得所有 $F\in C(\Sigma)$ 的极限，又由有界全纯性推广到两复条带。当 $F\ge0$ 时极限核为正，并对两变量共同实移不变。由[贴边正核的谱表示 (7)](limit.md#不必选择子列)，它形如
$$
           \int e^{i\lambda(w-\bar v)}\,d\rho_F(\lambda),\qquad
               \int e^{\pm\pi\lambda}d\rho_F\le\|F\|_\infty .
$$
每份 $\rho_F$ 为偶测度，因为[楔模共轭保持实统计量](../modular/shape.md#实结构的一个充分条件)，也保持各个 $u_Y$，故实轴的极限核取实值。对贴边算子
$$
                 L_T=\mathbf1_{[1,\infty)}(R)J D_T
$$
使用[归一半轴窗及 Mellin 乘子](limit.md#整个半轴的极限)，相同的指数窗稠密性证明给
$$
       \lim_{T\to\infty}\langle L_T f,F(\sigma)L_T f\rangle
          =\int_{\mathbb R}|\mathcal M f(\tau)|^2\cosh(\pi\tau)
                         \int\frac{d\rho_F(\lambda)}
                                  {\cosh(\pi(\tau-\lambda))}\,d\tau .
                                                                    \tag{5}
$$

## 形状随光面强收敛

令 $F_L=T_u(-L)F(\sigma)T_u(L)$。对 $\xi\in\mathcal H_s$ 在类时平移谱内成立
$$
                        F_L\xi\longrightarrow F(\sigma_\infty)\xi .
                                                                    \tag{6}
$$
实际地，以 $\mathsf E_L$ 记[圆周能量 (1)](detector.md#结论)中的有限阶段测度。令 $p_L,k_L,H_L$ 为它对 $1/(1+z^2),2z/(1+z^2),z^2/(1+z^2)$ 的积分。则 $p_L=p$，且
$$
       \frac{k_L}{2p}=T_u(-L)\frac YL T_u(L),\qquad
       \sqrt{\frac{H_L}p-\frac{k_L^2}{4p^2}}
                          =T_u(-L)\frac RL T_u(L).
$$
所以 $F_L$ 正是按 (1) 由 $\mathsf E_L$ 给出的同一个函数，零分母时取补值。这个函数对圆周上的有限正测度在 $p>0,\ 4pH>k^2$ 处连续。对每个光滑紧支测试 $f$，(1) 的被积函数在分母远离零的局部按一致范数连续变化，且在 $\infty$ 处延为零，即可验证。

在固定 $\xi$ 上，各 $\mathsf E_L$ 的谱律弱收敛到 $\mathsf E$ 的谱律，因为总质量紧给出测度空间内紧性，全部连续测试的联合特征函数收敛。由极限律在不连续集上为零，故 $F_L$ 和 $|F_L|^2$ 的期望都收敛。此证也可对任意两个该子空间向量极化，给出在子空间内的弱极限。其范数达到全空间极限范数，故有 (6)。这一步没有在奇异分母处交换极限。

## 在图补中识别测度

记 $\mathcal R_L=(1+\delta_{N_{L,0}})^{-1}$，$\mathcal R$ 是 $N_0$ 的极限图第一槽。$F_L$ 与 $\mathcal R_L$ 对易。对一次向量 $\xi$，$(1-\mathcal R_L)\xi$ 强趋于 $(1-\mathcal R)\xi$。后者在 $\mathcal H_s$ 上且平移谱限在类时锥内，因为 $K$ 的模酉群将平移同比伸缩。于是由 (6) 及一致有界性，
$$
       \lim_L\langle\xi,F_L(1-\mathcal R_L)\xi\rangle
                   =\langle \xi,F(\sigma_\infty)(1-\mathcal R)\xi\rangle .
                                                                    \tag{7}
$$
在一次空间上取 $D$ 的谱变量 $\gamma$。由 (2)，右侧是相应谱乘子的二次型，乘子为
$$
       \int\frac{F(\sigma)\,d\eta(\sigma,\lambda)}
                              {1+e^{-2\pi(\gamma-\lambda)}} .
                                                                    \tag{8}
$$
确实 $K=-D+(K+D)$，而 $D$ 约化一次空间。$e^{-\pi\lambda}d\eta$ 有限，因取非零过去锥内实一次向量 $x$，$sx$ 在标准部分实空间内，所以 $\|e^{-\pi K}sx\|^2=\|sx\|^2$。一次锥也有 $\|e^{\pi D}x\|^2=\|x\|^2$，两式结合 (2) 得
$\int e^{-2\pi\lambda}\,d\eta=\eta(\Sigma\times\mathbb R)$。

对 (7) 左侧应用[锥尖平移与贴边换元 (3)–(8)](cone.md#将锥尖移回原点)。其阈值 $R^2\ge Ls-y^2$ 现在取外楔交半径。将光面搬回原点后，插入的 $F(\sigma)$ 在正半径上是重数空间的常乘子，所以两次 Fourier 变换及对数半径的伸缩均不改变它。阈值非正部分仍有趋零的贡献，因其无插入时的平方范数趋零。余下在锥尖换元的 (6) 每个纤维中将 $\|L_L g_L\|^2$ 换为 $\langle L_L g_L,F(\sigma)L_L g_L\rangle$，再用 (5)。同一 Mellin 计算给出的乘子为
$$
          \frac{e^{\pi\gamma}}2
              \int\frac{d\rho_F(\lambda)}
                              {\cosh(\pi(\gamma-\lambda))}.
                                                                    \tag{9}
$$
(8) 与 (9) 都连续且给相同二次型，因此处处相等。消去卷积核 $1/\cosh(\pi\gamma)$，得到
$$
             d\rho_F(\lambda)=
                  \int_{\Sigma}F(\sigma)e^{-\pi\lambda}\,d\eta(\sigma,\lambda).
$$
由所有非负连续 $F$ 和各 $\rho_F$ 的偶性得 (3)。右端只取标准部分的联合谱，图补在复退化部为零，故此法没有给退化部附加一份角能量测度。
