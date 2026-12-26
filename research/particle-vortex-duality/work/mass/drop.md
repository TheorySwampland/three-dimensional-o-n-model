# 小四次系数下全荷共用的圆盘变分问题

**研究推导，待复核。** 用[经典涡旋能量](classical.md#连续的变分数) $E_b=E_b(\kappa)$。令 $s=\sqrt\kappa$，$x=s|b|$，$\gamma_0=2\pi\sqrt2$。先在二维给出与荷数无关的估计，最后用[弱电荷主项](vortex.md#结论)转回三维。对任意 $\kappa$ 均在其允许的 $d$ 下独立取物理电荷足够小。

## 结论

令
$$
 \begin{aligned}
    Q(R)&=\inf_f 2\pi\int_0^\infty
          \big[\tfrac12(f')^2+(1-f^2)^2\big]r\,dr ,\\
    \mathcal E(x)&=\inf_{R>0}\left[Q(R)+\frac{2\pi x^2}{R^2}\right],
              \qquad \mathcal D(x)=\mathcal E(x)-\gamma_0 x .
 \end{aligned}                                                       \tag{1}
$$
取 $0\le f\le1$，在 $[0,R]$ 为零、远处为一的径向 Lipschitz 函数。可通过截断和一维光滑近似使用有限能量的局部绝对连续函数。$f=0$ 处付势能，最优磁场的代价为末项。则
$$
 \boxed{\qquad
    \frac{\mathcal D(s|b|)}{1+C\,\eta_{s,b}}
          \le E_b(\kappa)-2\pi\sqrt{2\kappa}\,|b|
                   \le \mathcal D(s|b|),\qquad
    \eta_{s,b}=\left(\frac{\mathcal E(s|b|)}{|b|}\right)^{1/2}.
       \qquad}                                                     \tag{2}
$$
对充分小的 $\kappa$ 和任意 $b\ne0$ 一致。$C$ 绝对。误差控制的是超出线性下界的部分，即使 $x$ 趋于无穷也保留边界项。$\mathcal E$ 在 $[0,\infty)$ 上递增且凹，$\mathcal E(0)=0$。有
$$
 \begin{aligned}
       \mathcal E(x)&\sim\pi/\log(1/x)
                                         &&(x\downarrow0),\\
       \mathcal D(x)&=
           2\pi\,\frac{2\sqrt2}{3}\,2^{1/4}\sqrt x+O(1)
                                         &&(x\to\infty).
 \end{aligned}                                                       \tag{3}
$$
故 $\sup_b\eta_{s,b}=\mathcal E(s)^{1/2}\to0$；当 $x\ge1$ 时还有 $\eta_{s,b}\le C\kappa^{1/4}$。$b$ 固定时 $|\log\kappa| E_b\to2\pi$，主项与整数荷数无关。若 $s|b|\to x_0\in(0,\infty)$，则 $E_b\to\mathcal E(x_0)$。本页没有假定二维极小构形本来就是径向的。

## 上界及圆盘的能量

对 (1) 固定一份试探。在原平面用半径 $R/s$ 的圆盘，磁场常值 $2b\,s^2/R^2$，外面为零，取相应角势
$b\min\{s^2 r^2/R^2,1\}\,d\theta$。标量为 $f(sr)e^{-ib\theta}$。角协变导数为零，磁场能恰是 $2\pi x^2/R^2$。可按[圆盘试探](binding.md#小于临界系数)在各固定参数下光滑逼近，得到 (2) 上界。

写 $R=\sqrt x R_0$，将 $f$ 同样按 $\sqrt x$ 改变量。梯度能不变，其余两项都是 $x$ 乘固定非负数，系数至少 $\pi R_0^2+2\pi/R_0^2\ge\gamma_0$。故 $\mathcal E$ 是仿射函数的下确界，为凹函数，且 $\mathcal D$ 不减。$x=0$ 时可在任意小内半径与稍大外半径之间按对数插值使梯度能趋零，势能同时趋零。

给 $x\downarrow0$，$L=\log(1/x)$。用 $R=xL$，外半径 $L^{-1}$，二者之间按对数插值，给
$$
                \mathcal E(x)\le\frac{\pi}{L-2\log L}+O(L^{-2}).
$$
反向只看代价至多 $2\pi/L$ 的试探。故 $R\ge x\sqrt L$。在 $[1,2]$ 内有一点 $r_0$ 满足 $f(r_0)\ge1-C/\sqrt L$，由势能上界。对 $f'$ 乘 $r^{1/2}$ 作 Cauchy–Schwarz，梯度能至少 $\pi f(r_0)^2/\log(r_0/R)$，给 (3) 首式。

当 $R$ 大时，置 $\sigma=\int_0^1\sqrt2(1-u^2)\,du=2\sqrt2/3$。有
$$
                   Q(R)=\pi R^2+2\pi R\sigma+O(1).
$$
下界用 $r\ge R$ 及 $\tfrac12(f')^2+(1-f^2)^2\ge\sqrt2|f'|(1-f^2)$。上界在 $r\ge R$ 用 $f(r)=\tanh(\sqrt2(r-R))$，一维能量密度有可积的一阶矩。先固定 $R$ 再在远处截成恒一。最小化时取 $R_*^2=\sqrt2 x$，则
$$
            \pi R^2+2\pi x^2/R^2-\gamma_0 x
                  =\pi(R-R_*^2/R)^2\ge\pi(R-R_*)^2 .
$$
因此把 $2\pi R\sigma$ 换为 $2\pi R_*\sigma$ 在下确界处至多损失常数，上界直接取 $R=R_*$。得 (3)。

## 从任意构形截取低模长部分

以下设 $b>0$。将横向长度换为 $y=sX$，$X$ 是原平面坐标。记归一后的联络为 $\widetilde A(y)=A(X)/s$，磁场变量取 $Y(y)=B(X)/s$，故
$$
      d\widetilde A=Y/s,\qquad \int Y=2\pi x .
$$
仍把标量写作 $z$，模长投影到 $[0,1]$ 后记 $\rho=|z|$，$M=1-\rho^2$。总能量及余量为
$$
 \mathcal I=\int\left[\tfrac12|D_{\widetilde A} z|^2
                                   + M^2+\tfrac12Y^2\right],
      \qquad D=\mathcal I-\gamma_0 x .
$$
只需讨论 $\mathcal I\le2\mathcal E(x)$ 的试探。由[平方配对 (2)](binding.md#小于临界系数)，当 $s\le1/(4\sqrt2)$ 时
$$
                    \int|D_{\widetilde A}z|^2\le4D .
$$
固定充分大的绝对常数 $K$，令 $\delta=K\eta_{s,b}$。对 $s$ 充分小有 $\delta<1/4$，因为凹性给 $\delta^2\le K^2\mathcal E(s)$。取光滑切口 $0\le\theta\le1$，在 $[0,1/2]$ 为一、在 $[1,\infty)$ 为零。令
$$
       w=M\,\theta(\rho/\delta),\qquad
       A_0=\int w^2,\qquad
       2\pi x'=\int wY .
$$
则有绝对常数使
$$
              |x-x'|\le C s\,\delta^{-2}T_0,\qquad
      T_0=\tfrac12\int_{\rho\le\delta}|D_{\widetilde A}z|^2 .                       \tag{4}
$$
确实在 $\rho>0$ 上记 $p=\operatorname{Im}(\bar z D_{\widetilde A}z)/\rho^2$，有 $dp=Y/s$。$(1-w)p$ 在 $\rho<\delta/2$ 上为普通的标量电流，因此在零点仍有定义，远处恒为零。微分积分给 $\int(1-w)Y=s\int dw\wedge p$，因 $dw$ 只支在 $\rho\le\delta$，$|w'(\rho)|\le C\delta^{-2}\rho$，$|p|\le |D_{\widetilde A}z|/\rho$，得到 (4)。该式也可用 $1-w$ 除以 $\rho^2$ 后作与普通电流的乘积微分，在零点无附加绕数项。

由 $T_0\le\mathcal I\le2\mathcal E(x)$，(4) 给 $|x-x'|\le C x/K^2$。故 $x'\ge x/2$，$A_0>0$。记
$$
              W=\int_{\rho>\delta}
                  \left(\tfrac12|d\rho|^2+M^2\right).
$$
由 $0\le w\le M$ 及磁场的 Cauchy–Schwarz，
$$
            \mathcal I\ge T_0+W+A_0+2\pi^2(x')^2/A_0
                                 \ge T_0+W+\gamma_0 x' .
                                                                    \tag{5}
$$
因此 $x/A_0\le C\mathcal E(x)/x$。由 (4)，将 (5) 中磁场的 $x'$ 换回 $x$ 时，损失至多
$$
            C(x/A_0)\,s\delta^{-2}T_0\le C'K^{-2} T_0\le T_0/2 .
                                                                    \tag{6}
$$
取 $K$ 足够大，上式的损失即可从已留下的 $T_0$ 支付，特别 $W\le D$。这里保留 $\int w^2$ 作为面积。若把低模长部分整块改付单位势能，其误差可能随 $x$ 线性放大。

## 径向化外部

令 $u=(\rho-\delta)_+/(1-\delta)$，低模长部分的面积记为 $A=|\{\rho\le\delta\}|\ge A_0$。在 $\rho>\delta$ 上，
$$
             |du|\le(1+C\delta)|d\rho|,\qquad
                  1-u^2\le(1+C\delta)M .
$$
以相同分布函数把 $u$ 重排成径向不减表 $u_*$。其为零的圆盘面积为 $A$，势能保持，梯度能不增。这里可由平面等周不等式直接证明。对紧支非负的 $1-u$ 取等位线，记超水平面积为 $a(t)$。在正则层用 Cauchy–Schwarz，
$$
       \int_{1-u=t}|\nabla u|\,d\ell
                 \ \ge\ \frac{4\pi a(t)}{-a'(t)} .
$$
径向表取等。若有退化层，可先在固定支撑内用有限三角网的非负连续分片仿射函数在 $H^1$ 和一致范数逼近，内部非零顶点值微扰至互异。除有限个顶点高度和零平台外，各层为多边形，上式及变量代换逐段适用。径向重排的逐点差至多原上确界差，因为水平集嵌套，故以梯度范数弱下半连续传回原函数。这样处理也保留了最终面积为 $A$ 的零平台。

将此径向表按半径缩至其零盘面积恰为 $A_0$，梯度积分不变，外部势能只会减小。取 $R=\sqrt{A_0/\pi}$，有
$$
                    Q(R)-A_0\le (1+C\delta)W .
$$
这里若重排后只在能量空间，保持该零盘，在外环作一维近似即可。用 (6) 和 (5) 遂得
$$
        \mathcal E(x)\le Q(R)+2\pi^2 x^2/A_0
                             \le \mathcal I+C'\delta D .
$$
取原试探的下确界即证 (2)。

## 整批荷的两簇阈宽

固定 $0<\alpha<1$。写 $\tau_b^{\rm cl}=\inf_{j\ne0,b}(E_j+E_{b-j})$。则
$$
      \boxed{\qquad
          \lim_{\kappa\downarrow0}
          \sup_{1\le b\le\kappa^{-\alpha}}
           \left|\,|\log\kappa|(\tau_b^{\rm cl}-E_b)-2\pi\right|=0 .
          \qquad}                                                   \tag{7}
$$
确实不妨取 $1/2<\alpha<1$。由 (2)–(3)，对任意固定 $A_*>0$，
$$
     \sup_{1\le b\le A_*\kappa^{-\alpha}}
                   |E_b-\mathcal E(sb)|=o(1/|\log\kappa|).
$$
在 $b\le s^{-1/2}$ 时，误差至多 $C|\log\kappa|^{-3/2}$。$s^{-1/2}< b\le s^{-1}$ 时至多 $C s^{1/4}$。$sb\ge1$ 时 $\eta_{s,b}\le C\sqrt s$，误差至多 $C\sqrt s\,\sqrt{sb}=O(\kappa^{(1-\alpha)/2})$。在求 $\tau_b^{\rm cl}$ 时可把两荷限制在 $A_*\kappa^{-\alpha}$ 以内。因为 $E_j\ge\gamma_0 s|j|$，取 $A_*$ 充分大，超过此界时已大于 $E_b+1$，用 $s\kappa^{-\alpha}\to\infty$ 和 (3) 即可。

在此范围只需对 $\mathcal E$ 求差。若 $1\le j<b$，凹性给
$$
   \mathcal E(sj)+\mathcal E(s(b-j))-\mathcal E(sb)
      \ge\mathcal E(s)+\mathcal E(s(b-1))-\mathcal E(sb)
      \ge 2\mathcal E(s)-\mathcal E(2s).
$$
反号拆分由单调性至少给 $\mathcal E(s)$。上界可取 $j=1$，当 $b=1$ 取 $j=-1$，分别至多 $\mathcal E(s),\mathcal E(2s)$。因为 $\mathcal E(s)\sim\mathcal E(2s)\sim 2\pi/|\log\kappa|$，得 (7)。

每个 $\kappa$ 固定后再取 $e$ 充分小，按[统一的经典主项](vortex.md#结论)及[两簇拆分的有限化](binding.md#任意高处的严格结合)，有
$$
       \lim_{\kappa\downarrow0}\limsup_{e\downarrow0}
          \sup_{1\le b\le\kappa^{-\alpha}}
           \left|\,e^2|\log\kappa|(\tau_b-m_b)-2\pi\right|=0 .
$$
这里的两簇都带非零整数荷。未断言同一 $e$ 下所有 $b$ 的结合，也未推出上述阈宽下有孤立质量原子。
