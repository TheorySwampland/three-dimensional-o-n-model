# 正剖面在质量方程与形状上的共同实现

**修正后的限制结果，研究推导待复核。** 原尝试中将 Beta 变量和 Student 变量当作独立量的步骤不成立，保留在倒数第二节。[最后一节](#改变平均形状)改用标准化的 Student 密度作平均形状，给出[两列有号谱](mixture.md)的概率 $\nu$。模型满足[质量方程](../atlas/pencil.md)、[标准形状的二次速度](../modular/shape.md)及所需二阶矩，一次质量有原来的伸缩次数及自伴边界条件，外半径没有零特征值，归一形状的每个非空开集都有非零投影。该模型只涉及一个光面及其横过方向上的质量形式，未实现 Lorentz 局域网、[光向复制](../copy/pair.md)或某个四点函数。

## 随机半径和形状

沿用 $\delta=\Delta-1/2\in(0,1/4)$、$\alpha\in(0,\delta)$ 和 $b$ 的光滑紧支概率密度 $\chi$。另取独立的
$$
              \vartheta\sim\operatorname{Beta}(3/2,\alpha),
                \qquad \lambda=\sqrt{(1-b)\vartheta}\,.
$$
写 $\mu$ 为 $\lambda$ 的律，其支撑区间为 $[0,\lambda_*]$，$\lambda_*=\sqrt{1-\inf\operatorname{supp}\chi}<1$。在内部有光滑严格正的密度，近零密度与 $\lambda^2$ 同阶。事实上 $\lambda^2$ 的密度在零附近是其平方根乘光滑正函数，内点正则性也可在对数坐标用 $\chi$ 的光滑性。这给出
$$
      \mathbb E\lambda^2=\frac{1-\mathbb E b}{1+2\alpha}=v,\qquad
       \mathbb E\lambda^{-p}<\infty\quad(0\le p<3).
                                                                    \tag{1}
$$

再独立取有限个原子的随机形状 $\omega=(w_i,z_i)_{i=1}^n$，
$$
       w_i>0,\qquad \sum_i w_i=1,\qquad
                   \sum_i w_i z_i=0,\qquad \sum_i w_i z_i^2=1.
$$
允许任意 $n\ge2$，各以正概率取到。要用到的形状律 $\eta$ 有如下两个性质。

* 固定 $n$ 时，在所列条件的光滑流形上，它有光滑严格正的密度。
* 按形状律平均原子测度，有
$$
             \int\sum_i w_i \delta_{z_i}(dz)\,d\eta
                             =\frac{2\,dz}{\pi(1+z^2)^2}.
                                                                    \tag{2}
$$

一种构造是在单位圆上先取正数 $E_i$ 和角 $\theta_i$，满足 $\sum E_i=1,\ \sum E_i e^{i\theta_i}=0$，以整体旋转不变的光滑正密度取样。这是光滑流形，因为三个约束的微分线性无关。若线性相关，存在仿射函数在各圆点处取零且切向导数为零，非零仿射函数至多有一个这样的点，而角不能全相同。可先用一列相对紧的坐标片和光滑分割给出有限正密度，再对紧群平均。也可加入角反射平均。除去任何 $\theta_i=0$ 的零测集，变换
$$
        w_i=E_i(1-\cos\theta_i),\qquad z_i=\cot(\theta_i/2)
$$
是上述两个流形之间的光滑双射，逆式 $E_i=w_i(1+z_i^2)/2$。整体转动平均即给出 (2)。有限支撑的归一概率在[形状空间](../atlas/spectrum.md#两个切面的归一)中弱稠密。确实可先截尾、作离散条件平均保留均值，再以趋零的总权加上一对远处对称原子补足二阶矩。因此所有非空相对开集都有正概率。

固定 $w$，$z$ 是内积 $\langle h,k\rangle_w=\sum_i w_i\overline h_i k_i$ 下与常向量垂直的单位球面。以下 $\nabla_\omega$ 只取这个球面的梯度，保持 $w$ 不动。$n=2$ 时梯度为零。对 $\Phi_f(\omega)=\sum w_i f(z_i)$ 有
$$
       \nabla_\omega\Phi_f\cdot\nabla_\omega\Phi_g
             =\Phi_{f'g'}-\Phi_{f'}\Phi_{g'}
                        -\Phi_{zf'}\Phi_{zg'} .                    \tag{3}
$$
这是从两个导数向量各减去常向量与 $z$ 分量的内积。

## 共同的形式

取
$$
 \mathcal K=L^2(r^{2\delta-1}dr\,d\mu\,d\eta),
           \quad r>0,\qquad R=r\lambda .
$$
一次嵌入 $J$ 在半径表示下就是 $h(r)\mapsto h(r)$，额外两组变量上取常数。一次半径为 $R_1=r$，所以任一同阈值的 $R_1$ 下区间都嵌入 $R$ 的下区间。伸缩把 $r$ 按长度改变。以
$$
   \boxed{\quad
       \|\mathsf M F\|^2=\int
       \left(|\partial_r F|^2+\frac{1-\lambda^2}{r^2}
                                 |\partial_\lambda F|^2
                    +\frac1{R^2}|\nabla_\omega F|^2\right)
                   r^{2\delta-1}dr\,d\mu\,d\eta
      \quad}                                                       \tag{4}
$$
定义非负质量算子。这里取具有这些平方可积弱导数的最大形式域。局部坐标中密度与各项系数光滑严格正，逐片看分布导数即得闭性。内部紧支光滑函数给稠定性。对 $w$ 无需任何导数。

对 $\lambda,\omega$ 取平均是图范数收缩，且形式与均值零部分正交。因此 $J$ 的像约化 $\mathsf M$，其上质量平方是一次径向 Neumann 算子
$$
              -\partial_r^2-(2\delta-1)r^{-1}\partial_r .
$$
精确地，每枚高斯 $e^{-\beta r^2}$ 在该算子域内并有通常的微分值。零端边项由 $r^{2\delta-1}\partial_r e^{-\beta r^2}\to0$ 且形式域函数有有限零端值，后者用 $\int_0^1r^{1-2\delta}dr<\infty$。无穷端可以光滑截断。故[一次 Hankel 对合及其图核心](../atlas/causal.md#标量的一次坐标)把这份算子变成乘 $m^2$。$\mathsf M$ 与伸缩按质量变换。

式 (4) 的梯度给 $\Gamma(R,R)=\lambda^2+(1-\lambda^2)=1$，$\Gamma(R,\Phi_f)=0$。因此 $\cos(t\mathsf M)$ 关于 $R$ 有速度至多一的有限传播。直接证明是把三项带系数的闭梯度合为 $\mathcal D$，对块自伴算子
$$
                 \begin{pmatrix}0&\mathcal D^*\\
                                      \mathcal D&0\end{pmatrix}
$$
用有界一阶 Lipschitz 函数 $g(R)$。两槽同乘 $g(R)$ 保持域，交换子范数至多 $\operatorname{Lip}(g)$，且与乘子交换。这由乘积法则及伴随关系得到。以 $e^{a g(R)}$ 共轭酉群，其范数至多 $e^{|at|\operatorname{Lip}(g)}$，对分隔两段的截断距离函数取 $a\to+\infty$ 即得有限传播。第一槽的压缩就是所述余弦。

再添横向中心 $Y$ 及梯度 $\partial_Y$。对 $F_f=\sum w_i f(Y+R z_i)$，正交分解到常向量、$z$ 及其余切向量给
$$
                     \Gamma(F_f,F_g)=F_{f'g'} .                     \tag{5}
$$
故取 $4pP_u=-\partial_Y^2+\mathsf M^2$ 和 $P_f=p F_f$，就有[光面相位的精确速度](../action/speed.md)的二次项。对有界导数的实函数可直接在 (4) 乘 $e^{itP_f}$ 求导。二次剖面则在二次矩有限的共同形式域内作同一证明。这里没有给出把这些酉群解释为模平移的代数。

## 算子笔的严格虚移

以 $x=\log R$ 为坐标，乘 $r^\delta$ 成 $L^2(dx\,d\mu\,d\eta)$。外楔交的[质量形式](../modular/pencil.md)在这里可直接计算。对 $x$ 紧支的向量，先乘 $R$ 再读 (4)，取 $x$ 的 Fourier 变量 $\tau$，得到
$$
 \begin{aligned}
 A_\tau[\xi]=\int\big(
      &\lambda^2(\tau^2+(1-\delta)^2)|\xi|^2\\
      &+(1-\lambda^2)|(\lambda\partial_\lambda+1+i\tau)\xi|^2
                        +|\nabla_\omega\xi|^2\big)\,d\mu\,d\eta .
 \end{aligned}                                                       \tag{6}
$$
第一行来自对 $r^{-\delta}e^x h(x,\lambda,\omega)$ 取 $r$ 导数，第二行第一项在固定 $r$ 处对 $\lambda$ 求导，故还要加 $\partial_x$。实频最高次项为 $\|\xi\|^2$，给出同域闭二次形式 $A_\tau=C+\tau B+\tau^2$。每个形状乘子与一次项形式交换，$C$ 的形状双交换子恰为 (3)。

在一次 $\log r$ 坐标的频率 $z$ 上，因 $x=\log r+\log\lambda$，有
$$
    u(z)=\lambda^{-iz},\qquad
       \|u(\tau)\|^2=1,\qquad \|u(\tau+i)\|^2=v .
$$
事实上 $u$ 在 $\Im z>-3/2$ 内形式范数全纯，来自 (1) 的零端幂。对 (6) 极化后代入 $z+i$，第二槽取 $u(z)$，含 $\lambda$ 导数的项完全消失。得到
$$
      A_{z+i}(a,u(z))
          =((z+i)^2+(1-\delta)^2)\langle a,u(z+2i)\rangle .
$$
这正是[质量形式方程 (2)](../atlas/pencil.md#结论)，包括 $z=-i\delta$ 的零因子。所引的下界 (3) 由 (6) 第一行及 Cauchy 直接得出。因 $\lambda\le\lambda_*<1$，$\|u(iT)\|$ 甚至指数趋零。若要与[整锥贴边谱 (3)](../atlas/spectrum.md#结论)对应，则该式右侧的标准部分必须在一次上为零。

## 压缩到同一份概率时的独立性错误

从共同测度取相对中心的位置，对 $J$ 压缩，
$$
     \left(J^*\sum_i w_i h(R z_i)J\right)(r)
        = \int h(r\lambda z)\frac{2\,dz}{\pi(1+z^2)^2}\,d\mu(\lambda).
$$
原尝试将右侧识别为[正剖面](mixture.md#结论)的 $\int h(r\sigma)\,d\nu(\sigma)$。其理由如下。(2) 的实变量可写成
$\epsilon\sqrt{X/Y_0}$，其中 $\epsilon$ 是均匀符号，$X,Y_0$ 独立且分别为形状参数 $1/2,3/2$ 的单位率 Gamma 变量。取另一独立的形状参数 $\alpha$ 的 Gamma 变量 $Y_1$，则 $Y_0/(Y_0+Y_1)$ 与 $Y_0+Y_1$ 独立，前者有 $\vartheta$ 的律。将原变量乘 $\sqrt{Y_0/(Y_0+Y_1)}$ 后所得随机量为 $\epsilon\sqrt{X/(Y_0+Y_1)}$，其密度正比于 $(1+z^2)^{-2-\alpha}$。但这个乘子与 $\epsilon\sqrt{X/Y_0}$ **并不独立**。真正的独立乘积 $\lambda z$ 的密度在无穷远等价于 $(2/\pi) E[\lambda^3]\,|z|^{-4}$，三阶绝对矩无穷，而所需的 $\nu$ 有有限三阶绝对矩。故这一识别失败。

特别，单从 $\int|\sigma|^{-2\delta}\,d\nu<\infty$、$B_o=1-v$ 为严格正常数、无零半径及质量形式方程，仍不能推出矛盾。这里还满足整份形状的二次微分关系。新约束可以来自真实磁场各光面之间的关系，也可以来自真实磁词在同一片光面上的共同作用。

## 改变平均形状

以下同时更换 (1)、(2) 的两份独立概率。取 $b$ 的光滑密度 $\chi$ 在某一个闭内段的内部严格正，在该段以外为零。令
$$
    \lambda=\sqrt{\frac{1-b}{1+2\alpha}},\qquad
    p(z)=\frac{\Gamma(2+\alpha)}
        {\sqrt{\pi(1+2\alpha)}\,\Gamma(3/2+\alpha)}
               \left(1+\frac{z^2}{1+2\alpha}\right)^{-2-\alpha}.
$$
用新的 $\lambda$ 律作 $\mu$，它的支撑是 $(0,1)$ 的闭内段，(1) 的二阶矩不变，负矩现有任意阶。$p$ 是均值零方差一的严格正光滑密度。用[有限原子形状实现 (1)](../pairball/shape.md)选 $\eta$，把 (2) 右端换成 $p(z)\,dz$。这一选择保留所有 $n$ 和每个相对开集的正质量，不再要求形状来自圆周上的均匀转动。

式 (3) 只用固定权重下的几何。式 (4) 在新支撑的内部仍以最大弱导数域给出闭形式。对两个额外变量取平均及算出 (5)、(6) 的步骤不变，$\lambda$ 的两个端点没有施加 Dirichlet 条件。$u(z)$ 现在在整平面上形式范数全纯。最后，独立的 $\lambda$ 和密度 $p$ 的实变量相乘，才确实是 $\sqrt{1-b}\,s$，$s$ 的密度正比于 $(1+s^2)^{-2-\alpha}$。故本次的形状压缩给出所需的 $\nu$，包括所有有界连续测试。
