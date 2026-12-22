# 给定合并边数后，真实源桥端点配对的高斯涨落

**研究推导，待复核。** 取 W、$N\ge3$ 和 $1<\rho<3/2$ 的可积纪录。只在单一核
$G(x)=c e^{-\mu|x|}/|x|$，$\mu\ge0$ 上使用本页。记 $\mathcal L=G^{-1}$。给真实场 $tX_f+s Z_f$，$f$ 光滑紧支非负，$G(f,f)=1$，$s\ge0$，取 $X,Y$ 平面，$Z$ 在其外。按此场抽取平面振幅 $a$，在条件 XY 图按[合并两份源簇](edge.md)给定全部边计数 $n$，包括两个副本合计的源边次数。以下取限在固定 $t,s$ 时先热力学和格距，再送 $t\to\infty$，$s$ 可随 $t$ 改变。

取实光滑紧支 $q$，其支撑包含在 $\{f>0\}$ 里。置
$$
 \begin{gathered}
     p=G*f,\qquad h=\mathcal L(p q),\qquad \theta=h/f,\qquad
     A=f\theta^2,\quad u=\mathcal L(p q^2),\\
     \Sigma=G(A,A),\quad E=G(u,u),\quad J=G(A,u),\qquad
     r=2\theta q-q^2,\quad V=\tfrac12\int fp r^2=2J-\tfrac32 E .
 \end{gathered}
$$
零分母处 $\theta$ 取零。$V$ 的末式由[能量恒等式](energy.md#能量恒等式)。每条真实源桥的两端为 $x_\gamma,y_\gamma$，读 $b_\gamma=\theta(x_\gamma)\theta(y_\gamma)$。两个物理样本共用一份 $a$，在给定它以后独立。写
$$
        B_j=\sum_{\gamma\text{ 属第 }j\text{ 份}} b_\gamma,\qquad
        B=B_1+B_2,\qquad C_a=\widehat{Y_h^2}.
$$

## 结论

对每个实 $\xi$，下述条件特征函数都按先对条件误差取绝对值、再按外层有场律取平均的意义成立：
$$
 \boxed{\begin{aligned}
    \mathbb E\!\left[
       e^{\mathrm i\xi(B_1-t^2 C_a/2)/t}\mid a\right]
       &\longrightarrow
                 e^{-\xi^2(\Sigma/2-E/4)/2},\\
    \mathbb E\!\left[
       e^{\mathrm i\xi(B-\mathbb E[B\mid a,n])/t}\mid a,n\right]
       &\longrightarrow
                 e^{-\xi^2 G(A-u,A-u)/2}.
 \end{aligned}}                                                       \tag{1}
$$
还可将第二行的随机中心换成
$$
            t^2 C_a+\tfrac12\big(N(r)-\mathbb E_n N(r)\big).        \tag{2}
$$
事实上两中心之差除以 $t$ 在二阶范数趋零。$N$ 是[源端计数](current.md#源边上的任意有号测试)，$\mathbb E_n$ 已给定 $a$。由[计数白噪声](noise.md#两个投影)，(2) 后一项除以 $t$ 给条件高斯方差 $V$，两行的方差满足
$$
           2(\Sigma/2-E/4)=V+G(A-u,A-u).
$$
特别，保留所有内部边重数对本读数的首阶条件均值，没有超出源边计数的部分。余下的涨落来自给定这些计数后仍待抽取的原物理副本划分和接合。这里没有按层次假定格点上的源路独立。

由[乘积法则](energy.md#磁线性投影的记法)，
$$
          A-u=f(\theta-q)^2+\frac{p}{2\pi c}|\nabla q|^2 .
$$
因此任意非零的上述紧支 $q$ 都给出严格正的条件配对方差。读数允许有号的 $\theta$，这里未将不同 $\theta$ 的一维条件特征函数自动拼成联合高斯定理。

## 条件角图的第四累积量也取等

给定 $a$，记 $\kappa_{4,a}$ 为横向第四累积量。所需的是
$$
             t^2\kappa_{4,a}(Y_h)\longrightarrow-3 E
                                      \quad\text{于一阶范数}.        \tag{3}
$$
确实[固定场强的平方等式](rate.md#固定场强的平方等式)给 $\mathbb E_t\operatorname{Var}_n(V_n(\theta)-N((\theta-q)^2))=O(1)$。带 $s Z_f$ 仍用[补块场的预测](../longitudinal/current.md#用含补块场的纵向预测)。除以 $t^2$ 后因该条件方差非负，也在一阶范数趋零。[正平方恒等式 (4)](current.md#源边上的任意有号测试)中其余项用[源边的拟合量](projection.md#源边计数的拟合量)，得
$$
                    Q(\theta)/t^2\to\int fp(\theta-q)^4
                                      \quad\text{于一阶范数}.
$$
带补块场时，这里的纵横三阶导数由上述补块场证明中同一项取一般内部受控纵窗，纵向条件中心矩也仍有界。代回[物理四次导数](current.md#只扭源边时的物理导数)，在固定振幅上移项，再取极限，即为 (3)。此处不能只用原图平均过的第四累积量。

## 平方根场强下的解析展开

以 $\mathcal Z$ 为[源端乘积式](edge.md#端点对的条件生成式)中的条件角配分。对固定实光滑受控 $\ell$ 和 $k$，允许复线性组合，纵窗 $\ell$ 支在 $f>0$ 内，有
$$
 \begin{aligned}
    \log\frac{\mathcal Z(tf+\ell,\sqrt t\,b(h+k/t))}{\mathcal Z(tf,0)}
       ={}&\widehat X_\ell+
                  \tfrac12 t b^2 C_a+b^2 G(h,k)\\
          &-\tfrac12 b^2\int \ell p q^2
                     -\tfrac18 b^4 E+o(1).
 \end{aligned}                                                       \tag{4}
$$
$b$ 为固定复数，误差依振幅律概率趋零。确实[条件角图的多圆盘](../longitudinal/conditional.md#条件累积量的次数限制)在纵、横增量都按 $t$ 计时给 $O(t^2 C_a(f,f))$ 的解析界，此处 $C_a(f,f)=\widehat{Y_f^2}$。纵增量为 $O(t^{-1})$，横增量为 $O(t^{-1/2})$，故超过总加权次数四的尾趋零，其中每个纵窗算两次，横窗算一次，奇数个横窗消失。纯纵向二阶用条件方差 $O_{L^1}(t^{-2})$ 消去。余下二、三、四次项分别用横向二点、高斯平方响应和 (3)。若纵增量还有 $\ell'/t+O(t^{-2})$，右边再加 $\int\ell' p$；横窗 $k/t$ 以外的 $O(t^{-2})$ 不再有贡献。这些余项只须受同一 $f$ 控制。

令
$$
          H_n=\frac{N(r)-\mathbb E_n N(r)}{2t},\qquad
          \Phi_n(z)=e^{-zt C_a} F_n(z).
$$
对每个固定复数 $z,w$，有
$$
 \begin{aligned}
    \mathbb E_n \Phi_n(z)\Phi_n(w)
       &\longrightarrow
            \exp\{-E(z^2+w^2)/4+Vzw\},\\
    \mathbb E_n \Phi_n(z)e^{w H_n}
       &\longrightarrow
            \exp\{-Ez^2/4+V(zw+w^2/2)\},\\
    \mathbb E_n e^{w H_n}&\longrightarrow e^{Vw^2/2}.
 \end{aligned}                                                       \tag{5}
$$
均为依 $a$ 概率收敛。首式把 (4) 用于[双份配分 (2)](edge.md#端点对的条件生成式)中的 $\ell=\mp\sqrt z\sqrt w A,\ b=\sqrt z\pm\sqrt w$。纵向一次相消，三次项给 $2zw J$，四次项给 $-E(z^2+w^2+6zw)/4$。第二式把每个源边乘 $e^{w r/(2t)}$，纵向有 $\ell=w fr/2,\ \ell'=w^2 f r^2/8$，横向有 $k=w h r/2$。确定的 $wz$ 项是
$$
            wz\int fp\,(\theta q-q^2/2)r=wzV .
$$
计数均值消去纵向首项。无横场时即第三式。

取 $z$ 纯虚，$w=\bar z$。由 (5) 展开绝对值平方，
$$
      \mathbb E_n\left|\Phi_n(z)-
          \exp\!\left(zH_n-z^2(E/4+V/2)\right)\right|^2
                               \longrightarrow0
                                  \quad\text{依 }a\text{ 概率}.     \tag{6}
$$

## 由端点乘积改回普通特征函数

$B$ 的条件均值由[源端匹配 (1)](edge.md#端点对的条件生成式)为 $\tfrac12(N(\theta^2)-V_n(\theta))$，再给定 $a$ 平均为 $t^2 C_a$。由 (3) 证明开头的平方界即得 (2)。

在单份物理云中，
$$
          t^{-2}\sum_\gamma b_\gamma^2\longrightarrow \Sigma/2
                                                 \quad\text{于二阶范数}.
$$
事实上[抽一个或两个指定编号](poisson.md#按一条指定路径取样)后，一条指定路用 $A,A$ 作端，原图平均是 $Y_A^2$ 的磁矩。两个互异编号是 $Y_A^4/3$ 的磁矩，因所有端点相同，不计条件于 $a$ 的值。原图 W 给所需的一次和二次极限；同编号的贡献由 $b_\gamma$ 有界及计数均值给 $O(t^{-2})$。双份云求和则给 $\Sigma$，无须先有两个给定振幅以后的独立极限。

因此当 $z=\mathrm i\xi$ 时，
$$
       \prod_{\gamma\in\Gamma}(1+z b_\gamma/t)
                 =\exp\!\left(z B/t-z^2\Sigma/2\right)+o_{L^1}(1) .
$$
对数的三阶余项由总条数乘 $C_\xi t^{-3}$ 上控。绝对值的统一可积性由总条数除以 $t^2$ 的任意固定指数矩给出，单份直接用[场强改换](poisson.md#计数可见时间与底层振幅)及 W，双份用 Cauchy。单份的相同公式将 $\Sigma/2$ 换成 $\Sigma/4$。

用这条近似把 (6) 换成实际的条件特征函数。因特征函数本身绝对值至多一，依概率收敛自动给一阶范数收敛，极限方差为 $\Sigma-E/2-V=G(A-u,A-u)$。单份的配分比直接用 (4) 的 $\ell=k=0,\ b=\sqrt z$，给 (1) 首行。
