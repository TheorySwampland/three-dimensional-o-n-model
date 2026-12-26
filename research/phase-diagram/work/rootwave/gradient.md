# 总角流的第四累积量及平面外平方给出的首项

研究推导，待复核。取三维最近邻模型的任一有序紧区间，固定 $N\ge2$，正场 $hX$，$Y$ 为一根横轴。在偶周期立方体上取第一格轴为时间，写 $V$ 为体积，$I$ 为 $X,Y$ 平面的 Fourier 整数流在全部正时间键上净量之和。此处有实场腿，$I$ 不除以边长。给定所有平面外分量 $z$ 的条件律是弱化的圆周图。令
$$
    K_z=\operatorname{Var}(I\mid z),\qquad
    C_z=\kappa_4(I\mid z),\qquad
    R=h^{-1/2},\quad m=m_*(\beta),\quad
      \lambda=m/\rho,\quad A=m^2/\rho .
$$
$\rho$ 为零场体刚度。先固定 $h$ 送体积趋无穷，再令 $R\to\infty$。

## 结论

任意 $\epsilon>0$ 有
$$
 \boxed{\begin{aligned}
    \lim_{V\to\infty}\kappa_4(I)/V
            &=\frac{3(N-2)}{4\pi\sqrt\lambda}R
                      +O_\epsilon(R^{3/4+\epsilon}),\\
    \limsup_{V\to\infty}\frac{\mathbb E C_z}V
            &\le C_\epsilon R^{3/4+\epsilon},\\
    \limsup_{V\to\infty}\left|
        \frac{\operatorname{Var}K_z}{V}
                      -\frac{N-2}{4\pi\sqrt\lambda}R\right|
            &\le C_\epsilon R^{3/4+\epsilon}.
 \end{aligned}}                                                       \tag{1}
$$
$C_z\ge0$ 由[条件圆周的第四累积量](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)给出。$N=2$ 时只需第一式，首项为零。$N>2$ 时，$R$ 阶项全部来自给定平面外分量后曲率的变化。下文进一步给出该随机曲率的平方近似。

令 $\phi$ 为固定光滑偶函数，取值在零一间，单位球内为一、半径二的球外为零。以 $Q$ 遍历周期盒的格频率，Fourier 和按 $V^{-1/2}$ 归一。对 $D=R^{1/4}$ 取
$$
        U=\sum_{a=3}^N\sum_Q
                    \phi(R Q/D)|\widehat s_a(Q)|^2 .
$$
则
$$
       \boxed{\qquad
            \limsup_{V\to\infty}
                V^{-1}\operatorname{Var}(K_z+A^{-1}U)
                              \le C_\epsilon R^{3/4+\epsilon}.
            \qquad}                                                 \tag{2}
$$
$U$ 只读平面外波。相对于[按真实核四次矩的上界](fluctuation.md#三维最近邻的刚度)，本页利用有序区的振荡消去。这里的角累积量在零偏移处求导后送体极限，不预设联合压强在非零化学势处解析。

## 用一条慢实角测总角流

固定正场时，时间键角扰动的有限阶对数导数为有界局部插入的连接量之和，含同键的接触项。它们在体极限有相对位置的绝对可和性及任意固定频率导数，见[体量与插值](../thermal/motion.md#体量与插值规则)。因而总角流的每体积第四累积量是实角时间键的四阶零频系数。另记 $q=k/R$，$a_x=\cos(q x_1)$。沿实场角 $t a_x$ 变动，实角可以移到时间键上的梯度
$$
             -2\sin(q/2)\sin(q(x_1+1/2)).
$$
设 $\mathcal F_h(t,k)$ 为如此改动的每点对数配分，只用 $t=0$ 的导数。先对非零 $q$ 用格频率然后取体极限，并按频率连续延拓到零。以 $[k^j]$ 取该延拓的 Taylor 系数，则
$$
 \begin{aligned}
    [k^4]\partial_t^4\mathcal F_h(0,k)
                &=\frac{3}{8 R^4}\lim_{V\to\infty}\kappa_4(I)/V,\\
    [k^2]\partial_t^2\mu_{t,k}(U/V)\big|_{t=0}
                &=-\frac1{2R^2}\lim_{V\to\infty}
                                         \operatorname{Cov}(K_z,U)/V.
 \end{aligned}                                                       \tag{3}
$$
$\mu_{t,k}$ 表示同一实角场。第一式的 $3/8$ 由四个正弦波中两个取正、两个取负得到。第二式因 $U$ 读不到平面转角，二阶微分给与条件角曲率的负协方差，两正弦的常数项为 $1/2$。注意先在非零频率取总动量为零的部分，再取零频极限。固定 $h$ 时 $U$ 的空间核快降，故亦可采用前述体量规则。

## 第四阶中的消去

按照[各阶场波的首个涨落修正 (1)](../thermal/fluctuation.md#结论)，$\mathcal F_h$ 的场波系数为
$$
             h\left[\mathcal F_*+R^{-1}\mathcal F_1
                              +O_\epsilon(R^{-5/4+\epsilon})\right]
$$
的相应导数。$t$ 只用到四次，故实角处的场表方向按 Taylor 展开后只有有限多根波。对 $k$ 的固定阶导数同样成立。缩放坐标记为 $y$，令
$$
      u=t\cos(k y_1),\qquad
      H=(\cos u,\sin u,0,\ldots,0).
$$
在[变分式](../thermal/texture.md#变分式的系数)中，最大点 $n$ 也在此平面，设其角为 $w$，则
$$
        \rho\Delta w=m\sin(w-u),\qquad
              w=\frac{m}{m+\rho k^2}u+O(t^3 k^6).
$$
最后的记号按 $t$ 系数读，三次项为 $O(k^6)$，因正弦的非线性作用在 $w-u$ 上。经典值
$\mathcal F_*=\operatorname{Av}[m\cos(w-u)-\rho|\nabla w|^2/2]$
不含 $t^4 k^4$，四次项至少带 $k^8$。

在[切向热核](../thermal/fluctuation.md#切向算子)中取平面内单位切向量和恒定的平面外各轴，联络为零。平面内一份势及平面外 $N-2$ 份势分别为
$$
           V_\parallel=m\cos(w-u),\qquad
           V_\perp=m\cos(w-u)-\rho|\nabla w|^2 .
$$
两种势的 $t^4$ 项都是 $O(k^8)$，$t^2$ 项在平面内为 $O(k^4)$，平面外为 $-\rho|\nabla u|^2+O(t^2 k^4)$。所以涨落修正的 $t^4 k^4$ 项只须在平面外取两次 $-\rho|\nabla u|^2$ 插入，热核乘子中频移可取零。确实这两次插入已给足 $k^4$，热核积分在 $m>0$ 下一致可微。每根轴的常势修正为 $(V_\perp/\rho)^{3/2}/(12\pi)$，二次展开后所需项为
$$
                     \frac1{32\pi\sqrt\lambda}
                                \operatorname{Av}|\nabla u|^4 .
$$
用 $\operatorname{Av}|\nabla u|^4=3t^4k^4/8$，(3) 即给 (1) 首行。

## 平面外两枚波

记 $n_0=N-2$，积分测度 $dp/(2\pi)^3$，令
$$
                  I_j=\int\frac{\phi(p/D)^j}{(|p|^2+\lambda)^2}
                                                \frac{d^3p}{(2\pi)^3}
                     =\frac1{8\pi\sqrt\lambda}+O(D^{-1})
                \qquad(j=1,2).
$$
则
$$
 \begin{aligned}
  \lim_{V\to\infty}V^{-1}\operatorname{Cov}(K_z,U)
                &=-2 n_0 A R I_1+O_\epsilon(R^{3/4+\epsilon}),\\
  \lim_{V\to\infty}V^{-1}\operatorname{Var} U
                &= 2 n_0 A^2 R I_2+O_\epsilon(R^{3/4+\epsilon}).
 \end{aligned}                                                       \tag{4}
$$

为证第一行，沿 $t$ 的均值始终在平面内，$U$ 只测协方差。对平面外一轴，缩放频率 $p$ 的两枚互反场腿，在变分式中给出
$$
       m^2\langle e_p,(-\rho\Delta+V_\perp)^{-1}e_p\rangle_{\rm av},
                \qquad e_p(y)=e^{\mathrm i p\cdot y}.
$$
这是最大点的一次切向微分。只取 $t^2 k^2$ 时，一次势插入即可，其平均为 $-\rho t^2 k^2/2$。所以先作两次 $t$ 微分后，$k^2$ 系数为 $A/(|p|^2+\lambda)^2$。回到未缩放单轴谱要乘 $h^{-1}=R^2$，积分再乘 $R^{-3}$。由 (3) 第二行得到 (4) 首项。误差用[增大的频率范围 (3)](../thermal/correction.md#一条频率较大的腿)，在 $|p|\le2D$ 对有限阶场波有 $O_\epsilon(R^{-1+\epsilon})$。对外频率 $k$ 的二次导数用[高阶频率插值](../thermal/motion.md#体量与插值规则)保留此精度。合计误差为 $O_\epsilon(R D^3R^{-1+\epsilon})$。

(4) 第二行的两两配对部分由横向谱的 $A/(|p|^2+\lambda)$ 及同一误差给出，两个交叉配对给系数二。四点连接部分的两个频率积分乘 $R^{-6}$，恰消去外腿的 $h^{-3}$。其误差为 $O_\epsilon(D^6R^{-1+\epsilon})$。变分式的四横腿在频率 $p,-p,q,-q$ 上至多为
$$
      C\frac{1+|p|^2+|q|^2}
             {(1+|p|^2)^2(1+|q|^2)^2}.
$$
确实在 $n=(\sqrt{1-|v|^2},v)$ 中，四次项只须在 $-m|v|^4/8-\rho\sum_j(v\cdot\partial_j v)^2/2$ 代入线性响应，三次响应进入二次目标的项由驻点方程抵消。故四腿主项的双积分为 $O(D)$。以上都在所列误差内。

最后 $\kappa_4(I)=\mathbb E C_z+3\operatorname{Var}K_z$。比较刚求得的 (4) 与 (1) 第一行，得到
$$
  \limsup_{V\to\infty}\frac1V
       [\mathbb E C_z +3\operatorname{Var}(K_z+A^{-1}U)]
                         \le C_\epsilon R^{3/4+\epsilon}.
$$
两项非负，故 (2) 与 (1) 剩余各式成立。这个余量仍随 $R$ 增长，尚不足以控制临近有序分支端点的热导数符号。
