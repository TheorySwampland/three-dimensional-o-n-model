# 大窗实场响应与跨尺度根表的剩余质量

**研究推导，待复核。** 三维最近邻零场单位球面，任意固定有限 $N\ge3$，在偶周期磁化率端点先取原温度周期热力学极限 $\pi$。假设 W，沿[重叠窗](anchor.md#结论)的宽二荷纪录 $r\ll s$，内端有向外正则半径。写 $g_R=G(0,R e_1),\ d_R=b_R/g_R$，$\theta=d_s/d_r\to\theta_*\in[0,1]$。用[大窗磁谱](../frame/escape.md#结论)的固定非负非零光滑紧支窗 $w_i\propto w_0(i/s)$，$G(w,w)=1$，$z=X+\mathrm iY$。记
$$
        m_w(t)=\pi_{2t X_w}X_w,\qquad
      \frac{m_w(t)}t=\int\frac{\nu_w(da)}{1+t^2 a} .
$$
$\nu_w$ 为概率。这里 $\theta$ 保留实际比值，允许 $\theta_*=0$。

## 结论

取[同号幂的相乘](scaled.md#结论)的所有固定阶系数极限 $\ell_j$。定义
$$
      \Phi(u)=\theta_*+\sum_{j\ge1}\ell_j u^j/j!,\qquad
           A(r,s)=\lim_{j\to\infty}\ell_j^{1/j}.
$$
$A(r,s)$ 在给定的两列及共同子列上取值。下文证明极限存在。置 $a_0=\theta^2 g_s/g_r$，有
$$
   \boxed{\begin{aligned}
        \limsup \frac{m_w(t)}{t\theta}
          &\le A(r,s)
                       &&(\liminf t^2 a_0>0),\\
        \limsup \frac{\nu_w[0,L a_0]}{\theta}
          &\le A(r,s)&& (L<\infty\text{ 固定}),\\
            A(r,s)&\le \frac1{1+\sqrt{1-\theta_*}} .
    \end{aligned}}                                                   \tag{1}
$$
若 $l\ll r\ll s$ 满足所引三层条件，则
$$
                A(l,s)=A(l,r)A(r,s).                               \tag{2}
$$
特别地，只要在 $r,s$ 间可以插入任意多个各自至少降一半的荷比段，右端上界可改为零，因而 $m_w(t)/t=o(\theta)$，$\nu_w[0,L a_0]=o(\theta)$。若有一段允许[任意细分](interpolate.md#细分条件)且该段的极限比严格小于一而大于零，也有同一结论。对这些插入，每次只用固定有限个宽纪录并取共同子列，需在每条相乘公式的内端有向外正则半径，可以按[内侧再取](../blocktilt/inside.md#内侧再取一份纪录)处理所插中间尺度。

与[未放大磁谱界](../frame/escape.md#结论)相比，$\theta_*=0$ 时 (1) 把尺度再缩小 $\theta^2$，把所读的质量再除以 $\theta$。这一步使用对数导数，因而一枚大的倒根不会额外付出对数因子。

## 有限图上的斜率

对任意有限铁磁球面图、任意两份非负窗 $f,w$，令
$$
   F(p,q)=\log\langle\exp(z_p+\bar z_q)\rangle,\qquad
               m_{f|w}(t)=\langle X_f\rangle_{2t X_w}.
$$
则
$$
       \boxed{\qquad
         \frac{m_{f|w}(t)}t\le
             \frac{d}{dx} F(x f,w)+\frac{x}{t^2}G(f,f)
                               \qquad(x,t>0).
                         \qquad}                                  \tag{3}
$$
事实上对 $u\ge0,\ q\ge0$，
$$
                    F_{p_f q_f}(u f,q)\le G(f,f).
$$
这是因为 $u\mapsto F_{q_f}(u f,q)$ 在正半轴凹。按[反号的一元留数](../frame/slope.md#一元留数的两次用法)，在非负系数的稳定逼近上它为常数加线性项，再减去各个 $c/(u+b)$，$c\ge0,\ b>0$。导数不增。过逼近极限后在 $u=0$ 的导数恰为 $G(f,f)$，由总荷相消可见，与 $q$ 无关。

在真实场上加 $2uX_f$，同一读数的均值不减，由方差非负。再用[同号二阶符号](../spur/field.md#一侧荷源)，得到
$$
 \begin{aligned}
    m_{f|w}(t)
      &\le F_{p_f}(tw+uf,tw+uf)
         \le F_{p_f}(uf,tw+uf)\\
      &\le F_{p_f}(uf,tw)+uG(f,f).
 \end{aligned}
$$
取 $u=x/t$，总荷配平给 (3)。这一步不需沿 $w$ 增场时 $X_f$ 的均值单调。固定格距过热力学极限即可用于 (1)。

## 最大根之外

设 $f=f_y$ 为[固定倍率平滑](../frame/escape.md#固定倍率的平滑)使用的 $Kr$ 级格胞概率窗，中心 $y\in Q_{Cs}$，$K$ 先固定，$L_y=G(f_y,w)\asymp\sqrt{g_s}$。置
$$
       Z_y(x)=\pi e^{x z_{f_y}/L_y+\bar z_w},\qquad
               \Phi_y(u)=\theta Z_y(u/\theta).
$$
由[重叠窗 (1)](anchor.md#结论)，$\Phi_y$ 每阶系数一致趋于 $\Phi$ 的系数。常数及一次项分别为 $\theta,1$，二次导数趋一。高阶导数由 Newton 对数凹至多为 $2^{j-1}$，故在复紧集连同导数一致收敛。极限不依赖 $K$。

若 $\theta_*>0$，由[根表](interpolate.md#同一对窗的无碰撞概率)，
$$
       \Phi(u)=\theta_* e^{A u}\prod_k(1+\beta_k u),
       \qquad\beta_k,A\ge0,\quad
       A+\sum\beta_k=1/\theta_*,\quad
       \sum\beta_k^2=(1-\theta_*)/\theta_*^2 .
$$
取倒根降序的逐项极限即可，趋零的小根的平方和一致可忽略，剩余一次质量给指数项。这给 $A\le 1/(1+\sqrt{1-\theta_*})$。

若 $\theta_*=0$，在 $Z_y$ 的根表中把最大倒根 $\gamma$ 单独取出。设 $v=1-\gamma$，包括剩余指数质量。由倒根平方和 $1-Z_y''(0)$，先有 $v\le Z_y''(0)=O(\theta)$，再有
$$
         \theta(1+o(1))=Z_y''(0)=2v+O(v^2).
$$
因而 $\theta(1+\gamma u/\theta)\to u$，其余各倒根在 $\theta$ 单位下的和加上剩余指数参数趋于 $1/2$。同样取极限得
$$
       \Phi(u)=u e^{A u}\prod_k(1+\beta_k u),
            \qquad A+\sum\beta_k=1/2 .
$$
例如 $\ell_3=0$ 时，只余一枚 $\beta_1=1/2$，且 $A=0$。

两种情形均有 $A=\lim_{u\to\infty}\Phi'(u)/\Phi(u)=\lim_{j\to\infty}\ell_j^{1/j}$。前者由支配收敛。后者的下界只留指数，$\theta_*=0$ 时还保留一次因子；上界先截断到有限个最大的倒根，其余因子按系数用一次指数上控，有限次多项式只付 $j$ 的固定次幂。再放开截断即可。这也由[逐阶相乘 (1)](scaled.md#结论)给 (2)，不要求各 $\ell_j$ 非零。可细分且比值严格介于零一时，$\ell_j=\theta_*^{(j-1)(j-2)/2}$，故 $A=0$。

## 回到大窗

在 (3) 取 $f=f_y$ 和 $x=u/(\theta L_y)$，得到
$$
        \frac{m_{f_y|w}(t)}{tL_y\theta}
           \le \frac{\Phi_y'(u)}{\Phi_y(u)}
                  +\frac{uG(f_y,f_y)}{t^2 L_y^2\theta^2}.
$$
给定 $\liminf t^2 a_0>0$，最后一项在先送格距、再送 $K\to\infty$ 时一致消失，因 $G(f_y,f_y)/g_r$ 在此取限次序趋零，见所引平滑估计。

要在左边恢复 $w$，不能在未除 $\theta$ 的读数上只保留 $o(1)$ 的绝对误差。取 $w_y^+=\sup_{|x-y|\le C_\phi Kr} w_x$，半径覆盖 $f_y$ 的支撑。由平移平滑，$\sum_y f_y(x)=1$，故 $\widetilde w=\sum_y w_y^+ f_y\ge w$ 逐点。由光滑性，
$$
    \|\widetilde w-w\|_1\lesssim Kr/(s\sqrt{g_s}),\qquad
          \sum_y w_y^+ L_y=G(\widetilde w,w)=1+o(1)
$$
其中第二式用 $\sup_xG(x,w)\lesssim\sqrt{g_s}$。各点真实磁化非负，故上式两边乘 $w_y^+ L_y$ 再求和即得到 $m_w(t)/(t\theta)$ 的上界。先格距、后 $K$，最后 $u\to\infty$，证明 (1) 首行。取 $t^2=\epsilon/a_0$，再由正谱有 $\nu_w[0,L a_0]\le (1+\epsilon L)m_w(t)/t$。最后送 $\epsilon\downarrow0$ 即得第二行。
