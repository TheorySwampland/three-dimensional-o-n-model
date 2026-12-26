# 两端点之间唯一的极小截面

**条件定理，研究推导待复核。** 采用[正平台的横向放大](dynamic.md#变分极限)，即 $h=h_*>0$，$F(s)=A(se_1)-hs\sim a s^p$，$1<p<2$、$a>0$。本页求出实际的次项系数及截面函数。

## 唯一流

置
$$
 \begin{aligned}
      n&=\frac1{p-1},\qquad
      c_p=\frac{n+1}{\pi(n+2)},\qquad
      \phi(z)=c_p(1-|z|^2/(n+2))_+^n,\\
      B&=a\int_{\mathbb R^2}\phi^p
              =a c_p^{p-1}\frac{n+1}{n+2},\qquad
      \sigma=\sqrt{2B/h}.
 \end{aligned}
$$
由极坐标，$\phi$ 总质量和径向二阶矩均为一。定义正函数 $r$ 于 $(0,1)$，关于 $1/2$ 镜像对称。最大半径参数 $r_*$ 及左半枝为
$$
 \begin{aligned}
       \frac12&=\frac{r_*^p}{\sigma}
                     \int_0^1\frac{dv}{\sqrt{v^{2-2p}-1}},\\
       t&=\frac{r_*^p}{\sigma}
                     \int_0^{r(t)/r_*}\frac{dv}{\sqrt{v^{2-2p}-1}}
                         \qquad(0<t\le1/2).
 \end{aligned}                                                     \tag{1}
$$

则[极限作用量 (2)](dynamic.md#变分极限) 的唯一极小流为
$$
   \boxed{\qquad
       \rho(t,y)=r(t)^{-2}\phi(y/r(t)),\qquad
                    u(t,y)=\frac{r'(t)}{r(t)}\,y\,\rho(t,y)
                         \qquad (0<t<1).
   \qquad}                                                         \tag{2}
$$
区间外均为零，横向的均方根半径是 $r(t)$。极小值
$$
            K_p=pB\int_0^1r(t)^{2-2p}\,dt
                =\frac{p}{2-p}B r_*^{2-2p}.                       \tag{3}
$$
于是对[单位点对](smooth.md#结论)，取 $\gamma=(2-p)/p$，
$$
 \boxed{\begin{aligned}
       M(D)-hD &\sim K_p D^\gamma,\\
       M'(D)-h &\sim\gamma K_p D^{\gamma-1},\\
       B_{\rm spec}(h+\delta)
           &\sim (1-\gamma)K_p
                         (\gamma K_p/\delta)^{\gamma/(1-\gamma)} .
 \end{aligned}}                                                    \tag{4}
$$
前两式于 $D\to\infty$，末式于 $\delta\downarrow0$，$B_{\rm spec}$ 取[绝对质量带](spectral.md#不除以二点的能带)的 $B(x)$，以免与截面常数混淆。真实磁通在[该页的先后极限](dynamic.md#真实磁通)按 $L^3 D^\gamma$ 指数集中到 (2)。任意近极小场只要超额为 $o(D^\gamma)$，按同样坐标变换也有该页所述的两种强收敛。

## 径向二阶矩

给任意有限作用量的 $(\varrho,w)$，按时间析取。在 $0<t<1$，$\varrho(t,\cdot)$ 几乎处处为概率密度，动能密度记 $K(t)=\int |w|^2/\varrho\,dy$。则
$$
       R(t)=\left(\int |y|^2\varrho(t,y)\,dy\right)^{1/2}
                \in H^1_0(0,1),\qquad |R'(t)|^2\le K(t).
$$
事实上，先以 $b_m(y)=\min(|y|^2,m^2)$ 作横向测试。用大球截断及光滑逼近，由连续性方程得 $f_m(t)=\int b_m\varrho$ 的绝对连续代表，两个端值都是零，因 $b_m(0)=0$。又
$$
          |f_m'|=\left|\int\nabla b_m\cdot w\right|
                                  \le2\sqrt{f_m K(t)}.
$$
先对 $\sqrt{f_m+\eta}$ 求导再送 $\eta\downarrow0$，得 $\sqrt{f_m}$ 在任意时间段的变化量不超过该段上的 $\int\sqrt K$。令 $m\to\infty$ 即得。几乎处处 $R(t)>0$，因概率密度不能只支在原点。

在固定质量一和径向二阶矩 $R^2$ 下，截面 $\varrho_0=R^{-2}\phi(y/R)$ 唯一极小化 $a\int \varrho^p$。确实 $ap\varrho_0^{p-1}$ 是一个形如 $\alpha-\beta |y|^2$ 的函数的正部。逐点支撑线与 $\varrho\ge0$ 给
$$
       a\int (\varrho^p-\varrho_0^p)
          \ge\int(\alpha-\beta |y|^2)(\varrho-\varrho_0)=0.
$$
取等由严格凸性唯一。故总费用下界为
$$
           \int_0^1\left(\frac h2 R'(t)^2+B R(t)^{2-2p}\right)dt .
                                                                    \tag{5}
$$

## 半径极小化

由 (1)，$r$ 在开区间二次可微，满足
$$
       \frac h2 r'(t)^2=B(r(t)^{2-2p}-r_*^{2-2p}),\qquad
                 h r''(t)=-2(p-1)B r(t)^{1-2p}.
$$
在左端 $r(t)\sim(p\sigma t)^{1/p}$，故 $r'\in L^2$，$r^{2-2p}$ 可积。右端同理。对 (5) 在 $r$ 处取一阶支撑线，先只在 $[\epsilon,1-\epsilon]$ 上做，再将动能的线性项分部积分。由微分方程内项消掉，边界只剩 $[h r'(R-r)]_{\epsilon}^{1-\epsilon}$。在左端 $R(t)\le\sqrt t\,\|R'\|_2$ 且 $r'=O(t^{1/p-1})$，故边界趋零，右端一样。送 $\epsilon\downarrow0$ 得到极小性。以 $r$ 乘微分方程积分得 $h\int r'^2=2(p-1)B\int r^{2-2p}$，和一阶等式合并即给 (3)。

由流线 $y(t)=r(t)y_0$，初始标签密度 $\phi(y_0)$，可知 (2) 的散度正是单位端点差，两项均取到 (5) 的下界。总作用量在非负域的有限处严格凸，因为 $a\rho^p$ 先严格控制密度，而密度相同后动能严格控制横向流，零密度处横向流只能为零。故极小流唯一。

最后 (4) 首式是[极小值收敛](dynamic.md#变分极限)。第二式用凹性在 $D$ 左右取固定倍率的弦再使倍率趋一。末式把首式上下夹在 $(K_p\pm\eta)D^\gamma$ 之间，对任意小 $\eta>0$ 优化 $D$ 即得。指数集中由好率唯一零给出，近极小场的强收敛由共同紧性和取等结论给出。
