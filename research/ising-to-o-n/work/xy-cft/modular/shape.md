# 一次项保持标准化的横向能量分布

**研究推导，待复核。** 沿用[闭算子笔](pencil.md)的假设。这一页使用[全部光滑剖面的精确速度](../action/speed.md)，不只使用抛物线。以 $B$ 表算子笔的一次项，$C$ 表常数项，$\mathcal D$ 为共同形式域。下文写 $R=\widehat R$，一直指外楔交。

## 结论

在[能量测度](../action/moment.md)的共同谱中限于 $p=P_v>0,\ R>0$，记
$$
          Y=\frac1p\int y\,d\mu(y),\qquad
          R^2=\frac1p\int(y-Y)^2\,d\mu(y),\qquad
          \Phi_f=\frac1p\int f\left(\frac{y-Y}R\right)d\mu(y)
                          =\int f(z)\,d\sigma(z).
$$
于是 $\sigma$ 是均值零、方差一的概率测度。$\Phi_f$ 对有界 Borel 函数是重数空间 $\mathcal V$ 上的有界算子，在 $p,Y,x=\log R$ 三个坐标上都作恒等。事实上，横向平移同时移动 $y,Y$，伸缩同时改变 $y,Y,R$，楔推进同比例改变 $\mu,p$。这些协变式由[折线剖面](../action/horizon.md)和实际楔的变换给出，在共同谱表示中对可数一族连续测试核对即可。$\Phi_f$ 还和 $p,Y,R$ 对易，故与三对 Weyl 群都对易，得所称表示。

对任意 $f,g\in C_c^\infty(\mathbb R;\mathbb R)$，$\Phi_f$ 保持 $\mathcal D$，且
$$
 \boxed{\begin{aligned}
    B(\Phi_f v,w)&= B(v,\Phi_f w)\qquad(v,w\in\mathcal D),\\
   -\tfrac12[\Phi_f,[\Phi_g,C]]
          &= \Phi_{f'g'}-\Phi_{f'}\Phi_{g'}
                         -\Phi_{z f'}\Phi_{z g'} .
 \end{aligned}}                                                     \tag{1}
$$
双交换子在形式域上解释。第二行是在每个谱点的 $L^2(d\sigma)$ 内，把 $f',g'$ 分别正交投影到 $\{1,z\}^\perp$ 后的配对。第一行说明与伸缩有关的一次项只能在不被这些形状读数区分的方向上耦合。这里不假设 $\sigma$ 有限支撑，也不推断 $B$ 已经消失。

## 先只减去均值

对有界乘子 $D$，若 $D,D^*$ 均保持某形式 $m$ 的域，记
$$
    \delta_D m(v,w)=m(D^*v,w)-m(v,Dw),\qquad
    \Gamma_m(D,E)=-\tfrac12\delta_D\delta_E m .
$$
内积第二槽线性，$\Gamma$ 按两乘子复双线性。在下列计算中各乘子相互对易，所得二重交换子又和这些乘子对易。因此 $\Gamma$ 在每个变量满足乘积求导法则，直接将两槽相减即可。

令 $m[\zeta]=\|\mathsf M\zeta\|^2$，$\mathsf M$ 为物理质量。在 $\mathcal K$ 上定义
$$
       G_t=\frac1p\int e^{it(y-Y)}d\mu(y)
           =\int e^{itrz}d\sigma(z)\quad (R=r>0).
$$
在 $R=0$ 上 $G_t=1$。它与横向平移及楔推进对易，所以只在 $\mathcal K$ 上作用。记 $F_t=e^{itY}G_t$。在 $Y$ 坐标上，
$$
       4pP_u=-\partial_Y^2+\mathsf M^2 .
$$
对 $p$ 限于远离零的有界谱带，[精确速度 (1)](../action/speed.md#结论)给
$$
       \Gamma_{4pP_u}(F_s,F_t)=-st F_{s+t}.                         \tag{2}
$$
确实 $pF_t$ 是指数剖面对应的生成元，先对其实部和虚部极化，再除去 $p$ 的因子。实部和虚部保持能量形式域，因它们有界，在有界谱段上对恒等函数作光滑延伸再作 Fourier 积分即可。明确地，速度式和非负性给实剖面 $f$ 的估计
$$
   \|(4pP_u)^{1/2}e^{iaP_f/p}\xi\|
      \le \|(4pP_u)^{1/2}\xi\|+|a|\|f'\|_\infty\|\xi\| .
$$
$p$ 的可变系数可用简单函数逼近，因所有能量均按 $p$ 分解。用实部、虚部在 $[-1,1]$ 的共同延伸，及乘 $e^{-itY}$ 的微分估计，得到
$$
            \|\mathsf M G_t\zeta\|\le
                   c\big(\|\mathsf M\zeta\|+(1+|t|)\|\zeta\|\big).
$$
这里可取 $p,Y$ 因子为固定光滑紧支向量检验 $G_t$，因为它只在末因子作用。现在从 (2) 减去 $Y$ 微分的贡献 $-stF_sF_t$，约去共同指数，得
$$
         \Gamma_m(G_s,G_t)=-st(G_{s+t}-G_s G_t).                    \tag{3}
$$

## 再除以半径

以下只在 $R$ 落在紧区间 $[a,b]\subset(0,\infty)$ 时计算二重交换子。需用到
$$
      \Gamma_m(R^2,G_t)=2t\,\partial_t G_t,\qquad
      \Gamma_m(R,G_t)=\int itz\,e^{itrz}d\sigma(z) .                 \tag{4}
$$
为证明第一式，在 (2) 的一个剖面换用 $y^2$，两侧测试再把 $Y$ 取成紧支。在这里对 $Y^2,R^2$ 可以先作有界光滑截断，在测试支撑上不变。混合系数由[抛物线逼近](../action/speed.md#抛物线)给出，在该处的 $y^2\chi(y/n)$ 上叠加任意固定实指数分量，差的导数和共同上界的论证不变。精确系数中于是得到
$$
          \Gamma_{4pP_u}(Y^2+R^2,F_t)
                          =p^{-1}\int 2y\,it\,e^{ity}d\mu(y).
$$
减去 $2Y itF_t$，约去 $e^{itY}$ 即得。因为 $\Gamma_m(R,G_t)$ 可由第一式两侧的 $R$ 乘法求出，第二式也成立。具体可在略大的正紧段上用 $R^2$ 的多项式连同前三阶导数一致逼近 $R$，再在段内乘固定光滑截断，在测试支撑附近仍取原多项式。紧支误差的 Fourier 变换在 $1+|t|$ 权下由三阶分部积分趋于零，故由[有界相位界](pencil.md#局部相位的精确系数)在图域取极限。下文的光滑径向函数同样适用。

令 $\chi$ 光滑，紧支在正半轴，且在所取紧段的邻域恒为一。取 Fourier 约定 $f(z)=\int e^{itz}\widetilde f(t)\,dt$。则
$$
             \chi(R)\Phi_f
                     =\int \chi(R)R\,\widetilde f(tR)\,G_t\,dt .      \tag{5}
$$
右侧在 $\mathsf M$ 图域绝对收敛。事实上标量系数在固定紧段上连同各阶径向导数都对 $t$ 迅速下降，径向 Fourier 积分与 (2) 后的图界足够。图域可测性可由 $\mathsf M$ 的有界谱截断得到。因此 (5) 可代入两重交换子。

为算出结果，先考察有限和 $\int h(r,rz)d\sigma(z)$，其中 $h(r,s)$ 是若干 $a(r)e^{its}$ 的和，$a$ 光滑紧支在正半轴。与类似的 $k$ 配对，由 (3)、(4) 和 $\Gamma_m(R,R)=1$，结果等于
$$
 \begin{aligned}
 &\int h_s k_s\,d\sigma-
      \int h_s\,d\sigma\int k_s\,d\sigma\\
 &\quad+\int h_r\,d\sigma\int k_r\,d\sigma
       +\int h_r\,d\sigma\int z k_s\,d\sigma
       +\int z h_s\,d\sigma\int k_r\,d\sigma .
 \end{aligned}                                                      \tag{6}
$$
下标为先对独立变量取偏导，再在 $(r,rz)$ 取值。径向因子单独与这个统计量的配对为
$\Gamma_m(R,\int h\,d\sigma)=\int(h_r+z h_s)d\sigma$。
由 (5) 可代入 $h(r,s)=\chi(r) f(s/r)$ 及相应 $g$。在 $\chi=1$ 的开段，
$$
 \begin{aligned}
     \Gamma_m(R,\Phi_f)&=0,\\
     \Gamma_m(\Phi_f,\Phi_g)
        &=r^{-2}\big(\Phi_{f'g'}-\Phi_{f'}\Phi_{g'}
                            -\Phi_{zf'}\Phi_{zg'}\big).
 \end{aligned}                                                      \tag{7}
$$

## 读出形式域上的等式

取任意非零 $\eta\in C_c^\infty(\mathbb R)$ 和 $w\in\mathcal D$，则 $e^x\eta(x)w\in\operatorname{Dom}\mathsf M$。由 (5) 其乘 $\Phi_f$ 后仍在此域。在[闭形式 (1)](pencil.md#结论)中看 $\widehat\eta(\tau)\Phi_f w$ 即得 $\Phi_f w\in\mathcal D$。由闭图定理，$\Phi_f$ 在 $\mathcal D$ 图范数有界。

以 $x$ 紧支的上述测试计算 $\mathfrak a$ 的 $\Gamma$。因两槽各多乘 $e^x$，(7) 给
$$
              \Gamma_{\mathfrak a}(x,\Phi_f)=0,\qquad
              \Gamma_{\mathfrak a}(\Phi_f,\Phi_g)
                        =\Phi_{f'g'}-\Phi_{f'}\Phi_{g'}-\Phi_{zf'}\Phi_{zg'} .
$$
第一式用到 $\Gamma_m(\log R,\Phi_f)=R^{-1}\Gamma_m(R,\Phi_f)$。另一方面在测试上 $\mathfrak a=P^2+PB+C$，$P=-i\partial_x$，所以第一式是 $-i\delta_{\Phi_f}B/2=0$，第二式左边随即是 $\Gamma_C(\Phi_f,\Phi_g)$。这证明 (1)。

## 实结构的一个充分条件

楔模共轭 $J_W$ 保持所有实 $P_f$。先对非负剖面用[正向包含的模共轭关系](../action/order.md#有共同循环代数时)，再取差即可。它保持 $p,Y,R,\mathsf M$，并与各坐标平移 $V_t,T_y(a),S_t$ 的相应作用相容。由三对 Weyl 关系，在 $p,Y,x$ 表示中它是逐点的一份共轭 $j$。因 $P$ 在此共轭下反号，闭形式给
$$
          C[jw]=C[w],\qquad B[jw]=-B[w],\qquad
          j\Phi_f=\Phi_f j\quad(f\text{ 实}).
$$
若有 $jw=w$ 的 $w\in\mathcal D$，使 $\Phi_f$ 生成的含幺复多项式代数作用于 $w$ 的像在 $\mathcal D$ **图范数**稠密，则 $B=0$。确实两份实多项式 $F,G$ 给
$$
       B(Fw,Gw)=B(w,FGw)=B(Gw,Fw).
$$
此数实且在共轭下反号，故为零。再由线性和图连续性完成证明。也可只对一个实单循环子空间作此结论。仅在原 Hilbert 范数稠密未给出这种延拓。本页未从磁网证明这个充分条件，亦未去掉一次空间在 $R=0$ 上的投影。
