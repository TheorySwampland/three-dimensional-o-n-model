# 另一枚任意弱腿在新增整桥后的强场系数

**研究推导，待复核。** 在[未加权一桥](persistent.md#有限图列)的有限图列上，$f$ 为终窗，$y$ 是原活动端，$r>0$，$G,a>0$，$\mu$ 为从当前图打开 $f\to f$ 的未归一普通桥测度。这里另取若干非负窗 $x$，各自除回 $V(x,f)>0$。这些量可以很小，不要求 $V(x,x)$ 在归一后有界。取窗在新增桥以前。

## 每一条未加权整桥上的公式

$K_s$ 表在实场 $tX_f$ 下的横向二点，$t=\sqrt{2s}$，$s\ge0$。对归一后的 $x$，取子列使下面的 $p_x\in[0,1]$ 存在，
$$
          K_s(x,f)\longrightarrow
                     p_x+\frac{1-p_x}{1+a s}.
$$
此式来自[单腿交错 (3)](../traceaxis/tilt.md#与普通源相同的交错)，因为只有一枚非零极限根参数。$p_x$ 是先取图列极限再送 $s\to+\infty$ 的响应，以下称背景。特别 $b=y/r$ 给 $p_b=0$。

在任一共同聚点保留 $Z=V_\Gamma(b,f)$、$W_x=V_\Gamma(x,f)$、$K_{\Gamma,s}(x,f)$ 的极限，记聚点测度为 $\lambda$。相应整函数也可以保留。则
$$
  \boxed{\quad
       K_{\Gamma,s}(x,f)=
          \begin{cases}
             p_x+(W_x-p_x)/(1+a Zs),& Z>0,\\
             W_x,& Z=0 .
          \end{cases}
             \quad}                                                 \tag{1}
$$
特别 $W_x\ge p_x$ 于 $Z>0$。这里对新增桥的原始测度取极限，不把 $Z$ 放进测度。进一步有
$$
 \boxed{\begin{aligned}
     &\int W_x\,d\lambda=G+a p_x,\\
     &\int_{\{Z=0\}}(W_x-p_x)^2\,d\lambda
                       \le a p_x^2-c_x,\qquad c_x\ge0 .
 \end{aligned}}                                                     \tag{2}
$$
$c_x$ 只需新增桥前的一份同号二荷，定义如下，
$$
        \lim\frac{e^{-Gs}}{2s}
             \left\langle(X_x^2-Y_x^2)e^{\sqrt{2s}X_f}\right\rangle
                              =b_x+c_xs .
                                                                    \tag{3}
$$
在存在所需一次项的同一子列上可再取限。$b_x$ 与活动端 $b$ 无关。若 $p_x=0$，甚至有 $W_x=Z$ 几乎处处。允许对任意固定有限组如此取窗。

## 证明

(3) 的左边是两根同号外腿的插入。具体地，以 $z=(X+\mathrm i Y)/\sqrt2$ 写 $t X_f=\sqrt s(z_f+\bar z_f)$，则除去 $e^{-Gs}$ 后的式子就是
$\langle z_x^2 \exp(s z_f+\bar z_f)\rangle$。常数项不超过一，用 $V(x,f)=1$ 及[抽取同号起腿](../traceaxis/exchange.md#全部负腿取真实终点窗)。沿 $z_x$ 连取两次同号偏导，前后与原配分的负根参数只错开至多两位，见[任意根数的交错 (3)](../cascade/remaining.md#剩余磁窗仍有负根乘积)。故常数项趋正时仍有同一指数且至多一枚根，常数项趋零时整个极限为零。这证明 (3)，并给 $0\le c_x\le a b_x$。

[未加权多桥的矩界 (4)](vanish.md#余表上的统一矩)对探针 $x$ 给 $W_x$ 一致二阶界。插入一根 $x$ 的式子再用单腿交错，在每个紧集都可保留聚点，未归一的一次矩可传递。事实上
$$
             \int W_x\,d\mu
                      =\left.\frac d{ds}\right|_{s=0}
                    \frac{\langle X_x e^{tX_f}\rangle}t .
$$
初始式极限为 $e^{Gs}(1+a p_x s)$，可得第一行。

由[未加权公式 (2)](persistent.md#有限图列)和交错，在 $Z>0$ 时已知 (1) 有右端的形式，但背景可以先是某个 $P_x\in[0,W_x]$。在 $Z=0$ 时已无额外根，故 $K_{\Gamma,s}(x,f)=W_x$。对 $W_x=0$ 直接用横向响应不超过零场值。

在[有号反向实场 (1)](../plateau/current.md#带场的二次型界)用非负探针 $x$。右侧的 $K_s(x,x)-\operatorname{Var}_s X_x$ 写成均值平方减同号腿矩，故即使 $V(x,x)$ 很大也可按 (3) 取限。将不等式乘 $1+a s$，取下极限，
$$
 \begin{aligned}
  &\int(1+a Zs)
       \left|K_{\Gamma,s}(x,f)-\frac{1+a p_xs}{1+a s}\right|^2d\lambda\\
  &\hspace{20mm}\le
       \frac1s\left(\frac{(1+a p_xs)^2}{1+a s}-b_x-c_xs\right).
 \end{aligned}                                                       \tag{4}
$$
右侧趋于 $a p_x^2-c_x$。左侧在 $Z>0,\ P_x\ne p_x$ 时被积量发散，故必须 $P_x=p_x$。在 $Z=0$ 的部分取下极限就是 (2) 的第二行。最后若 $p_x=0$，可在[未加权一桥 (1)](persistent.md#有限图列)将 $b$ 直接换成 $x$，得到 $G+aW_x=V_\Gamma(f,f)=G+a Z$。

## 真格点的价钱

取[首达当前图的球谐公式](../fock/charge.md#结论)的三维零场最近邻单位球面，固定整数 $N\ge3$，偶周期磁化率端点 $\beta_*$ 的原温度周期热力学极限。假定 W，沿 $3/2<\rho<2$ 宽纪录及共同分离子列按首达报告取确定性候选列。令 $f=h$，取正侧真点 $x$ 在与终窗有正间隙的固定内紧区，允许由报告选择。此时暂撤去 $V(x,f)$ 的归一，点腿仍用 $\sqrt{2/g_R}$。记
$$
       p=(G*f)(x),\qquad \delta=\lim b_R/(\sqrt2 g_R)\in[0,1].
$$
由该文 (1) 在 $p=1$ 的次数及其 (2)，背景为这里的 $p$，(3) 的一次项按未归一单位恰为 $a\delta p^2$。确实 $X_x^2-Y_x^2=2\operatorname{Re}z_x^2/g_R$，此处 $z_x=s_x^1+\mathrm i s_x^2$。因而
$$
   \boxed{\qquad
       V_\Gamma(x,f)\ge p\quad(Z>0),\qquad
       \int_{\{Z=0\}} (V_\Gamma(x,f)-p)^2\,d\lambda
                                \le a(1-\delta)p^2 .
        \qquad}                                                     \tag{5}
$$
左端各量都是聚点值。尤其 $\delta=1$ 时没有平方损失。若消失部分质量取到 $a$，则 (5) 也保证在该部分的归一均值至少为 $(1-\sqrt{1-\delta})p$。这里的真点在新增整桥以前选择；尚未把 (5) 改为看完这条桥以后选择的点态估计。
