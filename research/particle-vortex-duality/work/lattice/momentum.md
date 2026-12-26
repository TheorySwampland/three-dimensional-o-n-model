# 全格动量上的线性极化上界

**研究推导，待复核。** 用[物质极化的原格定义](polarization.md#定义和结论)，把[粗键的二次变化](../gauge/probe.md)及[固定层谱锥](stiffness.md#角表示和谱锥的接入)接在一起。与仅用原格分部积分的比较相比，下面不再有 $g\sqrt{\log(1/g)}$ 的频率门槛。这一加强要用 GG 的正活动积分和无移除递推。

## 结论和参数

选定[全质量轴](../gauge/thermal.md)的固定 $\kappa,d,e$ 和共同中心，采用[正活动积分的参数次序](../gauge/cavity.md#尺度)。$a_h=d5^{-h}$，$g_h=e\sqrt{a_h}$，细层 $\epsilon=a_N$，$g=g_N$。额外真实质量平方为 $t\epsilon^2$，$t$ 在固定紧集。取每层正方偶周期格的任意热力学聚点。对充分大的 $N$，在键中点 Fourier 约定下，
$$
   \boxed{\qquad 0\preceq \Gamma_N(p)
      \preceq C\min\big(|\xi(p)|,g^{-2}|\xi(p)|^2\big)
                    P_{\rm tr}(p)
                  \qquad\text{几乎处处}.
         \qquad}                                                    \tag{1}
$$
$\xi_j(p)=2\sin(p_j/2)$，$P_{\rm tr}$ 为到 $\xi^\perp$ 的投影。$\Gamma_N(v)=\int\widehat v^*\Gamma_N(p)\widehat v\,dp/(2\pi)^3$，即物质有向整数流的协方差。换成原格规范曲率 $\mathfrak f=F/g$，协方差乘子 $\Sigma_N$ 满足
$$
      0\preceq P_{\rm f}(p)-\Sigma_N(p)
             \preceq C\min(1,g^2/|\xi(p)|)P_{\rm f}(p),             \tag{2}
$$
$P_{\rm f}$ 是到恰当二形式的投影。两式的换算由[精确式 (1)](polarization.md#定义和结论)与闭性给出。特别在 $|p|/g^2\to\infty$ 的整个频带，一致得到 Maxwell 首项。

## 每个粗细比的一枚角读数

先只取充分大容许环面，$s=5^{N-h}\ge5$，$h\ge h_0$。$h_0$ 充分大但固定。取粗格一枚单位键 $w$，用[角读数的记号](../gauge/probe.md#读数与结论)
$$
  A_s=\arg\min_{Q_s b=w/\sqrt s}\|d b\|^2,\qquad
     k_w=\|d A_s\|^2=(w,H_s w),\qquad B_s=s^{-1/2}\mathcal Q_s.
$$
$A_s$ 按 Landau 代表，梯度部分对下式无关。$B_s$ 是**面**平均，$Q_s$ 是键平均。存在粗面表 $v_s$ 满足 $d^*v_s=H_sw$，有一致指数尾。由[变分公式 (6)](../gauge/vertex.md#两次极限下的面窗)，
$$
          d A_s=P_{\rm f} B_s^*v_s,\qquad C_s v_s=d w,\qquad
          C_s=B_s P_{\rm f}B_s^* .
$$
于是 $I_s=(v_s,B_s\mathfrak f)$ 在热力学极限中与 $(d A_s,\mathfrak f)$ 相同。两者差只见细格常数模式，固定 $s$ 时其二阶矩按高斯支配和局部表的绝对和界趋零。故以 $b_s=A_s/\sqrt s$ 记实际细键的试验方向，
$$
                   \Gamma_N(b_s)=\frac{k_w-E I_s^2}{g_h^2} .
                                                                    \tag{3}
$$
无限格的 $v_s$ 可取 $C_s^\dagger d w$，改变的核内部分在 $P_{\rm f}B_s^*$ 下消去。

这里需要一个逐层上界，
$$
           \Gamma_N(b_s)\le C,\qquad N>h\ge h_0 .                  \tag{4}
$$
说明为何只取热力学极限即能得到这条一致界。[粗角变化 (5)–(6)](../gauge/probe.md#局部平移恒等式)的有限差分先在真实正活动律中舍去小于 $g_h$ 任意幂的事件，再用两次实平移给
$$
      k_w-E I_s^2
        =g_h^2\{L_t(w)+E[D_w(Z)-J_w(Z)^2]\}
                                 +O(g_h^3 l_h^C),\quad l_h=-\log g_h .
                                                                    \tag{5}
$$
只用了同页零点展开中二阶以下的项。保留 $Z$ 的实际截断矩，不取质量差，也没有在此将粗角的长程律换成自由律。以下是该用途的三项一致性。

* [球外条件下的真实积分比较](../gauge/cavity.md#一份固定外部下的密度)和[活动积分局部化](../gauge/cavity.md#局部活动积分的比较)使用充分大容许环面，$s\ge5$，标签守卫覆盖固定物理盒。该页的 $R=a_h^{-1/1000}$ 取整可直接采用。$O(l_h)$ 的模板邻域在其 $B_0$ 中。细化比只通过已有一致常数的解与核进入。对正反 $g_h^6$ 平移的对数比误差 $O(g_h^{24})$、移位外的坏事件概率及展开余项均逐个 $N>h$ 有此界，允许固定 $N,h$ 时体积趋于无穷的消失项。
* [粗标量比较 (1)–(2)](../gauge/cavity.md#结论)即给这个邻域内真实截断 $Z$ 的每个固定阶矩有界。其 $\mathbb Q$ 下中心涨落的对角核一致有界，调和项至多 $C_p l_h^C R^{-2}$，恢复原权只用 $1+O(a_h^{1/4})$ 的正因子和坏事件上对数幂的截断。经典 $D_w,J_w$ 的系数有可和的指数尾，用[小数据解的局部导数](../diagonal/fluctuation.md#内部的-hessian-比较)在零点对各槽作 Cauchy 估计；以模板为锚取最远槽提供指数衰减，固定槽数的总和一致有界。
* $L_t(w)$ 是无移除相互作用在纯角方向的 Hessian。固定参数轨道上的[局部类估计](../diagonal/stability.md#变量和局部界)给小复球统一界和单键改变的指数尾。对模板方向作两次 Cauchy 再求和即有 $|L_t(w)|\le C$。也可用[纯角 Hessian](../current/hessian.md)与[顶点公式 (1)](../gauge/vertex.md#两个恒等式)消去它。

因此 (5) 的括号有界，得到 (4)。所用的有限环面估计不需要把先 $N\to\infty$ 后 $h\to\infty$ 的质量差主项交换次序。

## 从三枚粗键到动量平均

分别用三个方向的单位键 $w_i$。在细主频 $|p|_\infty\le\pi/s$ 中，$\theta=sp$，忽略零点，按[面平均的折回符号 (3)](../diagonal/projection.md#有限环面)有
$$
   \widehat{d b_{s,i}}(p)
        =s\,P_{\rm f}(p)R_s(p)^* C_s(\theta)^\dagger
                                             \widehat{d w_i}(\theta).
$$
改用各胞中点时只多相应的酉相位。$R_s(p)$ 在 $\operatorname{im}d(p)$ 上映到 $\operatorname{im}d(\theta)$，由离散 Stokes 公式；其最小奇异值至少 $(2/\pi)^5$，因为每个一维平均符号在主频内模长至少 $2/\pi$。$C_s(\theta)$ 在其像空间上介于 $(2/\pi)^{10} I$ 与 $I$ 之间。三列 $\widehat{d w_i}$ 的外积和是 $|\xi(\theta)|^2 P_{\rm f}(\theta)$。故
$$
       \sum_i P_{\rm tr}\widehat b_{s,i}(p)\widehat b_{s,i}(p)^*P_{\rm tr}
          \succeq c_0 s^2\frac{|\xi(\theta)|^2}{|\xi(p)|^2}P_{\rm tr}
          \succeq c_1 s^4 P_{\rm tr}.
$$
在 (4) 中因 $\Gamma_N\succeq0$ 可以扔掉主频外的部分。因此
$$
        \int_{|p|_\infty\le\pi/s}
                     \operatorname{Tr}\Gamma_N(p)\,d^3p\le C s^{-4}.
                                                                    \tag{6}
$$
此时先限定在[全层唯一性](../gauge/layer.md#结论)的非例外质量。如此一来原有容许环面与所有正方偶环面的结果相同，且有下节所需的面对角反射正性。

## 由反射谱将平均改为逐点

实标量电流 $j_i(x)=\rho_x\rho_{x+e_i}\sin b_{x,i}$ 在原变量中是极向量。由[分部积分前的二阶公式](polarization.md#线性向量场的分部积分)，$\Gamma_{ii}(p)=d_i-\widehat{\operatorname{Cov}}(j_i,j_i)(p)$，其中 $d_i=E\rho_0\rho_{e_i}\cos b_{0,i}$ 为常数。故后一个协方差核的乘子也有界。对 $j_i$ 使用[两类轴反射](../diagonal/local.md#中键反射)和[面对角谱锥 (2)](stiffness.md#角表示和谱锥的接入)，法向步谱满足 $0\le\lambda\le e^{-b|q|_\infty}$，$q$ 为余下两坐标的动量。该锥的证明先用于截断的 $j_i$，再按 $L^2$ 延拓。选镜面时允许端点在过原格点的面上，法向链的两端不跨镜面。

具体地，取第 $j$ 轴为时间，对 $j_i$ 的法向分离 $n\ge1$ 作横向 Fourier 变换。若 $i=j$，镜面过两相邻 $i$ 键的共同站点，得到 $-\int\lambda^{n-1}d\nu_q(\lambda)$。若 $i\ne j$，取两层中间的半格镜面，则符号为正。两者的 $\nu_q$ 皆为正测度，总质量由时间一的核控制；由协方差乘子有界，横向谱按 Lebesgue 分解即可。于是对几乎处处 $q\ne0$，以 $t$ 临时表示法向动量，
$$
    \Gamma_{ii}(t,q)=c_i(q)
             \ \pm\ 2\int\frac{\cos t-\lambda}
                           {1-2\lambda\cos t+\lambda^2}d\nu_q(\lambda),
                                                                    \tag{7}
$$
同轴取正号，异轴取负号。$\Gamma_{ii}$ 随自身绝对动量不增，随任一横向绝对动量不减。对同轴另有
$$
         \Gamma_{ii}(t,q)\ge c_2\Gamma_{ii}(0,q)
               \quad (|t|\le |q|_\infty,\ |t|\le\pi/2).
                                                                    \tag{8}
$$
从 (7) 减去 $t=\pi$ 处非负的值，剩余每个积分项与 $t=0$ 处的对应比为
$$
               \frac{1+\cos t}{2}
                     \frac{(1-\lambda)^2}{(1-\lambda)^2+
                                                   4\lambda\sin^2(t/2)}.
$$
由谱锥下界一致为正，得 (8)。

对 $0<\delta<\pi/4$，在 $|p|_\infty\le\delta$ 内的几乎每个 $p$，把两个横向绝对动量分别增加到 $[\delta,2\delta]$ 中，再用同轴单调性和 (8)，可得
$$
       \Gamma_{ii}(p)\le
         C\delta^{-3}\int_{|p'|_\infty\le2\delta}\operatorname{Tr}
                                     \Gamma_N(p')\,d^3p' .
$$
不同坐标下的代表用 Fubini 和各自连续的一维版本比较。固定一列二次幂的 $\delta$ 即够。凡 $2\delta$ 能被 $\pi/s$ 以固定比例覆盖，就用 (6) 得 $C\delta$。最小的覆盖长度为常数倍 $g^2$，再小的动量用 (1) 中由真空方差非负直接得到的 $g^{-2}|\xi|^2$ 界；大于固定阈值的动量则用 $\Gamma_{ii}\le d_i\le C$。逐个对角元相加，利用非负和横向性，得到 (1)。

最后对任意质量值，在其下方相距小于一处选非例外值，常数按扩大一的质量紧段取。由[真实磁通的逐点质量序](../gauge/order.md#有限环面)和 (1) 的原格表示，增加质量只使 $\Gamma_N$ 减小。故上界传给任意共同聚点，包括例外值以及固定层裸参数附加趋零误差的情形。此步骤无需将面对角反射正性本身传到跳点。
