# 比分量数稍大的比较半径在两相内的用法

研究推导，待复核。取[共同窗口](half.md)的
$$
      d=NG_0-\sigma-\beta,\quad |d|\le N^{-2/5},\qquad
      \gamma=10^{-12},\qquad L=N^{1+\gamma}.
$$
不限制磁化与可和性。用 $g$ 表示零场周期极限的二点，$U$ 表示无质量格林核，$b=\beta/N,\ G=U/b$。记号 $\lesssim_\circ$ 允许任意小的固定正幂 $N^\epsilon$。

取 $f_L$ 为偶非负光滑概率权，支撑在 $Q_{L/100}$，每个固定阶 $k$ 的差分至多 $C_k L^{-3-k}$。置
$$
      a_0=\lceil 4L\rceil e_1,\qquad
      \mu=-\beta\mathcal Lg(a_0)/g(a_0),\qquad \Gamma=f_L*g .
$$
存在 $0<e\lesssim_\circ L^{-2}$ 使
$$
 \boxed{\begin{aligned}
      |(\beta\mathcal L+\mu)g(x)|
        &\le \big(C_\epsilon N^\epsilon\langle x\rangle^{-2}+e\big)g(x)
                   +C N^{-14} &&(x\ne0),\\
      |(\beta\mathcal L+\mu)\Gamma(x)|
        &\le e\Gamma(x) &&(|x|_\infty\ge 2L).
 \end{aligned}}                                                     \tag{1}
$$
其中 $e$ 可直接取第二行与第一行远区所需的最小上界再加 $L^{-2}$。有 $-e\le\mu\lesssim_\circ N^{-9/5}$，在有序点 $|\mu|\le e$。同时[平方根环带](annulus.md)的 (1) 在整个上述温区成立。

## 远端与近区的初值

先取旧半径 $h=N^\lambda$，$\lambda<1$ 充分接近一。以 $\mu_h,e_h,\Gamma_h$ 记[旧比较](half.md#证明)的中心值、误差及光滑源。在可和点，$\mu_h+2e_h=\beta t$ 且 $N\sqrt t\lesssim_\circ N^{-2/5}$。在其余点 $|\mu_h|\le e_h$，由外区的上下比较。故
$$
   |\mu_h|\lesssim_\circ N^{-9/5},\qquad
   |\mathcal L\Gamma_h|\lesssim_\circ N^{-14/5}\Gamma_h
                              \quad (|x|_\infty\ge2h).
$$
又 $\Gamma_h$ 在相同外区与 $g$ 可比，按[原内点估计](cancel.md#初始界的半径)得 $g(a-u)\asymp g(a)$，只要 $|a|_\infty\ge H,\ |u|\le c H,\ N\le H\le L$。固定倍数的位移只要整个区域仍在外区且与其内边界相隔至少 $cH$ 即可用有限步。因而 $\Gamma\asymp g$ 在 (1) 的外区成立。

对 $H$ 以上的点源，取 $g(a)\ge N^{-14}$，或[允许距离](length.md#归一化的内插)内的任意正分母。用原三方向反射内插，分母已可比，故可用到半径 $cH$。对 $H=L$ 时的 $\Gamma$ 源直接用[光滑权平移](smooth.md#远端带光滑权时的三个窗口)，内插没有误差。固定分母时各个远源位移的 $k$ 阶差分给 $O_*(H^{-k})$，导数落在权上即可。此处和下文固定次数的测试都可内缩固定倍数。

[旧窗口 (3)](half.md)给
$$
   |g(x)-G(x)|\lesssim_\circ \frac1{N\langle x\rangle}+N^{-7/5}.
$$
特别在内区有 $g(x)\lesssim1/\langle x\rangle$，在全格的平移盒上有相应平均界。取新近区时，[旧归纳](propagate.md)中仍用 $\lambda<1$ 的测试半径，给出[近区 (3)、(4)](reach.md#可调用的估计)以及同页 (5)，原证明只需要上述输入。这里 (4) 中第二式的两源差不含 $\mu_h$。对光滑源说明 (6) 的奇部分。令 $P(u)$ 为将该文的两份相反源各按相反位移平移后、分母不动的奇部分。则
$$
 \sup_{|u|\le cH}|P(u)|\lesssim_\circ B/N,\qquad
       \sup_{|u|\le cH}|\nabla^k P(u)|\lesssim_k H^{-k},
 \quad B=1+\langle i-j\rangle(\phi_i+\phi_j).
$$
第一式是 (5) 结合分母可比性，第二式用光滑权及[指定腿的粗界](cumulant.md#结论)。在长 $l=H N^{-\epsilon}$ 的单坐标区间作 $k-1$ 次离散 Taylor 展开，以 $k$ 个近等距节点估计多项式的一次差分，得
$$
        |\nabla P|\lesssim_{\epsilon,k}
              l^{-1}\big(\sup|P|+C_k(l/H)^k\big).
$$
取 $k>2/\epsilon$ 即有 $O_\circ(B/(NH))$。偶部分用直接的二阶差分，这就给光滑源的 (6)。因此[几个固定标签](short.md)也可用，所需的高阶累积量在远点的一阶差分同样落在权上。

## 各处的核误差

[换核](reach.md#近区)现在按
$$
       |M_l(v)|\lesssim_\circ
          K(v)\big(N^{-1}\langle v\rangle^{-1}+N^{-7/5}\big),
       \quad
       \|M_l\|_1\lesssim_\circ N^{-1}+l N^{-7/5}                    \tag{2}
$$
处理，$l$ 是测试半径。第一式的求和见[环带的逐行估计](annulus.md#换核)。以下给出对[超过一次幂半径的计算](surpass.md)所需的调整。其它 $g-G$ 的上确界仍为 $O_*(1/N)$。

* [小插入窗](disperse.md)中 $h\le N^{0.357}$，故 (2) 的绝对和是 $O_\circ(N^{-1})$。在 $k\le N^{0.454}$ 的测试中用 $O_\circ(k^{-2})$ 即够。
* [宽插入窗](cluster.md#两边星与响应)中用 $l=s^{1/2}d^{-1/20}$ 的第一个对角测试，若只将 (2) 乘初始粗界 $\phi$，可能多出 $N^{1/10}$。再代回一次，所付的常数项至多 $O_\circ((N^{-9/10})^2\phi)$，峰项 $1/(s(d+|x-z|)^2)$ 卷积后是 $O_\circ(1/(sN))$，由 $K*K\lesssim1$。二者都在 $O_\circ(\phi/l^2)$ 内。其它测试半径至多 $s^{2/5}$，费用无变化。
* [参考边比较](reference.md#两种测试的费用)中 $l=s^{1/2+1/20000}$ 时，(2) 乘初始界 $O_\circ(1/s)$ 为 $O_\circ(\phi/l^2)$ 以内。其余测试半径小于 $N^{2/5}$。至于[扣截距](gain.md)，该证明只用原有的 $O_*(l/N)$。
* [双窗换核](excess.md#分部与换核)中 $h=N^{69/100}$。核第一项计算不变。第二项绝对和是 $O_\circ(N^{-71/100})$，乘 $N^{-3/8}$ 在 $s\le N^{1/100}$ 足够，乘 $s^{-3/2}$ 在 $s\ge N^{3/5}$ 足够。中间区间的两插边定位将原来的 $N^{1/5}/s$ 换成 $N^{3/10}/s$，总费用至多 $O_\circ(N^{-11/10}(1+hN^{-2/3})/s)$。

最后 $|1-\delta-H_P(p)|=|\mu|\lesssim_\circ N^{-9/5}$，由原点恒等式、$g(a_0)\asymp L^{-1}$ 及旧比较。这足以乘 $r$ 的 $O_\circ(1/s)$ 双窗平均。由此[双窗 (1)](excess.md)不变。外测试的换核为 $O_\circ(N^{-2}(N^{-1}+H N^{-7/5}))$，足够。按[外层分格与相减](surpass.md#更宽的窗口)得每对允许远源的相对 Laplace 值相差 $O_\circ(H^{-2})$，包括 $\Gamma$ 与参考点源在 $H=L$ 时的比较。结合 $H<N$ 时的旧比较，以及在 $g(x)<N^{-14}$ 处的 $|\beta\mathcal Lg(x)|\lesssim g(x)$，即得 (1)。$\mu$ 的下界及有序点双侧界由 $\Gamma$ 正性和远处极限给出，见[原比较](bulk.md#同一个远端方程)。

在[平方根环带](annulus.md)中，参考点的相对误差换为 $O_\circ(N^{-9/5})$，乘 $g(a)$ 后足够。接触行的一次差分换成 $O_\circ(1/(NA^2)+N^{-7/5}/A)$。记该文内半径为 $l=A^{999/1000}$，两段换核费用改为
$$
  O_\circ\left(A^{-3}(N^{-1}+l N^{-7/5})
                          +1/(Nl^2)+N^{-7/5}/l+N^{-5/2}\right).
$$
其中常数余项 $N^{-3/2}$ 在半径 $N^{79/100}$ 内卷积 (2) 还给 $O_\circ(N^{-3/2+79/100-7/5})$，也在所需范围内。其余步骤相同，证明环带结论。
